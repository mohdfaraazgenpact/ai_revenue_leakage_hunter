# AI Revenue Leakage Hunter: PoC Plan, v16 (Final Pitch: O2C Fit and Judging Coverage)

> **v16 change note**: plan for today's live 7-minute pitch (deck + quick demo). It covers all seven judging criteria explicitly and adds one slide showing where Hunter fits in a client's existing order-to-cash (O2C) landscape, with a built / next / later roadmap. Builds on v13 (deck), v14 (UI) and v15 (fixes). **Status: proposed, awaiting the builder's go-ahead.**

## 1. Does the external reassessment cover the judging criteria?

Mostly yes. It names the right gaps, but five points need correcting before anything goes on a slide.

| # | In the reassessment | Correction |
|---|---|---|
| 1 | "Today's focus: … missed surcharges and minimum commitments" (Phase 1, current prototype) | **Not built.** Surcharges and minimum commitments were cut in v1. Built today: contract price vs invoice, missed/partial escalation (fixed and CPI, floors/caps), amendments not applied, unsupported credit notes, overbilling reported separately, held exceptions (FX, duplicates, invalid input). Presenting surcharges as built would break the mentor rule "pilot capabilities never presented as built". |
| 2 | Hunter "cross-checks entitlements against orders, pricing, fulfilment and invoices" | Built: contract ↔ invoice lines (+ billing adjustments). Order, fulfilment, AR and cash connections are **roadmap**. The O2C slide must show the difference (solid = built, dashed = proposed). |
| 3 | Market case: "avoid inventing TAM numbers" but no replacement | Use a segment argument, not a number: enterprises with individually negotiated B2B contracts, escalations and amendments, billed from a separate price master. Example segments: the three modelled in the synthetic data (logistics, manufacturing, high-tech services). |
| 4 | 7:00 run-of-show with no buffer; the new O2C slide isn't in its timing | Re-budgeted below to **6:35 spoken + 25 s buffer**, O2C slide included. |
| 5 | Phase 3 "predictive revenue leakage, margin erosion, customer profitability"; external vendor images | Too speculative for this jury, and no external product images. Phase 3 is kept modest: AP mirror, continuous monitoring, cross-customer prioritisation. |

It also gets one thing right that we should adopt: name the AI Solutions Store overlap (Contract Co-Pilot, Pricing Dispute Management) **only in Q&A**, as "to be mapped with the owners".

## 2. Judging criteria: where each is earned in the pitch

| Criterion | Where it lands | Key line |
|---|---|---|
| Business case | S1 hook, S2 $10M illustration, demo $82,107.94, S4 detection ≠ cash | "Potential to investigate, not recovered" |
| Market case | **S3 (new)**: who buys, where it sits | "Any enterprise that negotiates B2B contracts and bills from a price master" |
| Competitive advantage | **S5 (new)** Why Genpact; S3 "complements, not replaces" | Process + delivery access + Finance-ready evidence |
| Originality | S2 on-slide line; demo screen 5 (refuses to guess) | "AI interprets. Rules calculate. Finance decides." |
| Execution readiness | Demo (built today); **S6** 30/60/90 + ask; A4 | "Working prototype; 90 days to a go/no-go" |
| Technical feasibility | Demo; one dev-set line on S6 | Rules 222/311 lines and $139,908 false overbilling vs AI 311/311 and $0 (development set, not blind) |
| Scalability | **S3** built → next → later; S5 diagnostic → service → accelerator | "AI cost scales with contracts, not invoice lines" |
| Risk | **S6** risks and controls row; demo screens 5–6 | Wrong extraction → quote check + review; false finding → deterministic calc + Finance decision; FX → held; data → authorised tenant |

## 3. Deck changes (edit the current file in place, keeping today's 14:54 edits)

| Slide | Action | Content |
|---|---|---|
| S1 Hook and problem | Keep | No change |
| S2 Opportunity, gap, solution | Small edit | Put the line **"AI interprets. Rules calculate. Finance decides."** on the slide (today it's only in the notes) |
| **S3 Where Hunter fits** | **New** | See section 4 |
| Meridian slide | Keep hidden | Fallback if the browser fails |
| S4 Detection is not recovery | Keep | No change |
| **S5 Why Genpact** | **New** | Three columns: Process expertise (Finance, billing, contract admin, O2C) · Delivery access (works inside existing client O2C operations and platforms) · Reusable capability (an accelerator for transformation and managed services). Delivery model strip: Diagnostic (fixed fee) → Managed service (recurring) → Accelerator (transformation); optional outcome-linked fee only on Finance-validated, collected recovery. Footer: "Proposed; to be validated in a pilot." Genpact wording checked with the genpact-messaging skill. |
| S6 Proof, ask, close | **Rework** | 30/60/90 (Validate: Finance partner, blind test, AI policy, platform owners → Pilot: authorised data, Finance review → Evaluate: validated value, precision, review effort, progress to cash, go/no-go) · Risks and controls row (4 risks) · dev-set line · the three asks · closing line |
| Appendix A1–A4 | Keep | Q&A only. **Add A5 "Risks and controls"** (5 risks, full table) |

Deck rules kept: Genpact template layouts, Funnel Sans, Orange accent, Coral only for gaps and alerts, check_brand.py must pass, 16 pt body minimum.

## 4. New slide S3: "Where Hunter fits: a control layer across order-to-cash"

**Top band, existing client systems (grey, "unchanged"):**
Contract & pricing (CLM / CPQ) → Order (ERP / OMS) → Fulfilment (ERP / logistics) → Billing (ERP / billing) → Receivables (AR) → Collections & cash

**Overlay bar (Midnight Black, Orange label):** *AI Revenue Leakage Hunter: contract-to-cash intelligence layer.* Reads the entitlement, reprices the billing, evidences the gap, Finance decides.
- Solid connectors to **Contract & pricing** and **Billing**: "Built in PoC (synthetic data)"
- Dashed connectors to **Order, Fulfilment, Receivables**: "Pilot / roadmap"

**Bottom, three columns:**

| Today: built (synthetic data) | Next: pilot roadmap | Later: vision |
|---|---|---|
| Contract price vs invoiced price | Surcharges and fees | Supplier-side mirror in AP: overbilling against contract |
| Missed and partial escalations (fixed, CPI with floors and caps) | Minimum-commitment shortfalls | Continuous monitoring across entities |
| Amendments not applied | Volume tiers and rebates | Leakage prioritisation across customers and contracts |
| Unsupported credit notes | Order / usage → invoice completeness (unbilled) | |
| Uncertain cases held: FX, duplicates, invalid data | Scanned contracts (OCR); ERP and CLM connectors | |

Footer: "Works alongside ERP, CLM, CPQ, billing and AR platforms; it does not replace them. Next and Later are proposed, not built."

**Spoken (about 40 s):**
> Before the demo, here's where Hunter fits. Every enterprise already runs order-to-cash on ERP, contract management, billing and receivables platforms. Hunter doesn't replace any of them. It sits across them as a control layer, checking that what was billed matches what the contract entitles the business to charge. Today, in the prototype, that's the contract-to-invoice control point: prices, escalations, amendments and credits. With more data sources, the same layer extends to surcharges, minimum commitments, rebates and unbilled orders, and on the supplier side, to overbilling in accounts payable. Start with one high-value control, then grow the layer.

## 5. Demo walkthrough (HTML, 6 screens, about 2:00)

The screens were already recaptured today with the v15 fixes. Change only the speaker lines (key N) to this tighter narration, and narrate meaning, not navigation:

| Screen | Time | Line |
|---|---|---|
| 1 Priority case | 10 s | "One case from our synthetic dataset: Meridian Freightways, contract C-2003, awaiting Finance review." |
| 2 Contract evidence | 25 s | "The price was $11.25. On page 4, an amendment raises it to $12.00 from 29 September 2024. Billing never picked it up." |
| 3 Price chart | 25 s | "In June 2025 the 2.5% escalation was applied to the wrong base: $11.53 billed instead of $12.30. Across 15 invoice lines, about $82,000 of potential underbilling." |
| 4 Evidence and action | 20 s | "Every number traces to a clause and an invoice line. Finance gets a recommended action and a draft rebilling note." |
| 5 Data exceptions | 20 s | "Just as important is what it refuses to do. A euro invoice against a dollar contract, with no approved FX policy: no number. It goes to a person." |
| 6 Finance review | 20 s | "And it never decides. Finance validates, investigates or closes, and every decision goes into the audit trail. The system recommends; Finance decides." |

Banned fillers: "as you can see", "right", "correct?", "now I'm navigating".

## 6. Run of show (6:35 spoken, 25 s buffer)

| Time | Slide / activity | Duration |
|---|---|---|
| 0:00–0:30 | S1 Hook and problem | 30 s |
| 0:30–1:20 | S2 Opportunity, gap, solution | 50 s |
| 1:20–2:00 | S3 Where Hunter fits (new) | 40 s |
| 2:00–2:05 | Alt+Tab to the walkthrough | 5 s |
| 2:05–4:05 | Demo, 6 screens | 120 s |
| 4:05–4:30 | S4 Detection is not recovery | 25 s |
| 4:30–5:15 | S5 Why Genpact (new) | 45 s |
| 5:15–6:15 | S6 Pilot, risks, ask | 60 s |
| 6:15–6:35 | Closing line, "Thank you", **stop** | 20 s |

No appendix narration after "Thank you".

## 7. Deliverables

1. Deck: S2 edit, new S3 and S5, reworked S6, new A5; speaker notes updated; check_brand passes; rendered and visually checked. PDF backup.
2. `outputs/HTML/demo_walkthrough.html`: new speaker lines only.
3. `docs/pitch_script.md` v2: word-for-word 7-minute script with cues.
4. `docs/qa_prep.md` (new): 8 likely questions with answers (why Genpact; vs Contract Co-Pilot / Pricing Dispute Management; where's the $10M evidence; wrong extraction; why AI not rules; scale; business model; risks), plus one-liners for 23 + 1 = 24, $82,107.94 vs $77,674.11, and 29 Sep vs 25 Oct.
5. Optional, if judges may open GitHub: README refreshed to the 17 Dec state.
6. Commit to a new branch `ai_revenue_leakage_hunter_v7_final_pitch` (from v6); push on request.

## 8. Mentor controls (unchanged)
No new financial claims; no implied Finance validation or recovery; no claims that other platforms lack capabilities (internal tools are named only in Q&A, as "to be mapped"); pilot and roadmap items never presented as built; synthetic, potential, unvalidated throughout.

## 9. Decisions needed
- **D1.** Edit the current deck file in place (keeps today's 14:54 edits) rather than rebuilding from `build_pitch_deck.py`. *Recommended.*
- **D2.** S3 shows generic system categories only; internal Genpact tools are not named on slides. *Recommended.*
- **D3.** Make the optional README refresh, yes or no.
