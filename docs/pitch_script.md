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
> I'm [name], and this is AI Revenue Leakage Hunter. In order-to-cash, prices live in contracts: base prices, annual increases, and amendments signed months later. Billing runs from a price master, the billing system's stored price list. When the two don't match, the difference can stay hidden, and a customer has little reason to tell you they've been charged less than the contract allows.

## Slide 2 · Opportunity, gap, solution (0:50)
> How much could be hiding here? MGI Research puts revenue leakage at three to five percent, across the whole monetisation process. Our focus is narrower: whether the prices agreed in contracts actually reach the invoices, so we plan on one percent. To illustrate the scale: one percent of one billion dollars of relevant billings is ten million dollars potentially worth investigating. That's an opportunity to validate, not ten million recovered.
>
> AI extracts the terms from the contract and explains each finding. Deterministic rules reprice every invoice line and calculate the money, so every number is traceable and repeatable. Finance validates and decides. The AI never does the money.

*Don't click the Demo button on this slide. Go on to slide 3.*

## Slide 3 · Where Hunter fits (0:40)
> Before the demo, here's where Hunter fits. Enterprises already run order-to-cash on ERP, contract, billing and receivables systems. Hunter replaces none of them. It works alongside them, checking whether the prices charged on invoices match the prices agreed in contracts. It's for companies with negotiated B2B contracts, annual increases and amendments.
>
> The solid lines are what the prototype uses today: contracts and invoices, from files. The dashed lines are the roadmap: surcharges, minimum commitments, rebates and unbilled orders, and later, supplier overbilling in accounts payable.

**Alt+Tab to the demo page** (already open full screen, on screen 1). Each **→** adds the next highlight: one per spoken point, then **→** moves to the next screen. The bar at the top of each screen shows how to reach that page in the live app.

## Demo · Meridian Freightways (2:00)

**Screen 1 · Priority case** (→ ×1, about 10 s)
> One case from our synthetic dataset: Meridian Freightways, contract C-2003, awaiting Finance review.

**→ Screen 2 · Contract evidence** (→ ×2, about 25 s)
> The price was eleven twenty-five. On page four, an amendment raises it to twelve dollars from 29 September 2024. But billing kept using the old price, even after the amendment took effect.

**→ Screen 3 · Price chart** (→ ×2, about 25 s)
> In June 2025, the two-and-a-half percent annual increase was applied to the wrong starting price. The invoice showed eleven fifty-three; the contract price was twelve thirty.
>
> Across fifteen invoice lines, that's about eighty-two thousand dollars of potential underbilling.

*Pause.*

**→ Screen 4 · Evidence and action** (→ ×2, about 20 s)
> Every number traces to a clause and an invoice line. Finance gets a recommended action and a draft rebilling note.

**→ Screen 5 · Data exceptions** (→ ×1, about 20 s)
> Just as important is what it refuses to do. A euro invoice against a dollar contract, with no approved FX policy: no number. It goes to a person.

**→ Screen 6 · Finance review** (→ ×2, about 20 s)
> And it never decides. Finance validates, investigates or closes, and every decision goes into the audit trail. The system recommends; Finance decides.

**Alt+Tab back to the deck, slide 5.**

## Slide 5 · Detection is not recovery (0:25)
> Finding a discrepancy is only the first step. Finance has to validate it, billing has to be corrected, and the customer has to pay before it's a recovery. Today the prototype covers detection and the Finance review, with an audit trail. The pilot tests the next steps: billing correction and cash tracking.

## Slide 6 · Two advantages (0:45)
> There are two advantages here, and they're different. The first is the approach: AI interprets, rules calculate, Finance decides, and every number carries its evidence.
>
> The second is Genpact. Genpact already works inside Finance and order-to-cash operations, so we have a practical route to add Hunter alongside existing processes, without asking clients to replace their systems. Each pilot refines reusable rules and clause patterns, within client permissions and governance. And we measure the result, from potential, to validated, to collected.
>
> Commercially, it starts as a fixed-scope diagnostic, becomes a managed service, and grows into an accelerator in Finance and O2C programmes.

## Slide 7 · 90-day pilot (0:35)
> In the first thirty days, we secure authorised data, agree success thresholds with Finance, record today's review effort as a baseline, and run a blind test on contracts the system hasn't seen. Days thirty to sixty, we run Hunter and Finance reviews every finding. Days sixty to ninety, we measure validated value, precision and review effort against the agreed thresholds, then decide go or no-go.
>
> On our development set, rules alone found 222 of 311 leakage lines; with AI extraction, the prototype found all 311. That's encouraging, not independent validation, which is why the blind test comes first.

## Slide 8 · Risks, ask, close (0:45)
> The risks are controlled by design. Every extracted contract term is checked against its source text, uncertain cases go to human review, calculations use fixed rules, and Finance makes the final decision.
>
> What we need: a Finance partner, time with the platform owners, and sponsorship for a controlled pilot on authorised data.
>
> *[Pause. Look at the jury.]*
>
> The breakthrough isn't another dashboard that reports what happened. It's connecting what the business was entitled to earn with what it actually billed, and giving Finance the evidence to act on the difference.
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
