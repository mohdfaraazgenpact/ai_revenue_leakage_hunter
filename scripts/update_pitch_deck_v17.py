"""Apply plan v17 to the existing pitch deck, in place (keeps the builder's manual edits of 17 Dec).

Adds: S3 "Where Hunter fits" (order-to-cash control layer, built / next / later), S5 two advantages,
S6 90-day pilot with exit criteria, S7 risks, ask and close (replaces the v13 slide 5), A5 risks and
controls. Updates the appendix list and the speaker notes of the main slides. Slide 2 is unchanged:
it already carries the three-part line.

Usage: python scripts/update_pitch_deck_v17.py <in.pptx> <out.pptx>
Needs python-pptx (not in the project venv). Figures are from the synthetic run (fingerprint cca8a43cec67).
"""

import copy
import sys

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.dml import MSO_LINE
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, MSO_AUTO_SIZE, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt

SRC, OUT = sys.argv[1], sys.argv[2]
FONT = "Funnel Sans"
BLACK = RGBColor(0x18, 0x1C, 0x23)
DARK2 = RGBColor(0x28, 0x2A, 0x27)
ORANGE = RGBColor(0xFF, 0xAD, 0x28)
CREAM = RGBColor(0xFF, 0xF2, 0xDF)
MUTED = RGBColor(0x6D, 0x70, 0x6B)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
GRAY = RGBColor(0xD0, 0xCF, 0xC8)
X0, W = 1.09, 11.64  # content left edge and width, as in build_pitch_deck.py

prs = Presentation(SRC)
L = prs.slide_masters[0].slide_layouts
slides = list(prs.slides)
if any(
    "Where Hunter fits" in sh.text_frame.text
    for s in slides
    for sh in s.shapes
    if sh.has_text_frame
):
    sys.exit("Deck already has the v17 slides; refusing to apply twice.")


# ------------------------------------------------------------------ helpers (as build_pitch_deck.py)
def ph(slide, idx):
    for p in slide.placeholders:
        if p.placeholder_format.idx == idx:
            return p
    raise KeyError(idx)


def keep_only(slide, *idxs):
    for p in list(slide.placeholders):
        if p.placeholder_format.idx not in idxs:
            p._element.getparent().remove(p._element)


def write(shape, paras, anchor=None, align=None):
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


def fill(shape, color, line=None, width=0.75, dash=False):
    if color is None:
        shape.fill.background()
    else:
        shape.fill.solid()
        shape.fill.fore_color.rgb = color
    if line is None:
        shape.line.fill.background()
    else:
        shape.line.color.rgb = line
        shape.line.width = Pt(width)
        if dash:
            shape.line.dash_style = MSO_LINE.DASH


def textbox(slide, x, y, w, h, paras, anchor=MSO_ANCHOR.TOP, align=None):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tb.text_frame.margin_left = tb.text_frame.margin_right = Inches(0)
    write(tb, paras, anchor=anchor, align=align)
    return tb


def box(
    slide,
    x,
    y,
    w,
    h,
    color,
    line=None,
    width=0.75,
    dash=False,
    shape=MSO_SHAPE.RECTANGLE,
    margin=0.15,
):
    b = slide.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    fill(b, color, line, width, dash)
    tf = b.text_frame
    tf.margin_left = tf.margin_right = Inches(margin)
    tf.margin_top = tf.margin_bottom = Inches(0.08)
    return b


def line(slide, x1, y1, x2, y2, color, width, dash=False):
    c = slide.shapes.add_connector(
        MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2)
    )
    c.line.color.rgb = color
    c.line.width = Pt(width)
    if dash:
        c.line.dash_style = MSO_LINE.DASH
    return c


def title(slide, text, color=BLACK, size=36):
    write(ph(slide, 0), [[(text, size, True, color)]])


def notes(slide, text):
    slide.notes_slide.notes_text_frame.text = text.strip()


def light_slide(text, size=36):
    s = prs.slides.add_slide(L[9])
    keep_only(s, 0)
    title(s, text, size=size)
    return s


def items(lines, size=16, color=BLACK, gap=4):
    return [
        {"runs": [("– ", size, False, MUTED), (t, size, False, color)], "space_after": gap}
        for t in lines
    ]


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


TL = {"anchor": MSO_ANCHOR.TOP, "align": PP_ALIGN.LEFT}


# ------------------------------------------------------------------ shared motifs from slide 2 (build_pitch_deck.py)
def dot_head(slide, x, y, n, text, w):
    """Orange numbered dot + muted caps header, as on slide 2."""
    dot = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x), Inches(y), Inches(0.4), Inches(0.4))
    fill(dot, ORANGE)
    dot.text_frame.margin_left = dot.text_frame.margin_right = Inches(0)
    write(dot, [[(str(n), 16, True, BLACK)]], anchor=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.CENTER)
    textbox(
        slide, x + 0.55, y, w - 0.55, 0.4, [[(text, 16, True, MUTED)]], anchor=MSO_ANCHOR.MIDDLE
    )


def rounded(slide, x, y, w, h, color, line=None, width=0.75, dash=False):
    r = box(slide, x, y, w, h, color, line, width, dash, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    r.adjustments[0] = 0.08
    return r


def rule(slide, x1, y, x2, color=BLACK, width=1.5):
    return line(slide, x1, y, x2, y, color, width)


def plain(lines, size=16, gap=6):
    return [{"runs": [(t, size, False, BLACK)], "space_after": gap} for t in lines]


# ------------------------------------------------------------------ S3 Where Hunter fits
s3 = light_slide("Where Hunter fits in order-to-cash")
textbox(
    s3,
    X0,
    1.38,
    W,
    0.4,
    [
        [
            (
                "Built for enterprises with negotiated B2B contracts, annual increases and amendments, "
                "billed from a price master.",
                16,
                False,
                MUTED,
            )
        ]
    ],
)
stages = [
    ("Contract", "CLM / CPQ", True),
    ("Order", "ERP / OMS", False),
    ("Fulfilment", "ERP / logistics", False),
    ("Billing", "ERP / billing", True),
    ("Receivables", "AR", False),
    ("Cash", "Collections", False),
]
pw, pg = 1.62, 0.384  # pill width, gap (arrow between pills)
for i, (name, system, used) in enumerate(stages):
    x = X0 + i * (pw + pg)
    pill = rounded(s3, x, 2.0, pw, 0.62, ORANGE if used else CREAM)
    pill.adjustments[0] = 0.5
    pill.text_frame.margin_left = pill.text_frame.margin_right = Inches(0.04)
    write(pill, [[(name, 16, True, BLACK)]], anchor=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.CENTER)
    textbox(s3, x, 2.66, pw, 0.3, [[(system, 12, False, MUTED)]], align=PP_ALIGN.CENTER)
    if i < len(stages) - 1:
        arrow = line(s3, x + pw + 0.06, 2.31, x + pw + pg - 0.06, 2.31, MUTED, 1.25)
        arrow.line._get_or_add_ln().append(
            arrow.line._get_or_add_ln().makeelement(
                qn("a:tailEnd"), {"type": "triangle", "w": "sm", "len": "sm"}
            )
        )
    cx = x + pw / 2
    line(s3, cx, 2.98, cx, 3.42, ORANGE if used else GRAY, 3 if used else 1.25, dash=not used)
bar = rounded(s3, X0, 3.42, W, 0.78, BLACK)
bar.text_frame.margin_left = Inches(0.3)
write(
    bar,
    [
        [
            ("AI Revenue Leakage Hunter   ", 20, True, ORANGE),
            (
                "checks every invoice price against the contract",
                16,
                False,
                WHITE,
            ),
        ]
    ],
    anchor=MSO_ANCHOR.MIDDLE,
    align=PP_ALIGN.LEFT,
)
line(s3, X0, 4.47, X0 + 0.4, 4.47, ORANGE, 3)
textbox(s3, X0 + 0.5, 4.33, 3.2, 0.3, [[("used by the prototype today", 12, False, BLACK)]])
line(s3, X0 + 3.4, 4.47, X0 + 3.8, 4.47, GRAY, 1.25, dash=True)
textbox(s3, X0 + 3.9, 4.33, 2.0, 0.3, [[("roadmap", 12, False, MUTED)]])
textbox(
    s3,
    X0 + 6.0,
    4.33,
    W - 6.0,
    0.3,
    [[("No live integrations yet: the prototype reads files.", 12, False, MUTED)]],
    align=PP_ALIGN.RIGHT,
)
cols = [
    (
        "TODAY · BUILT",
        [
            "Price vs contract",
            "Escalations, full and partial",
            "Amendments not applied",
            "Credit notes without approval",
            "Uncertain cases held for review",
        ],
    ),
    (
        "NEXT · PILOT",
        [
            "Surcharges and fees",
            "Minimum commitments",
            "Rebates and volume tiers",
            "Unbilled orders and usage",
            "ERP and CLM connectors",
        ],
    ),
    (
        "LATER · VISION",
        [
            "Supplier overbilling in AP",
            "Monitoring across entities",
            "Prioritising across customers",
        ],
    ),
]
for i, (head, items_) in enumerate(cols):
    x = X0 + i * 3.96
    dot_head(s3, x, 4.85, i + 1, head, 3.7)
    textbox(s3, x + 0.55, 5.33, 3.3, 1.7, plain(items_, gap=3))

# ------------------------------------------------------------------ S5 Two advantages
s5 = light_slide("Two advantages: the approach, and the route to clients", size=32)
dot_head(s5, X0, 1.45, 1, "THE APPROACH · BUILT", 5.4)
callout = box(s5, X0, 2.05, 0.08, 1.75, ORANGE)
textbox(
    s5,
    X0 + 0.3,
    2.05,
    5.1,
    1.75,
    [
        {"runs": [("AI interprets.", 28, True, BLACK)], "space_after": 0},
        {"runs": [("Rules calculate.", 28, True, BLACK)], "space_after": 0},
        {"runs": [("Finance decides.", 28, True, BLACK)], "space_after": 0},
    ],
    anchor=MSO_ANCHOR.MIDDLE,
)
textbox(
    s5,
    X0,
    4.0,
    5.4,
    1.0,
    plain(
        [
            "Every number carries its clause and invoice lines.",
            "Uncertain cases go to a person, never to a number.",
        ]
    ),
)
dot_head(s5, X0 + 5.94, 1.45, 2, "THE ROUTE TO CLIENTS · PROPOSED", 5.7)
pillars = [
    (
        "In the operation",
        "Already inside Finance and O2C operations: a practical route to add Hunter alongside them.",
    ),
    (
        "In the context",
        "Each pilot refines reusable rules and clause patterns, within client permissions and governance.",
    ),
    ("In the outcomes", "Measured from potential, to Finance-validated, to collected."),
]
for i, (head, text) in enumerate(pillars):
    y = 2.0 + i * 1.08
    if i:
        rule(s5, X0 + 5.94, y - 0.1, X0 + W, GRAY, 1)
    textbox(
        s5,
        X0 + 5.94,
        y,
        5.7,
        0.95,
        [{"runs": [(head, 16, True, BLACK), ("\n" + text, 16, False, BLACK)]}],
    )
# delivery model as a simple stepped line, not chevrons
textbox(s5, X0, 5.2, 5.0, 0.3, [[("HOW IT BECOMES A BUSINESS · PROPOSED", 12, True, MUTED)]])
rule(s5, X0 + 0.2, 5.82, X0 + W - 0.2)
steps = [
    ("Diagnostic", "fixed fee"),
    ("Managed service", "recurring fee"),
    ("Accelerator", "in O2C programmes"),
]
for i, (head, sub) in enumerate(steps):
    cx = X0 + 0.2 + i * (W - 0.4) / 2
    d = s5.shapes.add_shape(
        MSO_SHAPE.OVAL, Inches(cx - 0.13), Inches(5.69), Inches(0.26), Inches(0.26)
    )
    fill(d, ORANGE)
    al = PP_ALIGN.LEFT if i == 0 else (PP_ALIGN.RIGHT if i == 2 else PP_ALIGN.CENTER)
    lx = cx - 0.2 if i == 0 else (cx - 3.4 if i == 2 else cx - 1.7)
    textbox(
        s5, lx, 6.0, 3.6, 0.6, [[(head, 16, True, BLACK), ("  " + sub, 16, False, MUTED)]], align=al
    )
textbox(
    s5,
    X0,
    6.5,
    W,
    0.3,
    [
        [
            (
                "Optional outcome-linked fee only on Finance-validated, collected recovery, subject to commercial "
                "and legal approval.",
                12,
                False,
                MUTED,
            )
        ]
    ],
)

# ------------------------------------------------------------------ S6 90-day pilot as a timeline
s6 = light_slide("90 days to a go/no-go: a controlled pilot", size=36)
TL_X0, TL_W = X0, 8.1
rule(s6, TL_X0 + 0.2, 1.95, TL_X0 + TL_W)
stagesp = [
    (
        "Day 30 · Validate",
        [
            "Authorised data in",
            "Thresholds agreed with Finance",
            "Blind test run",
            "Baseline recorded",
        ],
    ),
    (
        "Day 60 · Pilot",
        [
            "Finance decides every finding",
            "Contracts without findings sampled",
            "Precision measured",
        ],
    ),
    (
        "Day 90 · Evaluate",
        ["Validated value", "Precision and effort against the baseline", "Go / no-go"],
    ),
]
colw = TL_W / 3
for i, (head, crit) in enumerate(stagesp):
    x = TL_X0 + i * colw
    d = s6.shapes.add_shape(
        MSO_SHAPE.OVAL, Inches(x + 0.02), Inches(1.75), Inches(0.4), Inches(0.4)
    )
    fill(d, BLACK if i == 2 else ORANGE)
    d.text_frame.margin_left = d.text_frame.margin_right = Inches(0)
    write(
        d,
        [[(str(i + 1), 16, True, WHITE if i == 2 else BLACK)]],
        anchor=MSO_ANCHOR.MIDDLE,
        align=PP_ALIGN.CENTER,
    )
    textbox(s6, x, 2.35, colw - 0.25, 0.4, [[(head, 18, True, BLACK)]])
    paras = plain(crit, gap=8)
    if i == 2:
        paras[-1] = {"runs": [("Go / no-go", 16, True, BLACK)], "space_after": 8}
    textbox(
        s6,
        x,
        2.85,
        colw - 0.3,
        2.6,
        [{"runs": [("Exit criteria", 12, True, MUTED)], "space_after": 6}] + paras,
    )
# development-set stat callout, slide 2 style
sx = TL_X0 + TL_W + 0.45
sw = X0 + W - sx
card = rounded(s6, sx, 1.6, sw, 3.85, CREAM)
textbox(s6, sx + 0.3, 1.8, sw - 0.6, 0.35, [[("Development set", 16, True, MUTED)]])
for y, big, lab in (
    (2.25, "311", "of 311 leakage lines found with AI extraction"),
    (3.45, "222", "found by rules alone"),
):
    textbox(s6, sx + 0.3, y, sw - 0.6, 0.65, [[(big, 44, True, BLACK)]])
    textbox(s6, sx + 0.3, y + 0.68, sw - 0.6, 0.5, [[(lab, 16, False, BLACK)]])
textbox(
    s6, sx + 0.3, 4.85, sw - 0.6, 0.5, [[("Not a blind test: that comes first.", 12, False, MUTED)]]
)
textbox(
    s6,
    X0,
    5.85,
    W,
    0.35,
    [
        [
            (
                "Thresholds are agreed with Finance before results exist; no targets are set before a baseline. "
                "Pilot capabilities are proposed, not production-ready.",
                12,
                False,
                MUTED,
            )
        ]
    ],
)

# ------------------------------------------------------------------ S7 Risks, ask, close (dark; replaces v13 slide 5)
s7 = prs.slides.add_slide(L[7])
keep_only(s7, 0, 2, 12, 14)
title(s7, "Controlled risks, and what we need", color=WHITE)
sub = ph(s7, 2)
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
risks = ph(s7, 12)
place(risks, x=X0, y=2.15, w=5.8, h=3.2)
write(
    risks,
    [{"runs": [("RISKS AND CONTROLS", 16, True, GRAY)], "space_after": 8}]
    + [
        {"runs": [(h, 16, True, WHITE), ("\n" + d, 16, False, GRAY)], "space_after": 8}
        for h, d in (
            ("AI misreads a clause", "quote check, held for review, blind test first"),
            ("False finding", "deterministic calculation; Finance decides"),
            ("FX and data quality", "no approved policy, no number (built)"),
            ("Confidential data", "authorised data, approved AI endpoint and tenant (pilot)"),
        )
    ],
)
ask = ph(s7, 14)
place(ask, x=7.2, y=2.15, w=5.53, h=3.2)
fill(ask, DARK2)
ask.text_frame.margin_left = ask.text_frame.margin_right = Inches(0.4)
write(
    ask,
    [
        {"runs": [("THE ASK", 16, True, ORANGE)], "space_after": 10},
        {
            "runs": [
                ("A Finance / O2C partner", 18, True, WHITE),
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
textbox(
    s7,
    X0,
    5.6,
    W,
    0.35,
    [
        [
            (
                "All figures are synthetic, potential and unvalidated. Roadmap and pilot items are proposed, not built. "
                "Full risk table: appendix A5.",
                12,
                False,
                GRAY,
            )
        ]
    ],
)

# ------------------------------------------------------------------ A5 Risks and controls
a5 = light_slide("A5 · Risks and controls")
rows = [
    ("Risk", "Control", "Status"),
    (
        "AI misreads a clause",
        "Verbatim quote check; confidence fields; uncertain terms held for review",
        "Built; blind test in stage 1",
    ),
    (
        "False finding",
        "Deterministic calculation; Finance decides every finding; precision measured",
        "Built; measured in the pilot",
    ),
    (
        "FX and data quality",
        "No approved FX policy, no number; duplicates and invalid lines held",
        "Built",
    ),
    (
        "Data confidentiality",
        "Authorised data only; approved AI endpoint; approved tenant; access controls",
        "Pilot",
    ),
    (
        "Finance adoption",
        "Finance sponsor from day 1; review effort measured against the baseline",
        "Pilot",
    ),
]
tbl = a5.shapes.add_table(len(rows), 3, Inches(X0), Inches(1.6), Inches(W), Inches(4.4)).table
for j, wd in enumerate((2.9, 6.4, 2.34)):
    tbl.columns[j].width = Inches(wd)
for r, row in enumerate(rows):
    for c, val in enumerate(row):
        cell = tbl.cell(r, c)
        cell.fill.solid()
        cell.fill.fore_color.rgb = BLACK if r == 0 else (CREAM if r % 2 else WHITE)
        cell.margin_left = cell.margin_right = Inches(0.12)
        write(
            cell,
            [[(val, 16, r == 0 or c == 0, WHITE if r == 0 else BLACK)]],
            anchor=MSO_ANCHOR.MIDDLE,
        )
textbox(
    a5,
    X0,
    6.2,
    W,
    0.35,
    [
        [
            (
                "Appendix A5, for questions. The prototype uses synthetic data from files; security design not yet reviewed.",
                12,
                False,
                MUTED,
            )
        ]
    ],
)

# ------------------------------------------------------------------ appendix list: add A5, keep the builder's order
divider = next(
    s
    for s in slides
    if any(sh.has_text_frame and "A1  Pilot proposition" in sh.text_frame.text for sh in s.shapes)
)
lst = next(
    sh
    for sh in divider.shapes
    if sh.has_text_frame and "A1  Pilot proposition" in sh.text_frame.text
)
last_p = lst.text_frame.paragraphs[-1]._p
new_p = copy.deepcopy(last_p)
last_p.addnext(new_p)
runs = new_p.findall(qn("a:r"))
runs[0].find(qn("a:t")).text = "A5  Risks and controls"
for extra in runs[1:]:
    new_p.remove(extra)

# ------------------------------------------------------------------ speaker notes (plan v17 script)
NOTES = {
    0: """[about 0:30]
The contract says one thing. The invoice says another. The cash never tells you why.
[PAUSE]
I'm [name], and this is AI Revenue Leakage Hunter. In order-to-cash, prices live in contracts: base prices, annual increases, and amendments signed months later. Billing runs from a price master, the billing system's stored price list. When the two don't match, the difference can stay hidden, and a customer has little reason to tell you they've been charged less than the contract allows.""",
    1: """[about 0:50]
How much could be hiding here? MGI Research puts revenue leakage at three to five percent, across the whole monetisation process. Our focus is narrower: whether the prices agreed in contracts actually reach the invoices, so we plan on one percent. To illustrate the scale: one percent of one billion dollars of relevant billings is ten million dollars potentially worth investigating. That's an opportunity to validate, not ten million recovered.
AI extracts the terms from the contract and explains each finding. Deterministic rules reprice every invoice line and calculate the money, so every number is traceable and repeatable. Finance validates and decides. The AI never does the money.""",
    "s3": """[about 0:40]
Before the demo, here's where Hunter fits. Enterprises already run order-to-cash on ERP, contract, billing and receivables systems. Hunter replaces none of them. It works alongside them, checking whether the prices charged on invoices match the prices agreed in contracts. It's for companies with negotiated B2B contracts, annual increases and amendments.
The solid lines are what the prototype uses today: contracts and invoices, from files. The dashed lines are the roadmap: surcharges, minimum commitments, rebates and unbilled orders, and later, supplier overbilling in accounts payable.
[ALT+TAB to the demo page, screen 1]""",
    3: """[about 0:25, after ALT+TAB back from the demo]
Finding a discrepancy is only the first step. Finance has to validate it, billing has to be corrected, and the customer has to pay before it's a recovery. Today the prototype covers detection and the Finance review, with an audit trail. The pilot tests the next steps: billing correction and cash tracking.""",
    "s5": """[about 0:45]
There are two advantages here, and they're different. The first is the approach: AI interprets, rules calculate, Finance decides, and every number carries its evidence.
The second is Genpact. Genpact already works inside Finance and order-to-cash operations, so we have a practical route to add Hunter alongside existing processes, without asking clients to replace their systems. Each pilot refines reusable rules and clause patterns, within client permissions and governance. And we measure the result, from potential, to validated, to collected.
Commercially, it starts as a fixed-scope diagnostic, becomes a managed service, and grows into an accelerator in Finance and O2C programmes.""",
    "s6": """[about 0:35]
In the first thirty days, we secure authorised data, agree success thresholds with Finance, record today's review effort as a baseline, and run a blind test on contracts the system hasn't seen. Days thirty to sixty, we run Hunter and Finance reviews every finding. Days sixty to ninety, we measure validated value, precision and review effort against the agreed thresholds, then decide go or no-go.
On our development set, rules alone found 222 of 311 leakage lines; with AI extraction, the prototype found all 311. That's encouraging, not independent validation, which is why the blind test comes first.""",
    "s7": """[about 0:45]
The risks are controlled by design. Every extracted contract term is checked against its source text, uncertain cases go to human review, calculations use fixed rules, and Finance makes the final decision.
What we need: a Finance partner, time with the platform owners, and sponsorship for a controlled pilot on authorised data.
[PAUSE]
The breakthrough isn't another dashboard that reports what happened. It's connecting what the business was entitled to earn with what it actually billed, and giving Finance the evidence to act on the difference.
Thank you.
[STOP. No appendix narration.]""",
    "a5": "Appendix A5, for questions only. Full risk and control table; status says what is built and what the pilot adds.",
}
for key, text in NOTES.items():
    target = {"s3": s3, "s5": s5, "s6": s6, "s7": s7, "a5": a5}.get(key) or slides[key]
    notes(target, text)

# ------------------------------------------------------------------ order: 1, 2, S3, 3(hidden), 4, S5, S6, S7, divider, A1-A4, A5
old5 = slides[4]
lst_ids = prs.slides._sldIdLst
ids = {s.slide_id: e for e in lst_ids for s in prs.slides if int(e.get("id")) == s.slide_id}
order = [slides[0], slides[1], s3, slides[2], slides[3], s5, s6, s7] + slides[5:] + [a5]
for s in order:
    e = ids[s.slide_id]
    lst_ids.remove(e)
    lst_ids.append(e)
# drop the v13 slide 5 (superseded by S5-S7; it stays in git history)
e5 = ids[old5.slide_id]
prs.part.drop_rel(e5.get(qn("r:id")))
lst_ids.remove(e5)

prs.save(OUT)
print(f"wrote {OUT}: {len(prs.slides)} slides")
