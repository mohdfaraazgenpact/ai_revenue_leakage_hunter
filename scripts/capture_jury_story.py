r"""Capture the jury-story screenshots from the running Streamlit app.

Not part of the app. Needs Playwright, kept OUT of the project .venv:

    python -m venv %TEMP%\pwenv
    %TEMP%\pwenv\Scripts\python -m pip install playwright pillow
    # terminal 1 - app, offline cache only (no live AI call)
    $env:LLM_CACHE_MODE = "readonly"; .\scripts\tasks.ps1 app
    # terminal 2 - delete data/output/review_decisions.csv first (stage checklist), then
    %TEMP%\pwenv\Scripts\python scripts\capture_jury_story.py

Drives the installed Microsoft Edge (no browser download). Screen 9 records the F-003 decision,
exactly as Reveal 4 of docs/live_reveal.md does; the script deletes review_decisions.csv afterwards
so the app is back to the stage-ready state.
"""

from __future__ import annotations

import sys
from pathlib import Path

from PIL import Image, ImageStat
from playwright.sync_api import Page, sync_playwright

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs" / "screenshots" / "jury_story"
DECISION_LOG = ROOT / "data" / "output" / "review_decisions.csv"
URL = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8501"
WIDTH, TALL = 1680, 5000  # tall viewport: Streamlit scrolls inside its own container
PAD = 12

results: list[tuple[str, str]] = []


def settle(page: Page, extra_ms: int = 1500) -> None:
    """Wait until Streamlit has finished its script run and nothing is still drawing."""
    page.wait_for_timeout(600)
    page.wait_for_function(
        """() => !document.querySelector('[data-testid="stSpinner"]')
                 && !document.querySelector('[data-testid="stStatusWidget"]')
                 && !document.querySelector('[data-stale="true"]')""",
        timeout=120_000,
    )
    page.wait_for_timeout(extra_ms)


def union(page: Page, *locators) -> dict:
    boxes = [loc.bounding_box() for loc in locators]
    boxes = [b for b in boxes if b]
    x0 = min(b["x"] for b in boxes) - PAD
    y0 = min(b["y"] for b in boxes) - PAD
    x1 = max(b["x"] + b["width"] for b in boxes) + PAD
    y1 = max(b["y"] + b["height"] for b in boxes) + PAD
    main = page.locator('[data-testid="stMainBlockContainer"]').bounding_box()
    x0, x1 = min(x0, main["x"]), max(x1, main["x"] + main["width"])  # full content width
    return {"x": max(x0, 0), "y": max(y0, 0), "width": x1 - max(x0, 0), "height": y1 - max(y0, 0)}


def shoot(page: Page, name: str, clip: dict, must_contain: list[str]) -> None:
    """Screenshot, then reject blank/partial captures: retry up to 3 times."""
    for attempt in range(1, 4):
        settle(page)
        text = (
            page.locator('[data-testid="stMain"]').inner_text().lower()
        )  # labels may be CSS-uppercased
        missing = [t for t in must_contain if t.lower() not in text]
        path = OUT / name
        page.screenshot(path=str(path), clip=clip)
        stat = ImageStat.Stat(Image.open(path).convert("L"))
        blank = stat.stddev[0] < 8
        if not missing and not blank:
            results.append((name, f"ok (attempt {attempt})"))
            print(f"[ok] {name}")
            return
        print(f"[retry {attempt}] {name}: missing={missing} blank={blank}")
        page.wait_for_timeout(2500)
    results.append((name, f"CHECK: missing={missing} blank={blank}"))


def bordered(page: Page, inner):
    """The st.container(border=True) around an element (Streamlit 1.66: a bordered stVerticalBlock)."""
    handle = inner.element_handle().evaluate_handle(
        """e => { let x = e.closest('[data-testid="stHorizontalBlock"]');
                  while (x) { if (parseFloat(getComputedStyle(x).borderTopWidth) > 0) return x;
                              x = x.parentElement; } return e; }"""
    )
    page.evaluate(
        "() => document.querySelectorAll('[data-capture]').forEach(x => x.removeAttribute('data-capture'))"
    )
    page.evaluate("e => e.setAttribute('data-capture', 'card')", handle)
    return page.locator('[data-capture="card"]')


def active_tabs(page: Page):
    return page.locator('[role="tablist"]:visible').first


def active_panel(page: Page):
    return page.locator('[role="tabpanel"]:not([hidden])').first


def pick(page: Page, scope, label: str, value: str) -> None:
    box = scope.locator('[data-testid="stSelectbox"]').filter(has_text=label).first
    box.locator("input").click()
    page.keyboard.type(value)
    page.wait_for_timeout(400)
    page.keyboard.press("Enter")
    settle(page)


def nav(page: Page, title: str) -> None:
    page.locator('[data-testid="stSidebarNav"] a').filter(has_text=title).first.click()
    settle(page)


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="msedge", headless=True)
        page = browser.new_page(viewport={"width": WIDTH, "height": TALL}, device_scale_factor=1)
        page.goto(URL, wait_until="networkidle")
        # Capture browser only: hide Streamlit's own top bar (Deploy / menu), which overlays content.
        page.add_style_tag(content='[data-testid="stHeader"] {display: none !important;}')
        settle(page, 3000)

        # Stage configuration (docs/live_reveal.md): Claude extraction, offline demo mode on.
        side = page.locator('[data-testid="stSidebar"]')
        src = side.locator('[data-testid="stSelectbox"]').first.inner_text()
        print("Contract terms from:", src.splitlines()[-1])
        offline = side.locator('[data-testid="stCheckbox"]').filter(has_text="Offline demo mode")
        if (
            offline.locator("input").get_attribute("aria-checked") != "true"
            and not offline.locator("input").is_checked()
        ):
            offline.locator("label").click()
            settle(page, 3000)
        print("Offline demo mode on:", offline.locator("input").is_checked())

        # 1 - Home: business outcome
        hero = page.locator(".hero")
        stages = page.locator(".stages")
        shoot(
            page,
            "01_home_business_outcome.png",
            union(page, page.locator(".disclose"), hero, stages),
            ["Potential leakage", "Finance validated", "Cash recovered", "From contract to cash"],
        )
        exp = page.locator('[data-testid="stExpander"]').filter(has_text="Opportunity sizing")
        exp.locator("summary").click()
        settle(page)
        shoot(
            page,
            "01b_opportunity_sizing.png",
            union(page, exp),
            ["Gross opportunity to investigate", "not a measured industry rate"],
        )
        exp.locator("summary").click()
        settle(page)

        # 2 - End-to-end journey
        nav(page, "End-to-End Flow")
        settle(page, 3000)
        shoot(
            page,
            "02_end_to_end_journey.png",
            union(
                page,
                page.locator(".disclose"),
                page.locator("h1").first,
                page.get_by_text("Cream boxes: built in the PoC", exact=False),
            ),
            ["End-to-End Business Flow", "Pilot"],
        )

        # 3 - Priority case
        nav(page, "Home")
        card = bordered(page, page.get_by_role("button", name="Open evidence"))
        head = page.get_by_text("Priority case", exact=True)
        shoot(
            page,
            "03_priority_case.png",
            union(page, head, card),
            ["C-2003", "Potential underbilling", "Open evidence"],
        )

        # 4 - Contract evidence C-2003, page 4 (amendment)
        card.get_by_role("button", name="Open evidence").click()
        settle(page, 3000)
        page.get_by_role("tab", name="Contract evidence").click()
        settle(page)
        panel = active_panel(page)
        pick(page, panel, "Contract", "C-2003")
        panel = active_panel(page)
        panel.locator('[data-testid="stRadio"] label').filter(has_text="4").first.click()
        settle(page)
        shoot(
            page,
            "04_contract_evidence_C2003.png",
            union(page, active_tabs(page), panel),
            ["Meridian Freightways", "AM1"],
        )

        # 5 - Money reveal F-003 ; 6 - evidence to action
        page.get_by_role("tab", name="Prioritised findings").click()
        settle(page, 3000)
        panel = active_panel(page)
        sel = panel.locator('[data-testid="stSelectbox"]').filter(has_text="Open finding")
        print("Open finding:", sel.inner_text().splitlines()[-1])
        h3 = panel.locator("h3").last
        chart = panel.locator('[data-testid="stPlotlyChart"]').last
        shoot(
            page,
            "05_finding_F003_money_reveal.png",
            union(page, sel, h3, chart),
            ["Meridian Freightways", "Billing kept the old price", "82,107.94"],
        )
        ev = panel.get_by_text("Contract evidence", exact=True).last
        lines = panel.locator('[data-testid="stDataFrame"]').last
        link = panel.locator('[data-testid="stPageLink"]').last
        shoot(
            page,
            "06_evidence_to_action.png",
            union(page, ev, lines, link),
            ["Calculation", "Recommended action", "Affected invoice lines"],
        )

        # 7 - Review queue, F-003 awaiting review
        nav(page, "Home")
        card = bordered(page, page.get_by_role("button", name="Open evidence"))
        card.get_by_role("button", name="Validate").click()
        settle(page, 3000)
        panel = active_panel(page)
        top = page.locator("h1").first
        shoot(
            page,
            "07_review_queue.png",
            union(page, page.locator(".disclose"), top, panel),
            ["Awaiting review", "Is a recovery action justified?", "AM1.1", "$82,108"],
        )

        # 8 - Data exceptions: EUR invoice vs USD contract, held for review
        page.get_by_role("tab", name="Data exceptions").click()
        settle(page)
        # Wider window for this one capture so the full "reason" column is readable.
        page.set_viewport_size({"width": 2100, "height": TALL})
        settle(page, 2500)
        panel = active_panel(page)
        page.mouse.move(5, 5)
        shoot(
            page,
            "08_currency_exception_control.png",
            union(page, active_tabs(page), panel),
            ["never counted as matches or leakage", "exact duplicate(s) excluded"],
        )
        page.set_viewport_size({"width": WIDTH, "height": TALL})
        settle(page, 2000)

        # 9 - Path to cash: record the Finance decision (Reveal 4), recovery panel, Business Impact
        page.get_by_role("tab", name="Findings to validate").click()
        settle(page)
        panel = active_panel(page)
        panel.get_by_label("Reason / comment").fill(
            "Amendment AM1 effective 29 Sep 2024 confirmed; billing correction to be raised"
        )
        panel.get_by_label("Reason / comment").press("Tab")
        settle(page)
        panel.get_by_text("Validated - recovery justified", exact=True).click()
        settle(page)
        panel.get_by_role("button", name="Record decision").click()
        settle(page, 3000)
        panel = active_panel(page)
        flash = page.locator('[data-testid="stAlert"]').first
        rec = panel.get_by_text("Recovery", exact=False).last
        shoot(
            page,
            "09_business_outcome_path_to_cash.png",
            union(
                page,
                flash,
                panel.locator('[data-testid="stMetric"]').first,
                rec,
                panel.locator('[data-testid="stMetric"]').last,
                panel.locator('[data-testid="stCaptionContainer"]').last,
            ),
            [
                "Recorded (simulated demo decision)",
                "Validated opportunity (demo)",
                "Cash recovered",
                "Not yet tracked",
            ],
        )
        nav(page, "Business Impact")
        settle(page, 3000)
        chart = page.locator('[data-testid="stPlotlyChart"]').first
        shoot(
            page,
            "09b_business_impact.png",
            union(page, page.locator(".disclose"), page.locator("h1").first, chart),
            ["Potential leakage detected", "Validated recovery opportunity", "Requires pilot"],
        )
        nav(page, "Home")
        shoot(
            page,
            "09c_home_after_validation.png",
            union(page, page.locator(".disclose"), page.locator(".hero"), page.locator(".stages")),
            ["Finance validated (demo)", "Not yet tracked"],
        )
        browser.close()

    # Back to the stage-ready state: F-003 awaiting review, Finance validated $0.
    DECISION_LOG.unlink(missing_ok=True)
    print("\nRESULTS")
    for name, status in results:
        print(f"  {name}: {status}")


if __name__ == "__main__":
    main()
