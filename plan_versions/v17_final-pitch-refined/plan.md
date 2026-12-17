# AI Revenue Leakage Hunter: PoC Plan, v17 (Final Pitch, Refined)

> **v17 change note**: v16 with four refinements from the external review (17 Dec), which endorsed v16 as the final plan. **A** market: an ideal customer profile, not a market size. **B** two separate advantages: Hunter's approach vs Genpact's ability to commercialise it. **C** O2C slide: built vs roadmap made unmistakable, and "data used in the PoC" instead of "integrations". **D** pilot: measurable exit criteria per stage, no invented targets. Rehearsal target 6:35–6:45. **Status: final plan, not yet built; awaiting the builder's go-ahead.** Supersedes v16.

**Principle for today:** sell what is built, demonstrate what works, explain what comes next, and never present roadmap capabilities as delivered.

## 1. Corrections carried over from v16

These stay in force. Each is a claim the external reassessment made that the prototype can't support.

| # | Claim | What is true |
|---|---|---|
| 1 | Surcharges and minimum commitments are in the current prototype | **Not built** (cut in v1). Built: contract price vs invoice, missed and partial escalations (fixed, CPI with floors and caps), amendments not applied, unsupported credit notes, overbilling reported separately, held exceptions (FX, duplicates, invalid input). |
| 2 | Hunter cross-checks orders, fulfilment, AR | It reads contracts and invoice lines (plus billing adjustments). Everything else is roadmap. |
| 3 | Market size | No market-size number. Ideal customer profile only (refinement A). |
| 4 | A 7:00 run of show | 6:35 spoken + 25 s buffer, the O2C slide included. |
| 5 | Phase 3: predictive leakage, margin erosion; vendor images | Modest vision only; no external product images. |

**A correction to the review itself:** the prototype has **no integrations**. It reads files. "Solid" on the O2C slide means *data the PoC uses* (contract documents, invoice lines), not a connected system.

## 2. Judging criteria: where each is earned

| Criterion | Where it lands | Key line |
|---|---|---|
| Business case | S1 hook, S2 $10M illustration, demo $82,107.94, S4 detection ≠ cash | "Potential to investigate, not recovered" |
| Market case | **S3** ideal customer profile | "Enterprises with negotiated B2B contracts, escalations and amendments, billed from a price master" |
| Competitive advantage | **S5**: *Hunter's approach* + *Genpact's route to clients* (two separate advantages) | "The approach makes it trustworthy; Genpact makes it deployable" |
| Originality | S2 on-slide line; demo screen 5 | "AI interprets. Rules calculate. Finance decides." |
| Execution readiness | Demo; **S6** stages with exit criteria; the ask | "Working prototype; 90 days to a go/no-go against thresholds agreed up front" |
| Technical feasibility | Demo; dev-set line on S6 | Rules 222/311 lines, $139,908 false overbilling vs AI 311/311, $0 (development set, not blind) |
| Scalability | **S3** today → next → later; S5 diagnostic → service → accelerator | "AI cost scales with contracts, not invoice lines" |
| Risk | **S6** risks and controls row; demo screens 5–6; A5 | Each risk paired with a built control or a pilot step |

## 3. Deck changes (edit the current file in place, keeping today's 14:54 edits)

| Slide | Action | Content |
|---|---|---|
| S1 Hook and problem | Keep | — |
| S2 Opportunity, gap, solution | Small edit | Put **"AI interprets. Rules calculate. Finance decides."** on the slide |
| **S3 Where Hunter fits** | **New** | Section 4 |
| Meridian slide | Keep hidden | Browser fallback |
| S4 Detection is not recovery | Keep | — |
| **S5 Two advantages** | **New** | Section 5 |
| S6 Pilot, risks, ask, close | **Rework** | Section 6 |
| A1–A4 | Keep | Q&A only |
| **A5 Risks and controls** | **New** | Full table, section 6.3 |

Deck rules: Genpact template layouts, Funnel Sans, Orange accent, Coral only for gaps and alerts, 16 pt body minimum, check_brand.py passes, rendered and checked visually, PDF backup.

## 4. S3: "Where Hunter fits: a control layer across order-to-cash"

**Top band, the client's existing systems (grey, unchanged):**
Contract & pricing (CLM / CPQ) → Order (ERP / OMS) → Fulfilment (ERP / logistics) → Billing (ERP / billing) → Receivables (AR) → Collections & cash

**Overlay bar (Midnight Black, Orange label):** *AI Revenue Leakage Hunter: contract-to-cash control layer.* Reads the entitlement, reprices the billing, evidences the gap, Finance decides.

**Connectors: the distinction must be unmistakable (refinement C):**
- **Solid Orange, labelled "Used in the PoC (files, synthetic data)":** Contract & pricing; Billing.
- **Dashed grey, labelled "Roadmap: not built":** Order; Fulfilment; Receivables; Collections & cash.
- Legend in the corner: solid = used in the prototype today · dashed = proposed. Plus one line: "The PoC reads files; no live system integrations yet."

**Ideal customer profile (refinement A), one line under the band:** *For enterprises with individually negotiated B2B contracts, escalations and amendments, high invoice volumes, and billing run from a price master.*

**Three columns:**

| Today: built (synthetic data) | Next: pilot roadmap | Later: vision |
|---|---|---|
| Contract price vs invoiced price | Surcharges and fees | Supplier-side mirror in AP: overbilling against contract |
| Missed and partial escalations (fixed, CPI with floors and caps) | Minimum-commitment shortfalls | Continuous monitoring across entities |
| Amendments not applied | Volume tiers and rebates | Leakage prioritisation across customers and contracts |
| Unsupported credit notes | Order / usage → invoice completeness (unbilled) | |
| Uncertain cases held: FX, duplicates, invalid data | Scanned contracts (OCR); ERP and CLM connectors | |

Footer: "Works alongside ERP, CLM, CPQ, billing and AR platforms; it does not replace them. Next and Later are proposed, not built."

**Spoken (about 40 s):**
> Before the demo, here's where Hunter fits. Enterprises already run order-to-cash on ERP, contract management, billing and receivables platforms. Hunter doesn't replace any of them. It sits across them as a control layer, checking that what was billed matches what the contract entitles the business to charge. It's built for companies that negotiate B2B contracts with escalations and amendments, and bill from a price master. Today the prototype covers one control point, contract to invoice: prices, escalations, amendments and credits. The dashed lines are the roadmap: with more data sources, the same layer extends to surcharges, minimum commitments, rebates and unbilled orders, and on the supplier side, to overbilling in accounts payable.

**If asked about market size:** "We haven't sized it. Sizing needs client and industry data, which is part of the pilot. What we can say is who it's for."

## 5. S5: "Two advantages: how Hunter works, and why Genpact can take it to clients"

Two panels, clearly separate (refinement B):

**Left: Hunter's approach (product differentiation, built)**
- AI interprets the contract; deterministic rules calculate the money; Finance decides.
- Every finding carries its clause, invoice lines and calculation.
- Uncertain cases are held for a person, never guessed.

**Right: Genpact's route to clients (commercialisation, proposed)**
- **Domain expertise:** Finance, billing, contract administration and O2C process knowledge.
- **Route to clients:** deployed inside existing Finance transformation engagements, next to the client's current platforms.
- **Repeatable service:** clause patterns and rules validated in each pilot carry over to the next client.

**Delivery model strip:** Diagnostic (fixed fee) → Managed service (recurring fee) → Accelerator (in transformation programmes). Optional outcome-linked fee only on Finance-validated, collected recovery, subject to commercial and legal approval.

Footer: "Commercial model proposed; to be validated in a pilot." Genpact wording checked with the genpact-messaging skill before it goes on the slide.

**Spoken (about 45 s):**
> There are two advantages here, and they're different. The first is the approach: AI interprets, rules calculate, Finance decides, and every number carries its evidence. That's what makes the findings trustworthy. The second is Genpact: we already work inside clients' Finance and O2C operations, so this can be deployed through engagements we run today, and every pilot makes the rules and clause patterns better for the next client. Commercially, it starts as a fixed-scope diagnostic, becomes a managed service, and grows into an accelerator in Finance transformation.

## 6. S6: "From prototype to a controlled pilot"

### 6.1 Stages with measurable exit criteria (refinement D)

No performance targets are set before a baseline exists. Thresholds are agreed with Finance in stage 1, then the pilot is measured against them.

| Stage | Activities | Exit criteria (measurable, no invented targets) |
|---|---|---|
| **Days 1–30 · Validate** | Finance partner on board; authorised data access; AI and data policy approval; blind test; platform-owner review | Data access granted · agreed contract sample (proposal: 50–100 contracts with 12–24 months of invoices) ingested · blind test run against thresholds **agreed in advance** · baseline recorded (current review effort, known issues) |
| **Days 31–60 · Pilot** | Extraction and reconciliation on authorised data; Finance reviews every finding | Every finding has a Finance decision (validated / unresolved / closed, with reason) · a sample of contracts *without* findings is manually reviewed, to estimate misses · precision measured |
| **Days 61–90 · Evaluate** | Measure outcomes; go/no-go | Finance-validated value · precision against the agreed threshold · review effort per finding against the baseline · progress to billing correction · **go/no-go decision against the day-30 thresholds** |

### 6.2 On the slide

The three stages, each with 2–3 exit criteria; one dev-set line ("Development set: AI found 311/311 seeded leakage lines vs 222 for rules; $0 vs $139,908 false overbilling. Not a blind test; the blind test is stage 1."); a **risks and controls** row (4 items); the three asks; the closing line.

### 6.3 Risks and controls (4 on S6, full table on A5)

| Risk | Control |
|---|---|
| AI misreads a clause | Verbatim quote check, confidence fields, uncertain terms held for review; blind test in stage 1 |
| False finding | Deterministic calculation; Finance decides every finding; precision measured in stage 2 |
| FX and data quality | No approved policy, no number: held for a person (built) |
| Data confidentiality | Authorised data only, an approved AI endpoint, the client's or Genpact's approved tenant, access controls (pilot) |
| Finance adoption (A5 only) | Finance sponsor from day 1; review effort measured against the baseline |

**Asks:** a Finance / O2C partner; time with the Finance platform owners; sponsorship for a controlled pilot on authorised data.

**Close:** "The breakthrough isn't another dashboard that reports what happened. It's connecting what the business was entitled to earn with what it billed, and giving Finance the evidence to act on the difference. Thank you." **Then stop.**

## 7. Demo: Meridian only, 6 screens, about 2:00

Keep the screenshots (recaptured in v15). Change only the speaker lines (key N). Add no other use cases: the Meridian chain alone shows originality, feasibility, execution and risk control: amendment → escalation → invoice gap → deterministic amount → evidence → held cases and Finance decision.

| Screen | Time | Line |
|---|---|---|
| 1 Priority case | 10 s | "One case from our synthetic dataset: Meridian Freightways, contract C-2003, awaiting Finance review." |
| 2 Contract evidence | 25 s | "The price was $11.25. On page 4, an amendment raises it to $12.00 from 29 September 2024. Billing never picked it up." |
| 3 Price chart | 25 s | "In June 2025 the 2.5% escalation was applied to the wrong base: $11.53 billed instead of $12.30. Across 15 invoice lines, about $82,000 of potential underbilling." |
| 4 Evidence and action | 20 s | "Every number traces to a clause and an invoice line. Finance gets a recommended action and a draft rebilling note." |
| 5 Data exceptions | 20 s | "Just as important is what it refuses to do. A euro invoice against a dollar contract, with no approved FX policy: no number. It goes to a person." |
| 6 Finance review | 20 s | "And it never decides. Finance validates, investigates or closes, and every decision goes into the audit trail. The system recommends; Finance decides." |

Banned: "as you can see", "right", "correct?", narrating navigation, reading every number on screen.

## 8. Run of show (6:35 spoken; rehearse to 6:35–6:45)

| Time | Slide / activity | Duration |
|---|---|---|
| 0:00–0:30 | S1 Hook and problem | 30 s |
| 0:30–1:20 | S2 Opportunity, gap, solution | 50 s |
| 1:20–2:00 | S3 Where Hunter fits | 40 s |
| 2:00–2:05 | Alt+Tab to the walkthrough | 5 s |
| 2:05–4:05 | Demo, 6 screens | 120 s |
| 4:05–4:30 | S4 Detection is not recovery | 25 s |
| 4:30–5:15 | S5 Two advantages | 45 s |
| 5:15–6:15 | S6 Pilot, risks, ask | 60 s |
| 6:15–6:35 | Close, "Thank you", stop | 20 s |

## 9. Deliverables, in order

1. **Deck:** S2 edit; new S3, S5, A5; reworked S6; speaker notes; check_brand passes; rendered and visually checked; PDF backup.
2. **Demo walkthrough:** new speaker lines only.
3. **`docs/pitch_script.md` v2:** word-for-word, with slide transitions, demo key cues and the close.
4. **`docs/qa_prep.md`:** market opportunity and size; differentiation (incl. Contract Co-Pilot and Pricing Dispute Management, "to be mapped with the owners"); technical architecture; integration; security; pilot feasibility; commercial model; financial assumptions ($10M, recoverable estimate), plus one-liners for 23 + 1 = 24, $82,107.94 vs $77,674.11, and 29 Sep vs 25 Oct.
5. **Timed rehearsal**, then one Q&A rehearsal (the builder).
6. Optional: refresh the repo README to the 17 Dec state.
7. Commit to `ai_revenue_leakage_hunter_v7_final_pitch` (from v6); push on request.

## 10. Mentor controls (unchanged)

No new financial claims; no implied Finance validation or recovery; no claims that other platforms lack capabilities (internal tools named only in Q&A, as "to be mapped"); pilot and roadmap items never presented as built; synthetic, potential, unvalidated throughout.

## 11. Decisions

- **D1.** Edit the current deck in place, keeping today's 14:54 edits. *Recommended; endorsed by the external review.*
- **D2.** Generic system categories on slides; internal Genpact tools only in Q&A. *Recommended; endorsed.*
- **D3.** Make the optional README refresh. *Open.*
- **D4.** Plans v14–v17 mirrored into the repo's `plan_versions/`. *Done with this version.*
