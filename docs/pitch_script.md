# Recorded Pitch Script: AI Revenue Leakage Hunter

The script for the recorded pitch (plan v12). Six slides, with the app as the live proof of one case. The deck is `outputs/deck/AI_Revenue_Leakage_Hunter_pitch.pptx`; its speaker notes carry the same text. All figures come from the synthetic run (dataset fingerprint `cca8a43cec67`, Claude extraction).

**Length:** about 680 spoken words, about 4:50 at 140 words a minute. With app navigation and pauses, plan on **5:15–5:45**. Record the full version first; the organisers want to see how long it takes. Cut options are at the end.

**Core message:** AI interprets the contract language, deterministic logic calculates the money, Finance validates the findings.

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

## 2. The opportunity — Slide 2 (about 30 s)
> How much value could be hiding here? MGI Research puts revenue leakage at three to five percent, but across the whole monetisation process. We address a narrower problem: the gap between contractual entitlement and invoiced price. So we deliberately plan on one percent.
>
> For an illustrative business with one billion dollars of billings in scope, that's ten million dollars worth investigating. Not ten million recovered: ten million to investigate, validate and quantify.
>
> We need a systematic way to find the discrepancies, prove which ones are valid, and track which ones turn into cash.

## 3. The solution — Slide 3 (about 35 s)
> AI Revenue Leakage Hunter connects what the contract entitles us to bill with what we actually bill. It works in three steps.
>
> First, AI reads the contract: prices, escalations and amendments, even rates written in words, like "two and one-half percent".
>
> Second, plain, deterministic arithmetic reprices every invoice line against that entitlement.
>
> Third, every finding goes to Finance with its evidence: the clause, the invoice line, and the calculation.
>
> One design rule: the AI reads the language. It never does the money.
>
> Let me show you one example in the prototype.

**Switch to the app.**

## 4. The Meridian case — App (about 1:45 including navigation)

**Screen: Home → *Priority case*.**
> Here's one case from our synthetic dataset: Meridian Freightways. The dates you'll see, 2024 and 2025, are a deliberate synthetic history, built to test amendments and escalations.

**Click *Open evidence* → *Contract evidence*, C-2003, page 4.**
> The original unit price was eleven twenty-five. On page four, an amendment raises it to twelve dollars from September 2024. The amendment is in the contract. The invoice records never picked it up.

**Click *Prioritised findings* → F-003. Point at the price chart, then the evidence panel.**
> Then in June 2025, the two-and-a-half percent escalation was applied, but to the wrong base price: eleven fifty-three instead of twelve thirty.
>
> Across fifteen invoice lines, that's about eighty-two thousand dollars of potential underbilling.

*Pause.*

> Every number is traceable to the clause and the invoice line, and Finance gets a recommended action and a draft rebilling note.

**Click *Review Queue* → *Data exceptions*. Point at IL-00801.**
> What the system refuses to do matters just as much. An invoice in euros against a dollar contract, with no approved exchange-rate policy? No number. It goes to a person. Duplicates, invalid dates and ambiguous clauses go to review too. The system never guesses.

**Click *Findings to validate* → F-003. Point at the decision controls. Do not record a decision.**
> And it doesn't replace Finance judgement. Each finding is presented for human validation, and the decision is captured in an audit trail.

**Switch back to the deck, slide 5.**

## 5. From detection to cash — Slide 5 (about 25 s)
> Detected is not validated, validated is not billed, and billed is not collected.
>
> Today the prototype covers detection and the Finance review workflow, with an audit trail. Billing correction, receivables and cash receipt are the target operating model we'd take into a pilot.

## 6. Proof, ask and close — Slide 6 (about 55 s)
> What's proven today: every finding comes with clause-level evidence and a deterministic calculation. Anything uncertain goes to review, and every decision is logged. It's a working prototype on synthetic data, with a hundred automated tests.
>
> On our development set, the AI version read every key contract field correctly and found all the seeded leakage, with no false overbilling. To be clear, that's a development set, not a blind test. Our next milestone is a blind test on contracts the system has never seen.
>
> What we need: a Finance partner to validate the rules and the workflow, time with the owners of our existing Finance platforms to see where this fits, and sponsorship for a controlled pilot on authorised data.

*Pause. Look at the camera.*

> The breakthrough isn't another dashboard that reports what happened. It's connecting what the business was entitled to earn with what it billed, and giving Finance the evidence to act on the difference.
>
> Thank you.

---

## Before you record
1. Confirm the branch and commit you are recording from, and dataset fingerprint `cca8a43cec67` (same data as the deck).
2. `.\scripts\tasks.ps1 offline`, then open http://localhost:8501.
3. Sidebar: *Contract terms from* = **Claude extraction (AI)**. Offline demo mode **on**.
4. Delete `data/output/review_decisions.csv` if it exists.
5. On Home, check: *Priority case* shows Meridian Freightways, **$82,107.94**; F-003 reads *Awaiting review*; *Finance validated* reads **$0**; *Cash recovered* reads **Not yet tracked**. Keep these visible where you can: they show potential, not recovered, value.
6. Review Queue → *Data exceptions*: IL-00801 (EUR invoice, USD contract) is listed.
7. Deck in presentation mode, with speaker notes on your screen only, not in the recorded window.
8. Click through slide 4 once as the fallback, speaking the section 4 lines over it.
9. Screen resolution, browser zoom and cursor visibility set; move the cursor deliberately, scroll only when the evidence needs it.
10. Mic check. Two full timed rehearsals **including** the deck-to-app-to-deck switches; write down the time per section.

If the app fails mid-recording, go to slide 4: it shows the same case in one screen. Use the section 4 script over it.

## Delivery
- Don't read the slides. Slow down on the Meridian case; pause after "eighty-two thousand dollars".
- Say figures conversationally ("about eighty-two thousand"), not to the cent.
- Keep architecture to one line: AI reads the language, arithmetic does the money.
- End on the deck, not on the app.

## If it must be shorter
- **About 4 minutes:** skip the Data exceptions click and say its lines over F-003; drop the Review Queue click (keep the sentence).
- **About 3:15:** also drop section 2 (the opportunity) and slide 2.

## If asked
- **How did AI compare with rules?** On the development set, a rules-only baseline missed almost 30% of the affected lines; the AI version found all of them, with no false overbilling. Development set, not blind; the blind test is next.
- **Why 1% and not 3–5%?** MGI's range covers the whole monetisation process. We address only contract-price leakage, so 1% is a deliberately narrower planning assumption.

## Do not say
- "Recovered" or "we found $X of revenue" as fact. Everything shown is synthetic, potential and unvalidated.
- That Finance One, AP Suite or other existing platforms can't do this. Their owners haven't confirmed it yet (plan v10, D1–D5).
- "100% accurate". The AI result is from the development set only, not a blind test.
- A partner's or mentor's endorsement, unless that person has agreed to it.
