# Live Pitch Script: AI Revenue Leakage Hunter (plan v17)

Word-for-word script for the **live 7-minute pitch** (deck + quick demo). It replaces the v13 recorded-pitch script; that version is in git history. The deck's speaker notes carry the same text.

- **Deck:** `outputs/deck/AI_Revenue_Leakage_Hunter_pitch.pptx` (PDF backup next to it). Slide 4 (Meridian) is hidden: it's the fallback for the demo page. Appendix A1–A5 follows slide 8, for questions only.
- **Demo page:** `outputs/HTML/demo_walkthrough.html` (6 screens, works offline).
- **Figures:** synthetic run, Claude extraction (fingerprint `cca8a43cec67`). Everything shown is synthetic, potential and unvalidated.

**Target:** 6:35 spoken, rehearse to 6:35–6:45. **Core line:** AI interprets. Rules calculate. Finance decides.

## Run of show

| Time | What | Duration |
|---|---|---|
| 0:00–0:30 | Slide 1 · Hook and problem | 30 s |
| 0:30–1:20 | Slide 2 · Opportunity, gap, solution | 50 s |
| 1:20–2:00 | Slide 3 · Where Hunter fits | 40 s |
| 2:00–2:05 | Alt+Tab to the demo page | 5 s |
| 2:05–4:05 | Demo, 6 screens | 120 s |
| 4:05–4:30 | Slide 5 · Detection is not recovery | 25 s |
| 4:30–5:15 | Slide 6 · Two advantages | 45 s |
| 5:15–5:50 | Slide 7 · 90-day pilot | 35 s |
| 5:50–6:35 | Slide 8 · Risks, ask, close | 45 s |

---

## Slide 1 · Hook and problem (0:30)
> The contract says one thing. The invoice says another. The cash never tells you why.
>
> *[Pause]*
>
> I'm [name], and this is AI Revenue Leakage Hunter. In order-to-cash, pricing lives in contracts: base prices, escalations, and amendments signed months later. Billing runs from a price master. When the two drift apart, nothing raises an alert, and no customer tells you they've been underbilled.

## Slide 2 · Opportunity, gap, solution (0:50)
> How much could be hiding here? MGI Research puts revenue leakage at three to five percent, across the whole monetisation process. We address a narrower problem, contract price against invoice, so we plan on one percent. For one billion dollars of billings in scope, that's ten million dollars of potential leakage to investigate and validate. Not ten million recovered.
>
> The solution has three parts, and the order matters. AI extracts the terms from the contract and explains each finding. Deterministic rules reprice every invoice line and calculate the money. Finance validates and decides. The AI never does the money.

*Don't click the Demo button on this slide. Go on to slide 3.*

## Slide 3 · Where Hunter fits (0:40)
> Before the demo, here's where Hunter fits. Enterprises already run order-to-cash on ERP, contract, billing and receivables platforms. Hunter replaces none of them. It's a control layer across them, checking that what was billed matches what the contract allows. It's for companies with negotiated B2B contracts, escalations and amendments.
>
> The solid lines are what the prototype uses today: contracts and invoices, from files. The dashed lines are the roadmap: surcharges, minimum commitments, rebates and unbilled orders, and later, supplier overbilling in accounts payable. Start with one control, then grow the layer.

**Alt+Tab to the demo page** (already open full screen, on screen 1). Each **→** adds the next highlight.

## Demo · Meridian Freightways (2:00)

**Screen 1 · Priority case** (→ ×4, about 10 s)
> One case from our synthetic dataset: Meridian Freightways, contract C-2003, awaiting Finance review.

**→ Screen 2 · Contract evidence** (→ ×4, about 25 s)
> The price was eleven twenty-five. On page four, an amendment raises it to twelve dollars from 29 September 2024. Billing never picked it up.

**→ Screen 3 · Price chart** (→ ×2, about 25 s)
> In June 2025 the two-and-a-half percent escalation was applied to the wrong base: eleven fifty-three billed instead of twelve thirty.
>
> Across fifteen invoice lines, that's about eighty-two thousand dollars of potential underbilling.

*Pause.*

**→ Screen 4 · Evidence and action** (→ ×4, about 20 s)
> Every number traces to a clause and an invoice line. Finance gets a recommended action and a draft rebilling note.

**→ Screen 5 · Data exceptions** (→ ×2, about 20 s)
> Just as important is what it refuses to do. A euro invoice against a dollar contract, with no approved FX policy: no number. It goes to a person.

**→ Screen 6 · Finance review** (→ ×2, about 20 s)
> And it never decides. Finance validates, investigates or closes, and every decision goes into the audit trail. The system recommends; Finance decides.

**Alt+Tab back to the deck, slide 5.**

## Slide 5 · Detection is not recovery (0:25)
> Detected is not validated, validated is not billed, and billed is not collected. Today the prototype covers detection and the Finance review, with an audit trail. Billing correction and cash tracking are what the pilot adds.

## Slide 6 · Two advantages (0:45)
> There are two advantages here, and they're different. The first is the approach: AI interprets, rules calculate, Finance decides, and every number carries its evidence. That's what makes the findings trustworthy.
>
> The second is Genpact. We're in the operation: Genpact runs Finance and O2C operations, so Hunter goes where the contracts and billing already are. Every pilot on real, authorised data improves the rules for the next client. And we measure it, from potential, to validated, to collected.
>
> Commercially, it starts as a fixed-scope diagnostic, becomes a managed service, and grows into an accelerator in Finance and O2C programmes.

## Slide 7 · 90-day pilot (0:35)
> Here's how we'd prove it in ninety days. First thirty days: authorised data, a Finance partner, and a blind test against thresholds agreed in advance, plus a baseline of today's review effort. Days thirty to sixty: run it, and Finance decides every finding. Days sixty to ninety: measure validated value, precision and review effort against the baseline, then go or no-go.
>
> On our development set, rules alone missed almost thirty percent of the leakage lines; the AI found them all. That's not a blind test, which is why the blind test comes first.

## Slide 8 · Risks, ask, close (0:45)
> The risks are controlled by design: quotes are checked, uncertain cases go to a person, the money is deterministic, and Finance decides.
>
> What we need: a Finance partner, time with the platform owners, and sponsorship for a controlled pilot on authorised data.
>
> *[Pause. Look at the jury.]*
>
> The breakthrough isn't another dashboard that reports what happened. It's connecting what the business was entitled to earn with what it billed, and giving Finance the evidence to act on the difference.
>
> Thank you.

**Stop.** No appendix narration. Appendix A1–A5 is for questions.

---

## Before you present
1. **Deck:** slide show from slide 1, speaker notes on your screen only. Slide 4 is hidden and skipped: the show runs 1 → 2 → 3 → 5 → 6 → 7 → 8.
2. **Demo page:** open `outputs/HTML/demo_walkthrough.html` in Edge, press **F** for full screen, step through all six screens once, then press **Home** to reset. Don't press **N** (the script) on the shared screen.
3. **Fallback:** if the demo page fails, in the slide show type **4** and press Enter for the hidden Meridian slide, and say the demo lines over it.
4. **Switches:** rehearse slide 3 → Alt+Tab → demo → Alt+Tab → slide 5.
5. Screen resolution and zoom set; notifications off; PDF backup ready.
6. One timed run (target 6:35–6:45), then one Q&A run with `docs/qa_prep.md`.

## Delivery
- Narrate what the evidence **means**, not where you're clicking. Banned: "as you can see", "right", "correct?", "now I'm navigating to".
- Figures conversationally ("about eighty-two thousand"), never to the cent in speech.
- Slow down on the Meridian case; pause after "eighty-two thousand dollars".
- End on slide 8. Stop after "Thank you".

## If you're running long
- **−20 s:** on slide 2, cut the MGI sentence.
- **−20 s:** merge demo screens 5 and 6: say the screen 6 line over screen 5 and skip 6.
- **−15 s:** on slide 7, cut the development-set sentence (it's on the slide).

## Do not say
- "Recovered" or "we found $X of revenue" as fact. Everything shown is synthetic, potential and unvalidated.
- That Finance has validated anything.
- That Hunter **integrates** with ERP, CLM or billing today. The prototype reads files.
- That surcharges, minimum commitments, rebates or unbilled orders are built. They're roadmap.
- That Finance One, AP Suite, Contract Co-Pilot or any other platform can't do this.
- "100% accurate". The AI result is from the development set only, not a blind test.
- A market size. Say who it's for; sizing is part of the pilot.
