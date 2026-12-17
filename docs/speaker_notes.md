# Speaker Notes · AI Revenue Leakage Hunter

For the current deck, `outputs/deck/AI_Revenue_Leakage_Hunter_pitch.pptx` (with the manual edits of 17 Dec), and the demo page, `outputs/HTML/demo_walkthrough.html`. Full script with delivery tips is in `docs/pitch_script.md`.

**Target 6 min 40 s to 6 min 45 s in rehearsal**, leaving a small buffer under 7 minutes. Show order 1 → 2 → 3 → demo → 5 → 6 → 7 → 8. Slide 4 is the hidden fallback.

## Slide 1 · Hook and problem (30 s)

The contract says one thing. The invoice says another. The cash never tells you why.

*[PAUSE]*

I'm [name], and this is AI Revenue Leakage Hunter. In order-to-cash, prices live in contracts. Base prices, annual increases, and amendments signed months later. Billing runs from a price master, the billing system's stored price list. When the two don't match, the difference can stay hidden, and a customer has little reason to tell you they've been charged less than the contract allows.

## Slide 2 · The opportunity, the gap and the solution (50 s)

How much could be hiding here? MGI Research puts revenue leakage at three to five percent, across the whole monetisation process. Our focus is narrower, whether the prices agreed in contracts actually reach the invoices. For planning purposes, we're using a one-percent assumption. To illustrate the scale, one percent of one billion dollars of relevant billings is ten million dollars potentially worth investigating. That's an opportunity to validate, not ten million recovered.

AI extracts the terms from the contract and explains each finding. Deterministic rules reprice every invoice line and calculate the money, so every number is traceable and repeatable. Finance validates and decides. The AI never does the money.

## Slide 3 · Where Hunter fits in order-to-cash (40 s)

Before the demo, here's where Hunter fits. Enterprises already run order-to-cash on ERP, contract, billing and receivables systems. Hunter replaces none of them. It works alongside them, checking whether the prices charged on invoices match the prices agreed in contracts. It's for companies with negotiated B2B contracts, annual increases and amendments.

The solid lines show what the prototype uses today, contract and invoice files. The dashed lines show the roadmap. Surcharges, minimum commitments, rebates and unbilled orders, followed later by supplier overbilling in accounts payable.

*[ALT+TAB to the demo page, screen 1]*

## Demo walkthrough · Meridian Freightways (about 1 min 40 s)

*Before you start.* Open the demo page full screen on screen 1. Each press of → shows the next highlight, and after the last highlight it moves to the next screen. The bar at the top of each screen shows the same page in the live app, started with `.\scripts\tasks.ps1 offline` on localhost port 8501, with contract terms from Claude extraction and Offline demo mode on. Press N on the demo page to show these lines on screen.

**Screen 1 · One case** *(Home › Priority case)*

*[→ case]* One case from our synthetic dataset. Meridian Freightways, contract C-2003, awaiting Finance review.

*[→ next screen]*

**Screen 2 · The entitlement is in the contract** *(Leakage Analysis › Contract evidence tab › Contract C-2003 › Page 4)*

*[→ original price]* The price was eleven twenty-five. *[→ amendment]* On page four, an amendment raises it to twelve dollars from 29 September 2024. But billing kept using the old price, even after the amendment took effect.

*[→ next screen]*

**Screen 3 · The wrong base price** *(Leakage Analysis › Prioritised findings tab › Open finding F-003)*

*[→ escalation]* In June 2025, the two-and-a-half percent annual increase was applied to the wrong starting price. The invoice showed eleven fifty-three, and the contract price was twelve thirty. *[→ total]* Across fifteen invoice lines, that's about eighty-two thousand dollars of potential underbilling.

*[PAUSE]* *[→ next screen]*

**Screen 4 · Every number traces back** *(Leakage Analysis › Prioritised findings tab › F-003, scroll to Contract evidence)*

*[→ calculation]* Every number traces to a clause and an invoice line. *[→ action]* Finance gets a recommended action and a draft rebilling note.

*[→ next screen]*

**Screen 5 · It knows when not to calculate** *(Review Queue › Data exceptions tab › IL-00801)*

*[→ exception]* Just as important is what it refuses to do. A euro invoice against a dollar contract, with no approved FX policy, gets no number. It goes to a person.

*[→ next screen]*

**Screen 6 · Finance decides** *(Review Queue › Findings to validate tab › F-003)*

*[→ status]* And it never decides. *[→ controls]* Finance validates, investigates or closes, and every decision goes into the audit trail. The system recommends, and Finance decides.

*[ALT+TAB back to the deck, slide 5]*

## Slide 5 · Detection is not the same as recovery (25 s)

Finding a discrepancy is only the first step. Finance has to validate it, billing has to be corrected, and the customer has to pay before it's a recovery. Today the prototype covers detection and the Finance review, with an audit trail. The pilot tests the next steps, billing correction and cash tracking.

## Slide 6 · Two advantages (45 s)

There are two advantages here, and they're different. The first is the approach. AI interprets, rules calculate, Finance decides, and every number carries its evidence.

The second is Genpact. Genpact already works inside Finance and order-to-cash operations, so we have a practical route to add Hunter alongside existing processes, without asking clients to replace their systems. Each pilot can help refine reusable rules and clause patterns, using only learnings that can be shared under client permissions and governance. And we measure the result, from potential, to validated, to collected.

Commercially, it starts as a fixed-scope diagnostic, becomes a managed service, and grows into an accelerator in Finance and O2C programmes.

## Slide 7 · 90 days to a go/no-go (60 s)

Here's how we'd validate Hunter in ninety days.

In the first thirty days, we secure authorised data, agree success criteria with Finance, establish today's review-effort baseline, and prepare a set of contracts that Hunter hasn't seen before.

From day thirty to sixty, we run Hunter on selected contracts and invoices. This includes the previously held-out test set, with Finance reviewing every finding against the agreed criteria.

In the final thirty days, we evaluate the results against the agreed criteria. How much potential leakage Finance validates, how accurately Hunter identifies discrepancies, and how much review effort it saves.

At the end, we make a go-or-no-go decision on expanding the pilot or moving towards production.

On our development dataset, rules alone identified 222 of 311 leakage lines. With AI-assisted extraction, the prototype identified all 311. That's encouraging, but it isn't independent validation. The held-out test will tell us whether that performance generalises.

## Slide 8 · Controlled risks, and what we need (45 s)

The risks are controlled by design. Every extracted contract term is checked against its source text, uncertain cases go to human review, calculations use fixed rules, and Finance makes the final decision.

What we need is a Finance partner, time with the platform owners, and sponsorship for a controlled pilot on authorised data.

*[PAUSE]*

The breakthrough isn't another dashboard that reports what happened. It's connecting what the business was entitled to earn with what it actually billed, and giving Finance the evidence to act on the difference.

Thank you.

*[STOP. No appendix narration.]*

## If something goes wrong

- **If the demo page fails**, type **4** and press Enter in the slide show for the hidden Meridian slide, and say the demo lines over it.
- **If you're running long**, don't rush the Meridian demo or the closing ask. Instead cut, in this order, the development-dataset paragraph on slide 7 (the numbers are on the slide), the MGI sentence on slide 2, and demo screen 6 (say its line over screen 5).
- **For questions**, use `docs/qa_prep.md` and appendix A1 to A5 in the deck.
