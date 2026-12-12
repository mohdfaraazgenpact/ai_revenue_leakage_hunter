"""Build the recorded-pitch deck from the Genpact template (plan v13, mentor-approved).

Five pitch slides (slide 3, the Meridian case, is hidden as the fallback for the demo page), then an
appendix: A1 end-to-end flow, A2 where each step lives, A3 the $82,107.94 line by line, A4 pilot.

Usage: python scripts/build_pitch_deck.py <genpact-brand-guidelines skill dir> outputs/deck/AI_Revenue_Leakage_Hunter_pitch.pptx
Needs python-pptx. Figures are hard-coded from the synthetic run (fingerprint cca8a43cec67): re-check them if the data is regenerated.
"""

import sys

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.dml import MSO_LINE
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, MSO_AUTO_SIZE, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt

SK = sys.argv[1]
OUT = sys.argv[2]
FONT = "Funnel Sans"
BLACK = RGBColor(0x18, 0x1C, 0x23)
DARK2 = RGBColor(0x28, 0x2A, 0x27)
ORANGE = RGBColor(0xFF, 0xAD, 0x28)
CREAM = RGBColor(0xFF, 0xF2, 0xDF)
MUTED = RGBColor(0x6D, 0x70, 0x6B)
CORAL = RGBColor(0xFF, 0x4F, 0x59)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
GRAY = RGBColor(0xD0, 0xCF, 0xC8)

prs = Presentation(f"{SK}/assets/genpact-template.pptx")
L = prs.slide_masters[0].slide_layouts


def ph(slide, idx):
    for p in slide.placeholders:
        if p.placeholder_format.idx == idx:
            return p
    raise KeyError(idx)


def drop(slide, *idxs):
    for i in idxs:
        try:
            e = ph(slide, i)._element
            e.getparent().remove(e)
        except KeyError:
            pass


def write(shape, paras, anchor=None, align=None):
    """paras: list of paragraphs; each a list of (text, size, bold, color[, italic]) runs,
    or a dict {'runs': [...], 'space_after': pt, 'align': ...}."""
    tf = shape.text_frame
    tf.clear()
    tf.word_wrap = True
    tf.auto_size = MSO_AUTO_SIZE.NONE
    if anchor is not None:
        tf.vertical_anchor = anchor
    first = True
    for para in paras:
        if isinstance(para, dict):
            runs, sa, al = para["runs"], para.get("space_after", 6), para.get("align", align)
        else:
            runs, sa, al = para, 6, align
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        p.space_after = Pt(sa)
        p.space_before = Pt(0)
        p.line_spacing = 1.0
        if al is not None:
            p.alignment = al
        # no bullets inherited from the layout
        pPr = p._p.get_or_add_pPr()
        for b in pPr.findall(qn("a:buNone")):
            pPr.remove(b)
        pPr.insert(0, pPr.makeelement(qn("a:buNone"), {}))
        pPr.set("marL", "0")
        pPr.set("indent", "0")
        for r in runs:
            text, size, bold, color = r[:4]
            italic = r[4] if len(r) > 4 else False
            if text.startswith("\n"):
                p.add_line_break()
                text = text[1:]
            run = p.add_run()
            run.text = text
            f = run.font
            f.name = FONT
            f.size = Pt(size)
            f.bold = bold
            f.italic = italic
            f.color.rgb = color


def fill(shape, color, line=None):
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    if line is None:
        shape.line.fill.background()
    else:
        shape.line.color.rgb = line


def textbox(slide, x, y, w, h, paras, anchor=MSO_ANCHOR.TOP, align=None):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.margin_left = tf.margin_right = Inches(0)
    write(tb, paras, anchor=anchor, align=align)
    return tb


def place(shape, x=None, y=None, w=None, h=None):
    # pin the inherited geometry first, so setting one axis doesn't zero the others
    cur = (shape.left, shape.top, shape.width, shape.height)
    shape.left, shape.top, shape.width, shape.height = cur
    if x is not None:
        shape.left = Inches(x)
    if y is not None:
        shape.top = Inches(y)
    if w is not None:
        shape.width = Inches(w)
    if h is not None:
        shape.height = Inches(h)


def title(slide, text, color=BLACK, size=36):
    write(ph(slide, 0), [[(text, size, True, color)]])


def notes(slide, text):
    slide.notes_slide.notes_text_frame.text = text.strip()


# ------------------------------------------------------------------ 1. Hook
s = prs.slides.add_slide(L[1])
ph(s, 10).insert_picture(f"{SK}/assets/images/cover-abstract.jpg")
t = ph(s, 0)
place(t, x=1.0, y=2.2, w=5.5, h=2.45)
write(
    t,
    [
        {"runs": [("The contract says one thing.", 28, True, WHITE)], "space_after": 2},
        {"runs": [("The invoice says another.", 28, True, WHITE)], "space_after": 2},
        {"runs": [("The cash never tells you why.", 28, True, ORANGE)], "space_after": 0},
    ],
    anchor=MSO_ANCHOR.BOTTOM,
)
b = ph(s, 2)
place(b, x=1.0, y=5.0, w=5.3, h=0.9)
write(
    b,
    [
        {"runs": [("AI Revenue Leakage Hunter", 22, True, WHITE)], "space_after": 2},
        {"runs": [("Recover the revenue you've already earned.", 16, False, GRAY, True)]},
    ],
)
textbox(
    s,
    1.0,
    6.1,
    5.3,
    0.8,
    [
        [
            ("The question: ", 16, True, ORANGE),
            ("what should we have invoiced, and what happened to the difference?", 16, False, GRAY),
        ]
    ],
)
notes(
    s,
    """
[about 50 s] Pause after the opening three lines.

The contract says one thing. The invoice says another. The cash never tells you why.

The question isn't just "what did we invoice?" It's "what should we have invoiced, and what happened to the difference?"

I'm [name], and this is AI Revenue Leakage Hunter.

In order-to-cash, pricing lives in contracts: base prices, annual escalations, and amendments signed months later, sometimes on page four of a PDF. Billing runs from a price master. When the two drift apart, nothing necessarily raises an alert.

A customer is unlikely to tell you they've been underbilled. So the gap repeats on every invoice, and compounds with every escalation. Today, finding it means someone reading contracts line by line against invoices. That doesn't scale.
""",
)

# ------------------------------------------------------------------ 2. Opportunity, gap, solution
s = prs.slides.add_slide(L[9])
title(s, "The opportunity, the gap and the solution")
COLS = (1.09, 5.14, 9.18)
CW = 3.55
for i, (x, head) in enumerate(
    zip(COLS, ("THE OPPORTUNITY", "THE GAP", "THE SOLUTION"), strict=True), 1
):
    dot = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x), Inches(1.4), Inches(0.4), Inches(0.4))
    fill(dot, ORANGE)
    write(dot, [[(str(i), 16, True, BLACK)]], anchor=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.CENTER)
    dot.text_frame.margin_left = dot.text_frame.margin_right = Inches(0)
    textbox(
        s, x + 0.55, 1.42, CW - 0.55, 0.4, [[(head, 16, True, MUTED)]], anchor=MSO_ANCHOR.MIDDLE
    )

# Column 1: opportunity
x = COLS[0]
for y, big, lab in ((2.0, "$1B", "in billings"), (2.85, "× 1%", "planning assumption")):
    textbox(s, x, y, 1.6, 0.75, [[(big, 40, True, BLACK)]], anchor=MSO_ANCHOR.MIDDLE)
    textbox(s, x + 1.65, y, CW - 1.65, 0.75, [[(lab, 16, False, MUTED)]], anchor=MSO_ANCHOR.MIDDLE)
rule = s.shapes.add_connector(
    MSO_CONNECTOR.STRAIGHT, Inches(x), Inches(3.78), Inches(x + CW), Inches(3.78)
)
rule.line.color.rgb = BLACK
rule.line.width = Pt(1.5)
card = s.shapes.add_shape(
    MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(3.98), Inches(CW), Inches(1.75)
)
card.adjustments[0] = 0.08
fill(card, ORANGE)
card.text_frame.margin_left = Inches(0.25)
write(
    card,
    [
        {"runs": [("= $10M", 48, True, BLACK)], "space_after": 0},
        {"runs": [("potential leakage to investigate", 16, True, BLACK)]},
    ],
    anchor=MSO_ANCHOR.MIDDLE,
    align=PP_ALIGN.LEFT,
)
textbox(
    s,
    x,
    5.85,
    CW,
    0.5,
    [[("Illustrative: not a measured result or a recovery forecast.", 12, False, MUTED)]],
)

# Column 2: the gap
x = COLS[1]
steps = ("Contract", "Entitlement", "Invoice", "Finance action and cash")
for i, lab in enumerate(steps):
    y = 2.0 + i * 0.78
    box = s.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(3.1), Inches(0.52)
    )
    fill(box, CREAM)
    box.text_frame.margin_left = Inches(0.2)
    write(box, [[(lab, 16, True, BLACK)]], anchor=MSO_ANCHOR.MIDDLE)
    if i < len(steps) - 1:
        gap = s.shapes.add_connector(
            MSO_CONNECTOR.STRAIGHT,
            Inches(x + 1.55),
            Inches(y + 0.52),
            Inches(x + 1.55),
            Inches(y + 0.78),
        )
        gap.line.color.rgb = MUTED
        gap.line.width = Pt(1.5)
        gap.line.dash_style = MSO_LINE.DASH
        textbox(
            s, x + 1.68, y + 0.5, 0.3, 0.3, [[("?", 16, True, ORANGE)]], anchor=MSO_ANCHOR.MIDDLE
        )
bar = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(5.2), Inches(0.08), Inches(1.15))
fill(bar, ORANGE)
textbox(
    s,
    x + 0.25,
    5.2,
    CW - 0.25,
    1.15,
    [[("Where can contractual value be lost between entitlement and cash?", 16, True, BLACK)]],
    anchor=MSO_ANCHOR.MIDDLE,
)

# Column 3: the solution
x = COLS[2]
chips = (
    ("Read", "contract terms"),
    ("Reconcile", "contract vs invoice"),
    ("Evidence", "clause + invoice line"),
    ("Act", "Finance decides"),
)
for i, (head, sub) in enumerate(chips):
    cx, cy = x + (i % 2) * 1.9, 2.0 + (i // 2) * 1.05
    chip = s.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, Inches(cx), Inches(cy), Inches(1.65), Inches(0.82)
    )
    last = i == 3
    fill(chip, BLACK if last else CREAM)
    chip.text_frame.margin_left = chip.text_frame.margin_right = Inches(0.05)
    write(
        chip,
        [
            {"runs": [(f"{i + 1}  {head}", 16, True, WHITE if last else BLACK)], "space_after": 0},
            {"runs": [(sub, 12, False, GRAY if last else MUTED)]},
        ],
        anchor=MSO_ANCHOR.MIDDLE,
        align=PP_ALIGN.CENTER,
    )
textbox(
    s,
    x,
    4.1,
    CW,
    1.55,
    [
        {
            "runs": [("AI ", 16, True, BLACK), ("extracts and explains.", 16, False, BLACK)],
            "space_after": 6,
        },
        {
            "runs": [
                ("Deterministic rules ", 16, True, BLACK),
                ("reconcile and quantify.", 16, False, BLACK),
            ],
            "space_after": 6,
        },
        {"runs": [("Finance ", 16, True, BLACK), ("validates and decides.", 16, False, BLACK)]},
    ],
)
demo = s.shapes.add_shape(
    MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(5.75), Inches(CW), Inches(0.6)
)
fill(demo, BLACK)
write(
    demo,
    [[("▶  Demo: one case, end to end", 16, True, WHITE)]],
    anchor=MSO_ANCHOR.MIDDLE,
    align=PP_ALIGN.CENTER,
)
demo.click_action.hyperlink.address = "../HTML/demo_walkthrough.html"
textbox(
    s,
    1.09,
    6.5,
    11.64,
    0.35,
    [
        [
            (
                "MGI Research reports revenue leakage of at least 3–5% across the wider monetisation process. We "
                "address contract-price leakage only, so 1% is our planning assumption.",
                12,
                False,
                MUTED,
            )
        ]
    ],
)
notes(
    s,
    """
[about 50 s]

How much value could be hiding here? MGI Research puts revenue leakage at three to five percent, but across the whole monetisation process. We address a narrower problem: the gap between contractual entitlement and invoiced price. So we deliberately plan on one percent.

For an illustrative business with one billion dollars of billings in scope, that's ten million dollars of potential leakage to investigate. Not ten million recovered: ten million to investigate, validate and quantify.

The value is lost between the entitlement and the cash.

AI reads the contract: prices, escalations and amendments, even rates written in words, like "two and one-half percent". Deterministic rules reprice every invoice line against that entitlement. Every finding carries its evidence.

AI extracts and explains. Deterministic rules reconcile and quantify. Finance validates and decides. The AI never does the money.

Let me show you one example.

>> SWITCH TO THE DEMO PAGE (browser, full screen; or click "Demo"). Press the right arrow for each highlight. Lines: docs/pitch_script.md section 3, or press N on the page.
""",
)

# ------------------------------------------------------------------ 3. Meridian case (hidden fallback)
s = prs.slides.add_slide(L[21])
s._element.set("show", "0")  # hidden: skipped in the slide show; type 3 + Enter to jump to it
drop(s, 3)
title(s, "One case: Meridian Freightways")
write(ph(s, 2), [[("One contract. One amendment. One measurable discrepancy.", 20, False, MUTED)]])
left = ph(s, 12)
lx = left.left
left._element.getparent().remove(left._element)
rows = [
    ("Period", "Contract", "Billed", "Gap"),
    ("Jun–Sep 2024\nbefore amendment", "$11.25", "$11.25", "Match"),
    ("Oct 2024–May 2025\namendment AM1.1", "$12.00", "$11.25", "$0.75"),
    ("Jun–Dec 2025\n+2.5% escalation", "$12.30", "$11.53", "$0.77"),
]
tbl = s.shapes.add_table(4, 4, lx, Inches(2.2), Inches(5.6), Inches(3.3)).table
for i, w in enumerate((2.4, 1.2, 1.0, 1.0)):
    tbl.columns[i].width = Inches(w)
for r, row in enumerate(rows):
    tbl.rows[r].height = Inches(0.6 if r == 0 else 0.9)
    for c, val in enumerate(row):
        cell = tbl.cell(r, c)
        cell.margin_left = cell.margin_right = Inches(0.1)
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        cell.fill.solid()
        if r == 0:
            cell.fill.fore_color.rgb = BLACK
            write(cell, [[(val, 14, True, WHITE)]])
        else:
            cell.fill.fore_color.rgb = CREAM
            if c == 0:
                top, sub = val.split("\n")
                write(
                    cell,
                    [
                        {"runs": [(top, 16, True, BLACK)], "space_after": 0},
                        {"runs": [(sub, 12, False, MUTED)]},
                    ],
                )
            else:
                write(cell, [[(val, 16, c == 3 and r > 1, BLACK)]])
textbox(
    s,
    1.09,
    5.75,
    5.6,
    0.6,
    [
        [
            ("The escalation was applied, but to the wrong base price. ", 14, True, BLACK),
            ("The page 4 amendment was never billed.", 14, False, MUTED),
        ]
    ],
)
right = ph(s, 15)
place(right, x=7.2, y=2.2, w=5.5, h=4.15)
fill(right, CREAM)
right.text_frame.margin_left = right.text_frame.margin_right = Inches(0.4)
write(
    right,
    [
        {"runs": [("SYNTHETIC  ·  POTENTIAL  ·  UNVALIDATED", 12, True, CORAL)], "space_after": 10},
        {"runs": [("$82,107.94", 60, True, CORAL)], "space_after": 2},
        {"runs": [("Potential underbilling", 20, True, BLACK)], "space_after": 14},
        {"runs": [("15 invoice lines · Oct 2024 to Dec 2025", 16, False, BLACK)], "space_after": 4},
        {
            "runs": [("USD 12.00 (AM1) × (1 + 2.5%) = USD 12.30", 16, False, BLACK)],
            "space_after": 14,
        },
        {"runs": [("Clause AM1.1 · page 4 · Finding F-003", 14, False, MUTED)], "space_after": 2},
        {"runs": [("Status: awaiting Finance review", 14, True, BLACK)]},
    ],
    anchor=MSO_ANCHOR.MIDDLE,
)
notes(
    s,
    """
[HIDDEN FALLBACK. Skipped in the slide show. Use it only if the demo page fails: in the slide show, type 3 and press Enter. Say the demo lines over it.]

Here's one case from our synthetic dataset: Meridian Freightways. The dates you'll see, 2024 and 2025, are a deliberate synthetic history, built to test amendments and escalations.

The original unit price was eleven twenty-five. On page four, an amendment raises it to twelve dollars from September 2024. The amendment is in the contract. The invoice records never picked it up.

Then in June 2025, the two-and-a-half percent escalation was applied, but to the wrong base price: eleven fifty-three instead of twelve thirty.

Across fifteen invoice lines, that's about eighty-two thousand dollars of potential underbilling. [PAUSE]

Every number is traceable to the clause and the invoice line, and Finance gets a recommended action and a draft rebilling note.

What the system refuses to do matters just as much. An invoice in euros against a dollar contract, with no approved exchange-rate policy? No number. It goes to a person. Duplicates, invalid dates and ambiguous clauses go to review too. The system never guesses.

And it doesn't replace Finance judgement. Each finding is presented for human validation, and the decision is captured in an audit trail.

>> Then slide 4.
""",
)

# ------------------------------------------------------------------ 4. Detection to cash
s = prs.slides.add_slide(L[14])
drop(s, 3)
title(s, "Detection is not the same as recovery")
stages = [
    (
        17,
        12,
        "Detected",
        "Prototype",
        True,
        "Clause, invoice line and calculation for each finding",
        "F-003: $82,107.94 potential",
    ),
    (
        25,
        21,
        "Validated",
        "Prototype",
        True,
        "Finance review queue, with every decision audit-logged",
        "F-003: awaiting review",
    ),
    (
        26,
        22,
        "Billed",
        "Pilot scope",
        False,
        "Billing correction, from the draft rebilling note",
        "F-003: not yet",
    ),
    (
        27,
        23,
        "Collected",
        "Pilot scope",
        False,
        "Receivable and cash reconciliation",
        "F-003: not yet tracked",
    ),
]
for top_i, body_i, name, status, built, desc, case in stages:
    box = ph(s, top_i)
    place(box, y=1.8, h=1.35)
    fill(box, ORANGE if built else CREAM)
    write(
        box,
        [
            {"runs": [(name, 24, True, BLACK)], "space_after": 2},
            {"runs": [(status, 16, True, BLACK if built else MUTED)]},
        ],
        anchor=MSO_ANCHOR.MIDDLE,
        align=PP_ALIGN.CENTER,
    )
    body = ph(s, body_i)
    place(body, y=3.4, h=1.6)
    write(
        body,
        [
            {"runs": [(desc, 16, False, BLACK)], "space_after": 10},
            {"runs": [(case, 16, True, MUTED)]},
        ],
    )
textbox(
    s,
    1.09,
    5.15,
    11.64,
    0.6,
    [[("Detected  ≠  validated  ≠  billed  ≠  collected", 28, True, BLACK)]],
    align=PP_ALIGN.CENTER,
)
textbox(
    s,
    1.09,
    5.9,
    11.64,
    0.4,
    [
        [
            (
                "All figures are synthetic, potential and unvalidated. Nothing shown is recovered revenue.",
                12,
                False,
                MUTED,
            )
        ]
    ],
    align=PP_ALIGN.CENTER,
)
notes(
    s,
    """
[about 25 s]

Detected is not validated, validated is not billed, and billed is not collected.

Today the prototype covers detection and the Finance review workflow, with an audit trail. Billing correction, receivables and cash receipt are the target operating model we'd take into a pilot.
""",
)

# ------------------------------------------------------------------ 5. Proof, ask, ecosystem, close (dark)
s = prs.slides.add_slide(L[7])
title(s, "What we've shown, and what we need", color=WHITE)
sub = ph(s, 2)
place(sub, h=0.85)
write(
    sub,
    [
        [
            (
                "The breakthrough isn't another dashboard. It's evidence that connects what the business "
                "earned with what it billed.",
                20,
                False,
                ORANGE,
                True,
            )
        ]
    ],
)
proof = ph(s, 12)
place(proof, y=2.15, h=2.95, w=5.8)
items = [
    ("Evidence", "the clause and page behind every finding"),
    ("Calculation", "deterministic, traceable to invoice lines"),
    ("Control", "uncertain cases go to review, never guessed"),
    ("Audit", "Finance decision and audit trail"),
    ("Build", "working prototype, synthetic data, 100 tests"),
    ("AI evaluation", "development set, not blind; blind test next"),
]
write(
    proof,
    [{"runs": [("WHAT WE'VE SHOWN", 16, True, GRAY)], "space_after": 8}]
    + [
        {"runs": [(h + "  ", 16, True, WHITE), (d, 16, False, GRAY)], "space_after": 6}
        for h, d in items
    ],
)
ask = ph(s, 14)
place(ask, x=7.2, y=2.15, w=5.53, h=2.95)
fill(ask, DARK2)
ask.text_frame.margin_left = ask.text_frame.margin_right = Inches(0.4)
write(
    ask,
    [
        {"runs": [("THE ASK", 16, True, ORANGE)], "space_after": 10},
        {
            "runs": [
                ("A Finance partner", 18, True, WHITE),
                ("\nto validate the rules and the workflow", 16, False, GRAY),
            ],
            "space_after": 12,
        },
        {
            "runs": [
                ("Time with Finance platform owners", 18, True, WHITE),
                ("\nto see where this fits alongside existing tools", 16, False, GRAY),
            ],
            "space_after": 12,
        },
        {
            "runs": [
                ("Sponsorship for a controlled pilot", 18, True, WHITE),
                ("\non authorised data", 16, False, GRAY),
            ]
        },
    ],
    anchor=MSO_ANCHOR.MIDDLE,
)
# Ecosystem strip: complements, does not replace
strip = s.shapes.add_shape(
    MSO_SHAPE.RECTANGLE, Inches(1.09), Inches(5.35), Inches(11.64), Inches(1.45)
)
fill(strip, DARK2)
textbox(
    s,
    1.3,
    5.42,
    4.5,
    1.32,
    [
        {
            "runs": [("COMPLEMENTS THE EXISTING FINANCE ECOSYSTEM", 12, True, ORANGE)],
            "space_after": 4,
        },
        {
            "runs": [
                (
                    "Designed to complement existing Finance platforms, not replace them. The precise integration "
                    "points would be validated with platform owners.",
                    16,
                    False,
                    WHITE,
                )
            ]
        },
    ],
    anchor=MSO_ANCHOR.MIDDLE,
)
eco = (
    ("AP Suite, existing tools", "role to be validated", False),
    ("Finance One", "role to be validated", False),
    ("Revenue Leakage Hunter", "contract-to-cash bridge", True),
)
for i, (head, note, ours) in enumerate(eco):
    ex = 5.92 + i * 2.32
    chip = s.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, Inches(ex), Inches(5.5), Inches(2.08), Inches(1.15)
    )
    fill(chip, BLACK, line=ORANGE if ours else GRAY)
    chip.line.width = Pt(2 if ours else 0.75)
    if not ours:
        chip.line.dash_style = MSO_LINE.DASH
    chip.text_frame.margin_left = chip.text_frame.margin_right = Inches(0.06)
    write(
        chip,
        [
            {"runs": [(head, 16, True, ORANGE if ours else WHITE)], "space_after": 0},
            {"runs": [(note, 12, False, GRAY)]},
        ],
        anchor=MSO_ANCHOR.MIDDLE,
        align=PP_ALIGN.CENTER,
    )
    if i < 2:
        textbox(
            s,
            ex + 2.04,
            5.85,
            0.32,
            0.45,
            [[("+", 18, True, GRAY)]],
            anchor=MSO_ANCHOR.MIDDLE,
            align=PP_ALIGN.CENTER,
        )
notes(
    s,
    """
[about 1:00]

What's proven today: every finding comes with clause-level evidence and a deterministic calculation. Anything uncertain goes to review, and every decision is logged. It's a working prototype on synthetic data, with a hundred automated tests.

On our development set, the AI version read every key contract field correctly and found all the seeded leakage, with no false overbilling. To be clear, that's a development set, not a blind test. Our next milestone is a blind test on contracts the system has never seen.

It's designed to complement existing Finance platforms, not replace them. The precise integration points would be validated with platform owners.

What we need: a Finance partner to validate the rules and the workflow, time with the owners of our existing Finance platforms to see where this fits, and sponsorship for a controlled pilot on authorised data.

[PAUSE. Look at the camera.]

The breakthrough isn't another dashboard that reports what happened. It's connecting what the business was entitled to earn with what it billed, and giving Finance the evidence to act on the difference.

Thank you.
""",
)

# ------------------------------------------------------------------ Appendix divider
s = prs.slides.add_slide(L[4])
write(ph(s, 0), [[("Appendix", 40, True, BLACK)]])
body = ph(s, 2)
place(body, w=6.5, h=1.9)
write(
    body,
    [
        {"runs": [(t, 18, False, BLACK)], "space_after": 6}
        for t in (
            "A1  End-to-end business flow",
            "A2  Where each step lives",
            "A3  The $82,107.94, line by line",
            "A4  Pilot proposition",
        )
    ],
)
notes(s, "Appendix: for questions only. Not part of the recorded pitch.")

# ------------------------------------------------------------------ A1. End-to-end business flow
s = prs.slides.add_slide(L[9])
title(s, "A1 · End-to-end business flow")
BW, BH = 2.05, 0.95
COLX = (1.09, 3.48, 5.87, 8.26, 10.65)
ROWY = (1.35, 2.85, 4.35, 5.8)


def node(col, row, text, built=True, tag=None, w=BW, h=BH, dy=0.0):
    x, y = COLX[col], ROWY[row] + dy
    shp = s.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h)
    )
    if built:
        fill(shp, CREAM, line=ORANGE)
        shp.line.width = Pt(1.5)
    else:
        fill(shp, WHITE, line=MUTED)
        shp.line.width = Pt(1.25)
        shp.line.dash_style = MSO_LINE.DASH
    shp.text_frame.margin_left = shp.text_frame.margin_right = Inches(0.06)
    shp.text_frame.margin_top = shp.text_frame.margin_bottom = Inches(0.03)
    write(
        shp,
        [
            {"runs": [(text, 16, True, BLACK)], "space_after": 1},
            {
                "runs": [
                    (tag or ("BUILT IN POC" if built else "PROPOSED FOR PILOT"), 12, True, MUTED)
                ]
            },
        ],
        anchor=MSO_ANCHOR.MIDDLE,
        align=PP_ALIGN.CENTER,
    )
    return (x, y, w, h)


def diamond(col, row, text):
    x, y, w, h = COLX[col] - 0.05, ROWY[row] - 0.1, BW + 0.1, BH + 0.2
    shp = s.shapes.add_shape(MSO_SHAPE.DIAMOND, Inches(x), Inches(y), Inches(w), Inches(h))
    fill(shp, WHITE, line=BLACK)
    shp.line.width = Pt(1.25)
    shp.text_frame.margin_left = shp.text_frame.margin_right = Inches(0)
    write(shp, [[(text, 14, True, BLACK)]], anchor=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.CENTER)
    return (x, y, w, h)


def arrow(x1, y1, x2, y2, label=None, lx=0.08, ly=-0.32, lw=1.2):
    c = s.shapes.add_connector(
        MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2)
    )
    c.line.color.rgb = BLACK
    c.line.width = Pt(1.5)
    ln = c.line._get_or_add_ln()
    ln.append(ln.makeelement(qn("a:tailEnd"), {"type": "triangle", "w": "med", "len": "med"}))
    if label:
        textbox(s, (x1 + x2) / 2 + lx, (y1 + y2) / 2 + ly, lw, 0.3, [[(label, 12, True, MUTED)]])


def right_of(b):
    return b[0] + b[2], b[1] + b[3] / 2


def left_of(b):
    return b[0], b[1] + b[3] / 2


def below(b):
    return b[0] + b[2] / 2, b[1] + b[3]


def above(b):
    return b[0] + b[2] / 2, b[1]


n_in = node(0, 0, "Contracts, orders, invoices")
n_ing = node(1, 0, "Ingest and validate data")
n_ai = node(2, 0, "AI extracts contract terms")
n_ver = node(3, 0, "Verify quoted evidence")
d_ok = diamond(4, 0, "Terms and data reliable?")
n_rev = node(4, 1, "Human review queue")
n_calc = node(3, 1, "Deterministic calculation")
n_cmp = node(2, 1, "Compare expected vs billed")
n_find = node(1, 1, "Prioritised findings")
n_fin = node(0, 1, "Finance validates")
d_just = diamond(0, 2, "Recovery justified?")
n_bill = node(1, 2, "Correct billing or recover", built=False)
n_cash = node(2, 2, "Track receivable and cash", built=False)
n_meas = node(3, 2, "Measure cash recovered", built=False)
n_close = node(0, 3, "Resolve, dispute or close")
for a, b in ((n_in, n_ing), (n_ing, n_ai), (n_ai, n_ver), (n_ver, d_ok)):
    arrow(*right_of(a), *left_of(b))
arrow(*below(d_ok), *above(n_rev), "No", lx=0.08, ly=-0.15)
arrow(
    d_ok[0] + d_ok[2] / 4,
    d_ok[1] + 3 * d_ok[3] / 4,
    n_calc[0] + n_calc[2] / 2,
    n_calc[1],
    "Yes",
    lx=-0.15,
    ly=-0.32,
    lw=0.5,
)
for a, b in ((n_calc, n_cmp), (n_cmp, n_find), (n_find, n_fin)):
    arrow(*left_of(a), *right_of(b))
arrow(*below(n_fin), *above(d_just))
arrow(*right_of(d_just), *left_of(n_bill), "Yes", lx=-0.2, ly=-0.42, lw=0.5)
arrow(*right_of(n_bill), *left_of(n_cash))
arrow(*right_of(n_cash), *left_of(n_meas))
arrow(*below(d_just), *above(n_close), "No / unresolved", lx=0.08, ly=-0.17, lw=1.8)
textbox(
    s,
    COLX[4],
    ROWY[2],
    BW,
    1.6,
    [
        {
            "runs": [("Solid orange", 16, True, BLACK), ("\nbuilt in the PoC", 16, False, BLACK)],
            "space_after": 10,
        },
        {"runs": [("Dashed grey", 16, True, BLACK), ("\nproposed for pilot", 16, False, BLACK)]},
    ],
    anchor=MSO_ANCHOR.MIDDLE,
)
notes(
    s,
    """
Appendix A1, for questions. Solid orange: built in the PoC. Dashed grey: proposed for the pilot. "Correct billing or recover": the PoC drafts a rebilling note only; no corrected invoice is issued. Held lines (human review queue) are never priced. Source: the app's End-to-End Flow page (outputs/3rdNov/screenshots/jury_story/02_end_to_end_journey.png).
""",
)

# ------------------------------------------------------------------ A2. Where each step lives
s = prs.slides.add_slide(L[9])
title(s, "A2 · Where each step lives")
steps = [
    ("Contracts, orders, invoices", "Built in PoC (synthetic data)", "Leakage Analysis"),
    ("Ingest and validate data", "Built in PoC", "Review Queue → Data exceptions"),
    ("AI extracts contract terms", "Built in PoC", "Leakage Analysis → Contract evidence"),
    ("Verify quoted evidence", "Built in PoC", "Contract evidence (✓ / ✗)"),
    ("Human review queue", "Built in PoC", "Review Queue"),
    ("Deterministic calculation", "Built in PoC", "Finding → Calculation"),
    ("Compare expected vs billed", "Built in PoC", "Finding → price chart"),
    ("Prioritised findings", "Built in PoC", "Leakage Analysis"),
    ("Finance validates", "Built in PoC (demo decisions only)", "Review Queue → decision"),
    ("Resolve, dispute or close", "Built in PoC (decision record only)", "Review Queue"),
    ("Correct billing or recover", "Proposed for pilot", "PoC drafts the rebilling note only"),
    ("Track receivable and cash", "Proposed for pilot", "Not in the PoC"),
    ("Measure cash recovered", "Proposed for pilot", "Business Impact: no cash tracking"),
]
tbl = s.shapes.add_table(
    len(steps) + 1, 3, Inches(1.09), Inches(1.3), Inches(11.64), Inches(5.4)
).table
for i, w in enumerate((3.4, 3.9, 4.34)):
    tbl.columns[i].width = Inches(w)
for r, row in enumerate([("Step", "Status", "Where in the PoC app")] + steps):
    tbl.rows[r].height = Inches(0.36)
    for c, val in enumerate(row):
        cell = tbl.cell(r, c)
        cell.margin_left = cell.margin_right = Inches(0.1)
        cell.margin_top = cell.margin_bottom = Inches(0.02)
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        cell.fill.solid()
        if r == 0:
            cell.fill.fore_color.rgb = BLACK
            write(cell, [[(val, 16, True, WHITE)]])
        else:
            pilot = row[1].startswith("Proposed")
            cell.fill.fore_color.rgb = WHITE if pilot else CREAM
            write(cell, [[(val, 16, c == 1, MUTED if (pilot and c == 1) else BLACK)]])
notes(s, "Appendix A2, for questions. Same steps as A1, with where each lives in the prototype.")

# ------------------------------------------------------------------ A3. $82,107.94 line by line
s = prs.slides.add_slide(L[9])
title(s, "A3 · The $82,107.94, line by line")
rows = [
    (
        "Period",
        "Applies",
        "Contract",
        "Billed",
        "Gap / unit",
        "Lines",
        "Units",
        "Potential underbilling",
    ),
    ("Jun–Sep 2024", "Base price A.1", "$11.25", "$11.25", "$0.00", "4", "32,293", "$0.00 (match)"),
    (
        "Oct 2024–May 2025",
        "Amendment AM1.1, from 29 Sep 2024",
        "$12.00",
        "$11.25",
        "$0.75",
        "8",
        "58,301",
        "$43,725.75",
    ),
    (
        "Jun–Dec 2025",
        "AM1.1 + 2.5% escalation (4.2), from 1 Jun 2025",
        "$12.30",
        "$11.53",
        "$0.77",
        "7",
        "49,847",
        "$38,382.19",
    ),
    ("Total, F-003", "Underbilled lines only", "", "", "", "15", "108,148", "$82,107.94"),
]
tbl = s.shapes.add_table(len(rows), 8, Inches(1.09), Inches(1.45), Inches(11.64), Inches(3.4)).table
for i, w in enumerate((2.15, 2.75, 1.0, 0.9, 1.05, 0.7, 1.0, 2.09)):
    tbl.columns[i].width = Inches(w)
for r, row in enumerate(rows):
    tbl.rows[r].height = Inches(0.6 if r == 0 else 0.7)
    for c, val in enumerate(row):
        cell = tbl.cell(r, c)
        cell.margin_left = cell.margin_right = Inches(0.08)
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        cell.fill.solid()
        if r == 0:
            cell.fill.fore_color.rgb = BLACK
            write(cell, [[(val, 14, True, WHITE)]])
        elif r == len(rows) - 1:
            cell.fill.fore_color.rgb = ORANGE
            write(cell, [[(val, 16, True, BLACK)]])
        else:
            cell.fill.fore_color.rgb = CREAM
            write(cell, [[(val, 16 if c != 1 else 14, c in (0, 7), BLACK)]])
textbox(
    s,
    1.09,
    5.15,
    11.64,
    1.4,
    [
        {
            "runs": [
                ("$12.00 × 1.025 = $12.30 ", 16, True, BLACK),
                ("is the contract entitlement. ", 16, False, BLACK),
                ("$11.25 × 1.025 = $11.53125, ", 16, True, BLACK),
                (
                    "invoiced as $11.53: the escalation was applied to the old base.",
                    16,
                    False,
                    BLACK,
                ),
            ],
            "space_after": 8,
        },
        {
            "runs": [
                (
                    "Each line: quantity × per-unit gap; the total is the sum of the lines. Synthetic data; potential, "
                    "not validated by Finance.",
                    14,
                    False,
                    MUTED,
                )
            ]
        },
    ],
)
notes(
    s,
    "Appendix A3, for questions. Recomputed from data/output/line_results.csv; matches the app to the cent.",
)

# ------------------------------------------------------------------ A4. Pilot proposition
s = prs.slides.add_slide(L[9])
title(s, "A4 · Pilot proposition")
textbox(
    s,
    1.09,
    1.3,
    11.64,
    0.75,
    [
        [
            (
                "From a synthetic proof of concept to a controlled pilot: a defined set of contracts, reconciled "
                "against actual billing, with Finance validating the outcomes.",
                18,
                False,
                BLACK,
            )
        ]
    ],
)
measures = [
    ("Coverage", "Contracts and invoice lines analysed"),
    ("Detection", "Potential discrepancies identified"),
    ("Accuracy", "Finance-validated findings ÷ reviewed findings"),
    ("Financial impact", "Validated opportunity value, then cash actually collected"),
    ("Efficiency", "Time to identify and to review a finding"),
    ("Governance", "Evidence traceability and audit completeness"),
]
for i, (head, desc) in enumerate(measures):
    cx, cy = 1.09 + (i % 3) * 3.97, 2.3 + (i // 3) * 1.78
    card = s.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, Inches(cx), Inches(cy), Inches(3.7), Inches(1.5)
    )
    card.adjustments[0] = 0.08
    fill(card, CREAM)
    card.text_frame.margin_left = card.text_frame.margin_right = Inches(0.25)
    write(
        card,
        [
            {"runs": [(head, 20, True, BLACK)], "space_after": 4},
            {"runs": [(desc, 16, False, BLACK)]},
        ],
        anchor=MSO_ANCHOR.MIDDLE,
        align=PP_ALIGN.LEFT,
    )
textbox(
    s,
    1.09,
    5.95,
    11.64,
    0.6,
    [
        [
            ("What the pilot measures. ", 14, True, BLACK),
            (
                "No recovery rate or savings amount is promised before real client data has been validated. Pilot "
                "capabilities are proposed, not production-ready.",
                14,
                False,
                MUTED,
            ),
        ]
    ],
)
notes(s, "Appendix A4, for questions. Source: 3 Nov jury walkthrough, pilot proposition.")

prs.save(OUT)
print("saved", OUT)
