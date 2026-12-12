# Recorded Pitch Script: AI Revenue Leakage Hunter

The script for the recorded pitch (plan v13, mentor-approved). Five slides, with the click-through demo page as the proof of one case. Files:
- **Deck:** `outputs/deck/AI_Revenue_Leakage_Hunter_pitch.pptx`. Its speaker notes carry the same text. Slide 3 is hidden: it's the fallback for the demo page. An appendix (A1–A4) follows slide 5, for questions only.
- **Demo page:** `outputs/HTML/demo_walkthrough.html`.

All figures come from the synthetic run (dataset fingerprint `cca8a43cec67`, Claude extraction).

**Length:** about 660 spoken words, about 4:40 at 140 words a minute. With the switches and pauses, target **5:10–5:20**. Cut options are at the end.

**Core message:** AI extracts and explains. Deterministic rules reconcile and quantify. Finance validates and decides.

---

## 1. Hook and problem — Slide 1 (about 50 s)
> The contract says one thing. The invoice says another. The cash never tells you why.
>
> The question isn't just *what did we invoice?* It's *what should we have invoiced, and what happened to the difference?*
>
> I'm [name], and this is AI Revenue Leakage Hunter.
>
> In order-to-cash, pricing lives in contracts: base prices, annual escalations, and amendments signed months later, sometimes on page four of a PDF. Billing runs from a price master. When the two drift apart, nothing necessarily raises an alert.
>
> A customer is unlikely to tell you they've been underbilled. So the gap repeats on every invoice, and compounds with every escalation. Today, finding it means someone reading contracts line by line against invoices. That doesn't scale.

*Pause after the opening three lines.*

## 2. The opportunity, the gap and the solution — Slide 2 (about 50 s)
> How much value could be hiding here? MGI Research puts revenue leakage at three to five percent, but across the whole monetisation process. We address a narrower problem: the gap between contractual entitlement and invoiced price. So we deliberately plan on one percent.
>
> For an illustrative business with one billion dollars of billings in scope, that's ten million dollars of potential leakage to investigate. Not ten million recovered: ten million to investigate, validate and quantify.
>
> The value is lost between the entitlement and the cash.
>
> AI reads the contract: prices, escalations and amendments, even rates written in words, like "two and one-half percent". Deterministic rules reprice every invoice line against that entitlement. Every finding carries its evidence.
>
> AI extracts and explains. Deterministic rules reconcile and quantify. Finance validates and decides. The AI never does the money.
>
> Let me show you one example.

**Switch to the demo page** (already open full screen in the browser; or click *Demo* on the slide). Each **→** adds the next highlight.

## 3. The Meridian case — Demo page (about 1:45)

**Screen 1 · Priority case.** Press → four times as you speak.
> Here's one case from our synthetic dataset: Meridian Freightways. The dates you'll see, 2024 and 2025, are a deliberate synthetic history, built to test amendments and escalations.

**→ Screen 2 · Contract evidence, page 4.** Press → four times.
> The original unit price was eleven twenty-five. On page four, an amendment raises it to twelve dollars from September 2024. The amendment is in the contract. The invoice records never picked it up.

**→ Screen 3 · F-003.** Press → twice.
> Then in June 2025, the two-and-a-half percent escalation was applied, but to the wrong base price: eleven fifty-three instead of twelve thirty.
>
> Across fifteen invoice lines, that's about eighty-two thousand dollars of potential underbilling.

*Pause.*

**→ Screen 4 · Evidence.** Press → four times.
> Every number is traceable to the clause and the invoice line, and Finance gets a recommended action and a draft rebilling note.

**→ Screen 5 · Data exceptions.** Press → twice.
> What the system refuses to do matters just as much. An invoice in euros against a dollar contract, with no approved exchange-rate policy? No number. It goes to a person. Duplicates, invalid dates and ambiguous clauses go to review too. The system never guesses.

**→ Screen 6 · Finance review.** Press → twice.
> And it doesn't replace Finance judgement. Each finding is presented for human validation, and the decision is captured in an audit trail.

**Switch back to the deck, slide 4.**

## 4. From detection to cash — Slide 4 (about 25 s)
> Detected is not validated, validated is not billed, and billed is not collected.
>
> Today the prototype covers detection and the Finance review workflow, with an audit trail. Billing correction, receivables and cash receipt are the target operating model we'd take into a pilot.

## 5. Proof, ask and close — Slide 5 (about 1:00)
> What's proven today: every finding comes with clause-level evidence and a deterministic calculation. Anything uncertain goes to review, and every decision is logged. It's a working prototype on synthetic data, with a hundred automated tests.
>
> On our development set, the AI version read every key contract field correctly and found all the seeded leakage, with no false overbilling. To be clear, that's a development set, not a blind test. Our next milestone is a blind test on contracts the system has never seen.
>
> It's designed to complement existing Finance platforms, not replace them. The precise integration points would be validated with platform owners.
>
> What we need: a Finance partner to validate the rules and the workflow, time with the owners of our existing Finance platforms to see where this fits, and sponsorship for a controlled pilot on authorised data.

*Pause. Look at the camera.*

> The breakthrough isn't another dashboard that reports what happened. It's connecting what the business was entitled to earn with what it billed, and giving Finance the evidence to act on the difference.
>
> Thank you.

---

## Before you record
1. Confirm the branch and commit you are recording from.
2. **Demo page:** open `outputs/HTML/demo_walkthrough.html` in Edge and press **F** for full screen. Press → through all six screens once, then **Home** to reset. Keep the script hidden: don't press **N** while recording.
3. **Deck:** presentation mode from slide 1, with speaker notes on your screen only, not in the recorded window. Slide 3 is hidden and skipped; the show goes 1 → 2 → 4 → 5.
4. **Fallback:** if the demo page fails, in the slide show type **3** and press Enter for the hidden Meridian slide, and say the section 3 lines over it. Rehearse this once.
5. Rehearse the switches: deck (slide 2) → browser (Alt+Tab) → deck (slide 4).
6. Screen resolution, zoom and cursor visibility set. Close or hide anything else on the desktop.
7. Mic check. One uninterrupted timed rehearsal; write down the time per section.

The live app is not needed for the recording. If you show it anyway: `.\scripts\tasks.ps1 offline`, *Contract terms from* = Claude extraction (AI), Offline demo mode on, and no `data/output/review_decisions.csv`.

## Delivery
- Don't read the slides. Slow down on the Meridian case; pause after "eighty-two thousand dollars".
- Say figures conversationally ("about eighty-two thousand"), not to the cent.
- Keep architecture to one line: AI extracts and explains, rules quantify, Finance decides.
- End on the deck, not on the demo page.

## If it must be shorter
- **About 4:30:** on the demo page, skip screen 5 (say its lines over screen 4) and screen 6 (keep the sentence).
- **About 3:45:** also cut the MGI sentence and the gap sentence in section 2.

## If asked
Answers to likely questions are in appendix A1–A4 of the deck:
- **How does it work end to end?** A1, end-to-end flow; A2, where each step lives.
- **Prove the number.** A3, the $82,107.94 line by line.
- **What would a pilot measure?** A4.

Answers that need no slide:
- **How did AI compare with rules?** On the development set, a rules-only baseline missed almost 30% of the affected lines; the AI version found all of them, with no false overbilling. Development set, not blind; the blind test is next.
- **Why 1% and not 3–5%?** MGI's range covers the whole monetisation process. We address only contract-price leakage, so 1% is a deliberately narrower planning assumption.
- **How does it fit with Finance One or AP Suite?** It's designed to complement them, not replace them. The precise integration points would be validated with their owners.
- **What is the "estimated recoverable USD 77,674.11" on the demo screens?** An illustrative estimate weighted by invoice age, not validated by Finance or Legal.
- **Was that a live demo?** The screens were captured from the running prototype, offline, on synthetic data. A click-through keeps the demo repeatable.

## Do not say
- "Recovered" or "we found $X of revenue" as fact. Everything shown is synthetic, potential and unvalidated.
- That Finance has validated the demonstration amount.
- That Finance One, AP Suite or other existing platforms can't do this. Their owners haven't confirmed it yet (plan v10, D1–D5).
- That pilot capabilities (billing correction, receivables, cash tracking) are built or production-ready.
- "100% accurate". The AI result is from the development set only, not a blind test.
- A partner's or mentor's endorsement, unless that person has agreed to it.
