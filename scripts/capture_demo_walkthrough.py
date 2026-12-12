r"""Capture the six app screens of the recorded pitch's demo section, with highlight boxes.

Not part of the app. Uses the Playwright venv described in scripts/capture_jury_story.py:

    # terminal 1 - app, offline cache only (no live AI call); delete data/output/review_decisions.csv first
    $env:LLM_CACHE_MODE = "readonly"; .\scripts\tasks.ps1 app
    # terminal 2
    %TEMP%\pwenv\Scripts\python scripts\capture_demo_walkthrough.py [url]
    .venv\Scripts\python scripts\build_demo_walkthrough.py

Follows docs/pitch_script.md section 4. It never records a Finance decision, so F-003 stays
"Awaiting review". Writes outputs/demo_walkthrough/NN_*.png and boxes.json (highlight boxes in
screenshot pixels).
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

from PIL import Image, ImageStat
from playwright.sync_api import Page, sync_playwright

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs" / "demo_walkthrough"
DECISION_LOG = ROOT / "data" / "output" / "review_decisions.csv"
URL = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8501"
WIDTH, TALL = 1600, 5000  # tall viewport: Streamlit scrolls inside its own container
PAD = 14
ROW = 35  # st.dataframe row height (header and body), Streamlit 1.66

shots: dict[str, dict] = {}


def settle(page: Page, extra_ms: int = 1500) -> None:
    page.wait_for_timeout(600)
    page.wait_for_function(
        """() => !document.querySelector('[data-testid="stSpinner"]')
                 && !document.querySelector('[data-testid="stStatusWidget"]')
                 && !document.querySelector('[data-stale="true"]')""",
        timeout=120_000,
    )
    page.wait_for_timeout(extra_ms)


def box(loc) -> dict:
    b = loc.bounding_box()
    if not b:
        raise RuntimeError(f"no bounding box for {loc}")
    return b


def union(page: Page, *boxes: dict) -> dict:
    x0 = min(b["x"] for b in boxes) - PAD
    y0 = min(b["y"] for b in boxes) - PAD
    x1 = max(b["x"] + b["width"] for b in boxes) + PAD
    y1 = max(b["y"] + b["height"] for b in boxes) + PAD
    main = box(page.locator('[data-testid="stMainBlockContainer"]'))
    x0, x1 = min(x0, main["x"]), max(x1, main["x"] + main["width"])
    x0, y0 = max(x0, 0), max(y0, 0)
    return {"x": x0, "y": y0, "width": x1 - x0, "height": y1 - y0}


def row_box(df: dict, index: int) -> dict:
    """Box of body row `index` in an st.dataframe (canvas-drawn, so located by geometry)."""
    return {"x": df["x"], "y": df["y"] + ROW * (index + 1), "width": df["width"], "height": ROW}


def shoot(page: Page, name: str, clip: dict, marks: dict[str, dict], must: list[str]) -> None:
    for attempt in range(1, 4):
        settle(page)
        text = page.locator('[data-testid="stMain"]').inner_text().lower()
        missing = [t for t in must if t.lower() not in text]
        path = OUT / f"{name}.png"
        page.screenshot(path=str(path), clip=clip)
        blank = ImageStat.Stat(Image.open(path).convert("L")).stddev[0] < 8
        if not missing and not blank:
            break
        print(f"[retry {attempt}] {name}: missing={missing} blank={blank}")
        page.wait_for_timeout(2500)
    else:
        raise RuntimeError(f"{name}: capture failed, missing={missing} blank={blank}")
    rel = {
        k: [
            round(b["x"] - clip["x"] - 6),
            round(b["y"] - clip["y"] - 6),
            round(b["width"] + 12),
            round(b["height"] + 12),
        ]
        for k, b in marks.items()
    }
    shots[name] = {"w": round(clip["width"]), "h": round(clip["height"]), "marks": rel}
    print(f"[ok] {name} {shots[name]['w']}x{shots[name]['h']} marks={list(rel)}")


def nav(page: Page, title: str) -> None:
    page.locator('[data-testid="stSidebarNav"] a').filter(has_text=title).first.click()
    settle(page, 2500)


def panel(page: Page):
    return page.locator('[role="tabpanel"]:not([hidden])').first


def tabs(page: Page):
    return page.locator('[role="tablist"]:visible').first


def priority_card(page: Page):
    btn = page.get_by_role("button", name="Open evidence")
    handle = btn.element_handle().evaluate_handle(
        """e => { let x = e.closest('[data-testid="stHorizontalBlock"]');
                  while (x) { if (parseFloat(getComputedStyle(x).borderTopWidth) > 0) return x;
                              x = x.parentElement; } return e; }"""
    )
    page.evaluate("e => e.setAttribute('data-capture', 'card')", handle)
    return page.locator('[data-capture="card"]')


def main() -> None:
    if DECISION_LOG.exists():
        sys.exit(
            "Delete data/output/review_decisions.csv first: F-003 must read 'Awaiting review'."
        )
    OUT.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="msedge", headless=True)
        page = browser.new_page(viewport={"width": WIDTH, "height": TALL}, device_scale_factor=1)
        page.goto(URL, wait_until="networkidle")
        page.add_style_tag(content='[data-testid="stHeader"] {display: none !important;}')
        settle(page, 3000)

        side = page.locator('[data-testid="stSidebar"]')
        src = side.locator('[data-testid="stSelectbox"]').first.locator("input").input_value()
        if "Claude" not in src:
            sys.exit(f"Contract terms from = {src!r}; expected Claude extraction (AI).")
        offline = side.locator('[data-testid="stCheckbox"]').filter(has_text="Offline demo mode")
        if not offline.locator("input").is_checked():
            offline.locator("label").click()
            settle(page, 3000)
        print("Terms:", src, "| offline:", offline.locator("input").is_checked())

        # 1 - Home > Priority case
        card = priority_card(page)
        head = page.get_by_text("Priority case", exact=True)
        metrics = card.locator('[data-testid="stMetric"]')
        shoot(
            page,
            "01_priority_case",
            union(page, box(head), box(card)),
            {
                "case": box(card.get_by_text("Meridian Freightways Inc", exact=False).first),
                "prices": union_plain(box(metrics.nth(0)), box(metrics.nth(1))),
                "amount": box(metrics.nth(2)),
                "clause": box(card.locator(".quote").first),
                "open": box(card.get_by_role("button", name="Open evidence")),
            },
            ["C-2003", "82,108", "Awaiting review"],
        )

        # 2 - Open evidence > Contract evidence > C-2003, page 4
        card.get_by_role("button", name="Open evidence").click()
        settle(page, 3000)
        page.get_by_role("tab", name="Contract evidence").click()
        settle(page)
        pnl = panel(page)
        sel = pnl.locator('[data-testid="stSelectbox"]').filter(has_text="Contract").first
        sel.locator("input").click()
        page.keyboard.type("C-2003")
        page.wait_for_timeout(400)
        page.keyboard.press("Enter")
        settle(page)
        pnl = panel(page)
        pnl.locator('[data-testid="stRadio"] label').filter(has_text="4").first.click()
        settle(page)
        terms = box(pnl.locator('[data-testid="stDataFrame"]').first)
        doc = pnl.locator(".doc").first
        am_mark = doc.locator("mark").filter(has_text="12.00").first
        shoot(
            page,
            "02_contract_evidence",
            union(page, box(tabs(page)), box(pnl)),
            {
                "page4": box(pnl.locator('[data-testid="stRadio"]').first),
                "amendment": box(am_mark),
                "price": row_box(terms, 0),
                "terms": row_box(terms, 3),
            },
            ["Meridian Freightways", "AM1"],
        )

        # 3 - Prioritised findings > F-003: price chart ; 4 - evidence panel
        page.get_by_role("tab", name="Prioritised findings").click()
        settle(page, 3000)
        pnl = panel(page)
        fsel = pnl.locator('[data-testid="stSelectbox"]').filter(has_text="Open finding")
        print("Open finding:", fsel.inner_text().splitlines()[-1])
        h3 = pnl.locator("h3").last
        chart = pnl.locator('[data-testid="stPlotlyChart"]').last
        shoot(
            page,
            "03_finding_chart",
            union(page, box(fsel), box(h3), box(chart)),
            {
                "headline": box(h3),
                "narrative": box(
                    pnl.locator('[data-testid="stMarkdownContainer"]')
                    .filter(has_text="has a potential underbilling of USD")
                    .last
                ),
                "chart": box(chart),
                # Jun 2025 onwards: the escalation applied to the old price (plotly layout is fixed)
                "escalation": frac(box(chart), 0.62, 0.12, 0.37, 0.75),
            },
            ["Meridian Freightways Inc (contract C-2003)", "82,107.94"],
        )
        ev_head = pnl.get_by_text("Contract evidence", exact=True).last
        lines = pnl.locator('[data-testid="stDataFrame"]').last
        quotes = pnl.locator(".quote")
        am_quote = quotes.filter(has_text="12.00").last
        calc = (
            pnl.locator('[data-testid="stMarkdownContainer"]')
            .filter(has=page.locator("code"))
            .filter(has_text="Calculation:")
            .last
        )
        action = pnl.get_by_text("Recommended action:", exact=False).last
        note = pnl.locator("textarea").last
        shoot(
            page,
            "04_finding_evidence",
            union(page, box(ev_head), box(lines)),
            {
                "amendment": box(am_quote),
                "calculation": box(calc),
                "action": union_plain(box(action), box(note)),
                "lines": box(lines),
            },
            ["Calculation", "Recommended action", "Affected invoice lines"],
        )

        # 6 first (reached via Validate), then 5: Review Queue tabs
        nav(page, "Home")
        card = priority_card(page)
        card.get_by_role("button", name="Validate").click()
        settle(page, 3000)
        pnl = panel(page)
        k = pnl.locator('[data-testid="stMetric"]')
        status = k.nth(3)
        reviewer = pnl.get_by_label("Reviewer")
        decision = pnl.locator('[data-testid="stRadio"]').first
        record = pnl.get_by_role("button", name="Record decision")
        ask = pnl.get_by_text("Is a recovery action justified?", exact=False)
        controls = union_plain(box(ask), box(reviewer), box(decision), box(record))
        shoot(
            page,
            "06_review_queue",
            union(page, box(tabs(page)), box(record)),
            {"status": box(status), "controls": controls},
            ["Awaiting review", "Is a recovery action justified?", "Record decision"],
        )

        page.get_by_role("tab", name="Data exceptions").click()
        settle(page)
        pnl = panel(page)
        df = box(pnl.locator('[data-testid="stDataFrame"]').first)
        page.mouse.move(5, 5)
        shoot(
            page,
            "05_data_exceptions",
            union(page, box(tabs(page)), box(pnl)),
            {
                "il00801": row_box(df, 1),
                "caption": box(pnl.locator('[data-testid="stCaptionContainer"]').first),
            },
            ["never counted as matches or leakage"],
        )
        browser.close()

    (OUT / "boxes.json").write_text(json.dumps(shots, indent=2), encoding="utf-8")
    if DECISION_LOG.exists():
        sys.exit("A decision log appeared during capture: delete it and re-run.")
    print("wrote", OUT / "boxes.json")


def frac(b: dict, fx: float, fy: float, fw: float, fh: float) -> dict:
    return {
        "x": b["x"] + fx * b["width"],
        "y": b["y"] + fy * b["height"],
        "width": fw * b["width"],
        "height": fh * b["height"],
    }


def union_plain(*boxes: dict) -> dict:
    x0 = min(b["x"] for b in boxes)
    y0 = min(b["y"] for b in boxes)
    x1 = max(b["x"] + b["width"] for b in boxes)
    y1 = max(b["y"] + b["height"] for b in boxes)
    return {"x": x0, "y": y0, "width": x1 - x0, "height": y1 - y0}


if __name__ == "__main__":
    main()
