"""Build the click-through demo page that replaces live app navigation in the recorded pitch.

Reads outputs/demo_walkthrough/*.png and boxes.json (from scripts/capture_demo_walkthrough.py) and
writes one self-contained file, outputs/HTML/demo_walkthrough.html (screenshots embedded, works offline).

Keys: Right / Space / click = next highlight or screen; Left = back; N = show or hide the script
(hidden by default, so it stays out of the recording); F = full screen; Home = start.
"""

from __future__ import annotations

import base64
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "outputs" / "demo_walkthrough"
OUT = ROOT / "outputs" / "HTML" / "demo_walkthrough.html"

# Follows docs/pitch_script.md section 4. Highlights appear in the order listed, one per key press.
STEPS = [
    {
        "img": "01_priority_case",
        "path": ["Home", "Priority case"],
        "title": "One case: Meridian Freightways",
        "marks": [
            ("case", "Meridian Freightways · contract C-2003 · awaiting review"),
            ("clause", "Source: amendment AM1.1, page 4"),
            ("prices", "Contract $12.30 vs billed $11.53"),
            ("amount", "Potential underbilling"),
        ],
        "say": [
            "Here's one case from our synthetic dataset: Meridian Freightways. The dates you'll see, "
            "2024 and 2025, are a deliberate synthetic history, built to test amendments and escalations.",
        ],
    },
    {
        "img": "02_contract_evidence",
        "path": ["Leakage Analysis", "Contract evidence", "C-2003", "Page 4"],
        "title": "The entitlement is in the contract",
        "marks": [
            ("price", "Original unit price: USD 11.25"),
            ("page4", "Page 4 of the contract"),
            ("amendment", "Amendment AM1.1: USD 12.00 from 29 Sep 2024"),
            ("terms", "Read by AI, with the clause cited"),
        ],
        "say": [
            "The original unit price was eleven twenty-five. On page four, an amendment raises it to twelve "
            "dollars from September 2024. The amendment is in the contract. The invoice records never picked it up.",
        ],
    },
    {
        "img": "03_finding_chart",
        "path": ["Leakage Analysis", "Prioritised findings", "F-003"],
        "title": "The escalation was applied to the wrong base price",
        "marks": [
            ("escalation", "Jun 2025: +2.5% applied to the old price · $11.53 billed vs $12.30"),
            ("narrative", "15 invoice lines · USD 82,107.94 potential underbilling"),
        ],
        "say": [
            "Then in June 2025, the two-and-a-half percent escalation was applied, but to the wrong base price: "
            "eleven fifty-three instead of twelve thirty.",
            "Across fifteen invoice lines, that's about eighty-two thousand dollars of potential underbilling.",
            "(pause)",
        ],
    },
    {
        "img": "04_finding_evidence",
        "path": ["Leakage Analysis", "Prioritised findings", "F-003", "Evidence"],
        "title": "Every number traces to a clause and an invoice line",
        "marks": [
            ("amendment", "Clause AM1.1, quoted from page 4"),
            ("calculation", "Deterministic calculation: no AI arithmetic"),
            ("lines", "Every affected invoice line"),
            ("action", "Recommended action and draft rebilling note"),
        ],
        "say": [
            "Every number is traceable to the clause and the invoice line, and Finance gets a recommended action "
            "and a draft rebilling note.",
        ],
    },
    {
        "img": "05_data_exceptions",
        "path": ["Review Queue", "Data exceptions"],
        "title": "It knows when not to calculate",
        "marks": [
            ("il00801", "EUR invoice vs USD contract: no FX policy, no number"),
            ("caption", "Held lines are never counted as matches or leakage"),
        ],
        "say": [
            "What the system refuses to do matters just as much. An invoice in euros against a dollar contract, "
            "with no approved exchange-rate policy? No number. It goes to a person. Duplicates, invalid dates and "
            "ambiguous clauses go to review too. The system never guesses.",
        ],
    },
    {
        "img": "06_review_queue",
        "path": ["Review Queue", "Findings to validate", "F-003"],
        "title": "Finance decides",
        "marks": [
            ("status", "Awaiting review"),
            ("controls", "Decision left to Finance · nothing recorded"),
        ],
        "say": [
            "And it doesn't replace Finance judgement. Each finding is presented for human validation, and the "
            "decision is captured in an audit trail.",
        ],
    },
]

CSS = """
:root{--ink:#181C23;--card:#282A27;--orange:#FFAD28;--cream:#FFF2DF;--gray:#D0CFC8;--coral:#FF4F59}
*{box-sizing:border-box}
html,body{margin:0;height:100%;background:var(--ink);color:#fff;
  font-family:'Funnel Sans','Segoe UI',system-ui,sans-serif;overflow:hidden}
header{height:84px;display:flex;align-items:center;gap:22px;padding:0 40px}
.step{font-size:15px;font-weight:700;color:var(--ink);background:var(--orange);border-radius:999px;
  padding:6px 14px;white-space:nowrap}
.titles{display:flex;flex-direction:column;gap:6px;min-width:0}
h1{margin:0;font-size:26px;font-weight:700;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.crumbs{display:flex;flex-wrap:wrap;align-items:center;gap:6px;font-size:14px;color:var(--gray)}
.crumbs span.c{background:var(--card);border:1px solid #3a3d38;border-radius:6px;padding:2px 9px;color:#fff}
.crumbs span.sep{color:var(--orange)}
.tag{margin-left:auto;font-size:13px;color:var(--gray);text-align:right;white-space:nowrap}
.tag b{color:var(--coral);letter-spacing:.06em}
main{position:absolute;top:84px;bottom:44px;left:0;right:0;display:flex;align-items:center;justify-content:center;
  padding:8px 40px 12px}
.frame{position:relative;background:#fff;border-radius:10px;box-shadow:0 12px 40px rgba(0,0,0,.45);
  overflow:hidden}
.frame img{display:block;width:100%;height:100%}
.mark{position:absolute;border:3px solid var(--orange);border-radius:8px;opacity:0;transition:opacity .25s,box-shadow .3s}
.mark.on{opacity:1}
.mark.now{border-width:4px;box-shadow:0 0 0 4000px rgba(24,28,35,.42)}
.mark .n{position:absolute;top:-13px;left:-13px;width:26px;height:26px;border-radius:50%;background:var(--orange);
  color:var(--ink);font-weight:700;font-size:14px;display:flex;align-items:center;justify-content:center}
.label{position:absolute;z-index:3;max-width:46%;background:var(--orange);color:var(--ink);font-weight:700;
  font-size:16px;line-height:1.25;padding:7px 12px;border-radius:7px;box-shadow:0 4px 14px rgba(0,0,0,.3);
  opacity:0;transition:opacity .25s;pointer-events:none}
.label.on{opacity:1}
footer{position:absolute;bottom:0;left:0;right:0;height:44px;display:flex;align-items:center;justify-content:center;gap:10px}
.dot{width:10px;height:10px;border-radius:50%;background:#3a3d38}
.dot.on{background:var(--orange)}
.hint{position:absolute;right:40px;font-size:12px;color:#8d8b85}
#script{position:absolute;left:40px;right:40px;bottom:52px;background:rgba(40,42,39,.97);border:1px solid #4a4d47;
  border-radius:10px;padding:16px 22px;font-size:18px;line-height:1.45;color:#fff;display:none;z-index:9}
#script.show{display:block}
#script p{margin:0 0 8px}
#script .k{font-size:12px;letter-spacing:.08em;color:var(--orange);font-weight:700;margin-bottom:6px}
"""

JS = """
const S = JSON.parse(document.getElementById('data').textContent);
let si = 0, mi = 0;  // mi = number of highlights shown on this screen
const $ = q => document.querySelector(q);
function fit(){
  const s = S[si], m = $('main'), r = m.getBoundingClientRect();
  const aw = r.width - 80, ah = r.height - 20, k = Math.min(aw / s.w, ah / s.h, 1.45);
  const f = $('.frame'); f.style.width = (s.w * k) + 'px'; f.style.height = (s.h * k) + 'px';
}
function render(){
  const s = S[si];
  $('.step').textContent = `Demo ${si + 1} / ${S.length}`;
  $('h1').textContent = s.title;
  $('.crumbs').innerHTML = s.path.map(p => `<span class="c">${p}</span>`).join('<span class="sep">›</span>');
  const f = $('.frame');
  f.innerHTML = `<img src="${s.src}" alt="${s.title}">`;
  s.marks.forEach((m, i) => {
    const [x, y, w, h] = m.box;
    const d = document.createElement('div');
    d.className = 'mark' + (i < mi ? ' on' : '') + (i === mi - 1 ? ' now' : '');
    Object.assign(d.style, {left: 100 * x / s.w + '%', top: 100 * y / s.h + '%',
                            width: 100 * w / s.w + '%', height: 100 * h / s.h + '%'});
    d.innerHTML = `<span class="n">${i + 1}</span>`;
    f.appendChild(d);
    if (i === mi - 1) {
      const l = document.createElement('div');
      l.className = 'label on'; l.textContent = m.label; f.appendChild(l);
      const below = y + h + 60 < s.h, right = x / s.w > 0.5;
      l.style.top = below ? (100 * (y + h + 10) / s.h) + '%' : '';
      l.style.bottom = below ? '' : (100 * (s.h - y + 10) / s.h) + '%';
      if (right) l.style.right = (100 * (s.w - x - w) / s.w) + '%'; else l.style.left = (100 * x / s.w) + '%';
    }
  });
  document.querySelectorAll('.dot').forEach((d, i) => d.classList.toggle('on', i === si));
  $('#script').innerHTML = '<div class="k">SAY</div>' + s.say.map(p => `<p>${p}</p>`).join('');
  fit();
}
function next(){ if (mi < S[si].marks.length) mi++; else if (si < S.length - 1) { si++; mi = 0; } render(); }
function prev(){ if (mi > 0) mi--; else if (si > 0) { si--; mi = S[si].marks.length; } render(); }
document.addEventListener('keydown', e => {
  if (['ArrowRight', ' ', 'PageDown', 'Enter'].includes(e.key)) { e.preventDefault(); next(); }
  else if (['ArrowLeft', 'PageUp', 'Backspace'].includes(e.key)) { e.preventDefault(); prev(); }
  else if (e.key === 'Home') { si = 0; mi = 0; render(); }
  else if (e.key.toLowerCase() === 'n') $('#script').classList.toggle('show');
  else if (e.key.toLowerCase() === 'f') {
    if (document.fullscreenElement) document.exitFullscreen(); else document.documentElement.requestFullscreen();
  }
});
document.addEventListener('click', e => { if (!e.target.closest('#script')) next(); });
window.addEventListener('resize', fit);
render();
"""


def main() -> None:
    boxes = json.loads((SRC / "boxes.json").read_text(encoding="utf-8"))
    data = []
    for st in STEPS:
        b = boxes[st["img"]]
        png = base64.b64encode((SRC / f"{st['img']}.png").read_bytes()).decode()
        data.append(
            {
                "src": f"data:image/png;base64,{png}",
                "w": b["w"],
                "h": b["h"],
                "title": html.escape(st["title"]),
                "path": [html.escape(p) for p in st["path"]],
                "marks": [{"box": b["marks"][k], "label": lab} for k, lab in st["marks"]],
                "say": [html.escape(p) for p in st["say"]],
            }
        )
    dots = "".join('<span class="dot"></span>' for _ in STEPS)
    page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>AI Revenue Leakage Hunter · Demo walkthrough</title>
<style>{CSS}</style></head>
<body>
<header><span class="step"></span><div class="titles"><h1></h1><div class="crumbs"></div></div>
<div class="tag"><b>SYNTHETIC · POTENTIAL · UNVALIDATED</b><br>Screens captured from the prototype, offline demo mode</div></header>
<main><div class="frame"></div></main>
<div id="script"></div>
<footer>{dots}<span class="hint">→ next · ← back · N script · F full screen</span></footer>
<script type="application/json" id="data">{json.dumps(data)}</script>
<script>{JS}</script>
</body></html>
"""
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(page, encoding="utf-8")
    print(f"wrote {OUT} ({OUT.stat().st_size // 1024} KB, {len(STEPS)} screens)")


if __name__ == "__main__":
    main()
