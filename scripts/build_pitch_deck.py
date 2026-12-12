"""Build the six-slide recorded-pitch deck from the Genpact template (plan v12).

Usage: python scripts/build_pitch_deck.py <genpact-brand-guidelines skill dir> outputs/deck/AI_Revenue_Leakage_Hunter_pitch.pptx
Needs python-pptx. Figures are hard-coded from the synthetic run (fingerprint cca8a43cec67): re-check them if the data is regenerated.
"""

import sys

from pptx import Presentation
from pptx.dml.color import RGBColor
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

# ------------------------------------------------------------------ 2. Opportunity
s = prs.slides.add_slide(L[16])
drop(s, 3)
title(s, "A small percentage can be a material opportunity")
stats = [
    (17, 32, "$1B", "Annual billings in scope", "An illustrative business", CREAM),
    (28, 31, "1%", "Planning assumption", "Below published estimates", CREAM),
    (29, 30, "$10M", "Value to investigate", "Potential, before validation", ORANGE),
]
for top_i, body_i, big, lab, sub, col in stats:
    box = ph(s, top_i)
    place(box, y=1.75, h=1.7)
    fill(box, col)
    write(box, [[(big, 66, True, BLACK)]], anchor=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.CENTER)
    body = ph(s, body_i)
    place(body, y=3.65, h=1.2)
    write(
        body,
        [
            {"runs": [(lab, 20, True, BLACK)], "space_after": 4},
            {"runs": [(sub, 16, False, MUTED)]},
        ],
    )
for x, sym in ((4.73, "×"), (8.73, "=")):
    textbox(
        s,
        x,
        2.2,
        0.36,
        0.8,
        [[(sym, 36, True, MUTED)]],
        anchor=MSO_ANCHOR.MIDDLE,
        align=PP_ALIGN.CENTER,
    )
textbox(
    s,
    1.09,
    5.5,
    11.64,
    1.2,
    [
        {
            "runs": [
                (
                    "Illustrative scenario, not a measured result or recovery forecast.",
                    14,
                    True,
                    BLACK,
                )
            ],
            "space_after": 4,
        },
        {
            "runs": [
                (
                    "Published estimates are higher: MGI Research reports revenue leakage of at least 3–5% of "
                    "revenue. Its definition is broader than contract-price leakage, so we do not use it as a "
                    "benchmark. 1% is our planning assumption, to be tested in a controlled pilot.",
                    12,
                    False,
                    MUTED,
                )
            ]
        },
    ],
)
notes(
    s,
    """
[about 30 s]

How much value could be hiding here? MGI Research puts revenue leakage at three to five percent, but across the whole monetisation process. We address a narrower problem: the gap between contractual entitlement and invoiced price. So we deliberately plan on one percent.

For an illustrative business with one billion dollars of billings in scope, that's ten million dollars worth investigating. Not ten million recovered: ten million to investigate, validate and quantify.

We need a systematic way to find the discrepancies, prove which ones are valid, and track which ones turn into cash.
""",
)

# ------------------------------------------------------------------ 3. Solution
s = prs.slides.add_slide(L[10])
title(s, "Connecting contractual entitlement to actual billing")
steps = [
    (
        12,
        "1  Read and interpret",
        "AI extracts prices, escalations, amendments and effective dates",
    ),
    (13, "2  Reconcile and calculate", "Deterministic logic reprices every invoice line"),
    (14, "3  Evidence and review", "Finance gets the clause, the invoice line and the calculation"),
]
for idx, head, desc in steps:
    box = ph(s, idx)
    place(box, w=3.2)
    write(
        box,
        [
            {"runs": [(head, 18, True, BLACK)], "space_after": 4},
            {"runs": [(desc, 16, False, MUTED)]},
        ],
        anchor=MSO_ANCHOR.MIDDLE,
    )
card = ph(s, 25)
place(card, x=6.3, y=1.35, w=6.43, h=5.53)
fill(card, CREAM)
card.text_frame.margin_left = card.text_frame.margin_right = Inches(0.45)
write(
    card,
    [
        {"runs": [("ONE DESIGN RULE", 14, True, MUTED)], "space_after": 10},
        {"runs": [("AI reads the language.", 32, True, BLACK)], "space_after": 2},
        {"runs": [("It never does the money.", 32, True, BLACK)], "space_after": 0},
        {"runs": [(" ", 16, False, BLACK)], "space_after": 0},
        {
            "runs": [
                ("AI  ", 16, True, BLACK),
                (
                    "interprets contract terms, even rates written in words: "
                    "“two and one-half percent (2.5%)”",
                    16,
                    False,
                    BLACK,
                ),
            ],
            "space_after": 8,
        },
        {
            "runs": [
                ("Arithmetic  ", 16, True, BLACK),
                ("calculates every dollar, the same way each time", 16, False, BLACK),
            ],
            "space_after": 8,
        },
        {
            "runs": [
                ("Finance  ", 16, True, BLACK),
                ("validates each finding and makes the commercial decision", 16, False, BLACK),
            ]
        },
    ],
    anchor=MSO_ANCHOR.MIDDLE,
)
notes(
    s,
    """
[about 35 s]

AI Revenue Leakage Hunter connects what the contract entitles us to bill with what we actually bill. It works in three steps.

First, AI reads the contract: prices, escalations and amendments, even rates written in words, like "two and one-half percent".

Second, plain, deterministic arithmetic reprices every invoice line against that entitlement.

Third, every finding goes to Finance with its evidence: the clause, the invoice line, and the calculation.

One design rule: the AI reads the language. It never does the money.

Let me show you one example in the prototype.

>> SWITCH TO THE APP (slide 4 is the fallback if the app fails).
""",
)

# ------------------------------------------------------------------ 4. Meridian case
s = prs.slides.add_slide(L[21])
drop(s, 3)
title(s, "One case: Meridian Freightways")
write(ph(s, 2), [[("One contract. One amendment. One measurable discrepancy.", 20, False, MUTED)]])
left = ph(s, 12)
lx, ly, lw = left.left, left.top, left.width
left._element.getparent().remove(left._element)
rows = [
    ("Invoices", "Contract", "Billed", "Gap"),
    ("Sep 2024\nbefore amendment", "$11.25", "$11.25", "Match"),
    ("Oct 2024–May 2025\namendment AM1.1", "$12.00", "$11.25", "$0.75"),
    ("Jun 2025–Dec 2025\n+2.5% escalation", "$12.30", "$11.53", "$0.77"),
]
tbl = s.shapes.add_table(4, 4, lx, Inches(2.2), Inches(5.6), Inches(3.3)).table
widths = [2.4, 1.2, 1.0, 1.0]
for i, w in enumerate(widths):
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
                gap = c == 3 and r > 1
                write(cell, [[(val, 16, gap, BLACK)]])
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
[About 1:45 in the app. This slide is the fallback if the app fails: say the same lines over it.]

APP: Home > Priority case.
Here's one case from our synthetic dataset: Meridian Freightways. The dates you'll see, 2024 and 2025, are a deliberate synthetic history, built to test amendments and escalations.

APP: Open evidence > Contract evidence, C-2003, page 4.
The original unit price was eleven twenty-five. On page four, an amendment raises it to twelve dollars from September 2024. The amendment is in the contract. The invoice records never picked it up.

APP: Prioritised findings > F-003. Price chart, then evidence panel.
Then in June 2025, the two-and-a-half percent escalation was applied, but to the wrong base price: eleven fifty-three instead of twelve thirty.
Across fifteen invoice lines, that's about eighty-two thousand dollars of potential underbilling. [PAUSE]
Every number is traceable to the clause and the invoice line, and Finance gets a recommended action and a draft rebilling note.

APP: Review Queue > Data exceptions (IL-00801).
What the system refuses to do matters just as much. An invoice in euros against a dollar contract, with no approved exchange-rate policy? No number. It goes to a person. Duplicates, invalid dates and ambiguous clauses go to review too. The system never guesses.

APP: Findings to validate > F-003. Point at the decision controls. DO NOT record a decision.
And it doesn't replace Finance judgement. Each finding is presented for human validation, and the decision is captured in an audit trail.

>> SWITCH BACK TO THE DECK, slide 5.
""",
)

# ------------------------------------------------------------------ 5. Detection to cash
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
            {"runs": [(status, 14, True, BLACK if built else MUTED)]},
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
            {"runs": [(case, 14, True, MUTED)]},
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

# ------------------------------------------------------------------ 6. Proof, ask, close (dark)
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
place(proof, y=2.5, h=3.6, w=5.8)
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
    [{"runs": [("WHAT WE'VE SHOWN", 14, True, GRAY)], "space_after": 10}]
    + [
        {"runs": [(h + "  ", 16, True, WHITE), (d, 16, False, GRAY)], "space_after": 8}
        for h, d in items
    ],
)
ask = ph(s, 14)
place(ask, x=7.2, y=2.5, w=5.5, h=3.6)
fill(ask, DARK2)
ask.text_frame.margin_left = ask.text_frame.margin_right = Inches(0.4)
write(
    ask,
    [
        {"runs": [("THE ASK", 14, True, ORANGE)], "space_after": 12},
        {
            "runs": [
                ("A Finance partner", 20, True, WHITE),
                ("\nto validate the rules and the workflow", 16, False, GRAY),
            ],
            "space_after": 18,
        },
        {
            "runs": [
                ("Time with Finance platform owners", 20, True, WHITE),
                ("\nto see where this fits alongside existing tools", 16, False, GRAY),
            ],
            "space_after": 18,
        },
        {
            "runs": [
                ("Sponsorship for a controlled pilot", 20, True, WHITE),
                ("\non authorised data", 16, False, GRAY),
            ]
        },
    ],
    anchor=MSO_ANCHOR.MIDDLE,
)
notes(
    s,
    """
[about 55 s]

What's proven today: every finding comes with clause-level evidence and a deterministic calculation. Anything uncertain goes to review, and every decision is logged. It's a working prototype on synthetic data, with a hundred automated tests.

On our development set, the AI version read every key contract field correctly and found all the seeded leakage, with no false overbilling. To be clear, that's a development set, not a blind test. Our next milestone is a blind test on contracts the system has never seen.

What we need: a Finance partner to validate the rules and the workflow, time with the owners of our existing Finance platforms to see where this fits, and sponsorship for a controlled pilot on authorised data.

[PAUSE. Look at the camera.]

The breakthrough isn't another dashboard that reports what happened. It's connecting what the business was entitled to earn with what it billed, and giving Finance the evidence to act on the difference.

Thank you.
""",
)

prs.save(OUT)
print("saved", OUT)
