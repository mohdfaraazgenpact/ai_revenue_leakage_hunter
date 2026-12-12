# AI Revenue Leakage Hunter: PoC Plan, v9 (Mentor Review Ready)

> **v9 change note**: tightens how the 1% leakage rate is presented (a conservative planning assumption, not a benchmark), adds the jury wording, defines Mentor 1's five review questions for the v8 home page and journey, and records the pre-PR checklist. Freezes the business story after this review: no new major features until Mentor 1 has signed off; focus then moves to blind validation and measurable pilot outcomes. Everything in v8 (pages, three value measures, sources) still applies.

## 1. The 1% rate: assumption, not benchmark
The 1% is our **conservative modelling assumption**, not a published industry rate. The published sources support the size of the broader problem, but measure different things, so they are context, not direct benchmarks:

| Source | Figure | Measures |
|---|---|---|
| MGI Research, *Revenue Leakage Series Part 1* (Dec 2025) | At least 3–5% | Revenue leakage, share of revenue; no sample or method published |
| WorldCC, *Contract Management: An Overlooked Driver of Business Agility and Financial Performance* (Aug 2025) | Almost 9% | Losses from poor contract management, share of annual revenue (broader than billing) |
| WorldCC with Deloitte, *The ROI of Contracting Excellence* (2023) | 8.6% | Contract-value erosion, share of contract value |

Links are in v8 section 3 and on the app's Home page ("Sources and caveats").

**Caveat:** a lower assumption is not automatically conservative for every client. The 1% must be tested against the client's addressable billings and validated price leakage in a controlled pilot.

**Home-page caption (now in the app):**
> Illustrative opportunity: 1% of addressable annual billings. This is a conservative planning assumption, not a measured industry rate or validated recovery forecast. Published leakage estimates are higher but use broader scopes and different measurement bases.

**Jury wording (now in `docs/jury_storyline.md`):**
> To size the opportunity, we use a deliberately conservative 1% assumption against addressable annual billings. Published estimates are higher: MGI Research reports revenue leakage of at least 3–5%, while WorldCC reports losses associated with poor contract management of around 9%. These studies use broader definitions and different measurement bases, so we do not treat them as direct benchmarks for our solution. Our 1% is a planning assumption for a price-leakage use case, which we will validate through a controlled pilot.

## 2. Mentor 1 review (closes v8 item 24)
Ask Mentor 1 to answer five questions on the Home page and journey:

| # | Area | Question | Answer |
|---|---|---|---|
| R1 | Business proposition | Does the page immediately communicate improved revenue realisation and cash inflow? | |
| R2 | Opportunity sizing | Is the 1% assumption clearly labelled as illustrative and not a measured industry benchmark? | |
| R3 | Audience | Does the experience make sense to an O2C leader or Finance controller without technical explanation? | |
| R4 | End-to-end journey | Is the path from contract discrepancy to validated recovery and cash receipt clear? | |
| R5 | Trust and controls | Are potential leakage, validated recovery opportunity and actual cash recovered clearly separated? | |

Mentor 1 also approves the business wording (caption, jury line) before merge.

## 3. Pre-PR checklist (run 2026-10-22)
| Check | Result |
|---|---|
| v4 branch contains the intended commits | Pass. Ahead of `v3_validation` by 4: `15397c8` Claude backend, `8da9e09` cache provenance, `77f75a3` O2C repositioning, `275bde5` source note, plus the v9 wording commit |
| Tests and lint on the branch to merge | Pass. 100 tests, ruff check and format clean; all 6 pages render headlessly (cached AI) |
| Source note and caveats reachable | Pass. Home page "Sources and caveats" expander; jury storyline points to it |
| 1% labelled an assumption everywhere | Pass. Home caption, rate help text, expander, jury storyline. Business Impact calculator defaults to the synthetic run's measured rate and is labelled simulated |
| Architecture and end-to-end links resolve to committed resources | Pass. Both are in-app pages; the architecture page renders `docs/technical_architecture.md` (committed); GitHub link goes to the repo root |
| Mentor 1 approves wording and journey | **Open** (section 2) |

PR base: merging into `ai_revenue_leakage_hunter_v3_validation` also brings in the Claude-backend commits, which v7 planned to merge after mentor review. Either get both reviewed together, or merge `v3_claude_backend` first.

## 4. Work items (2026-10-22)
Items 11–16 (v7) and 17–23 (v8) unchanged. Updated and new items:

| # | Item | Owner | Status |
|---|---|---|---|
| 23 | Source note for the 1% rate | Builder | Done; wording tightened in v9 |
| 24 | Mentor 1 reviews Home page and journey (R1–R5) | Mentor 1 | Open |
| 25 | Mentor 1 approves business wording; open the PR | Builder + Mentor 1 | Open, after item 24 |
| 26 | Feature freeze on the business story until item 24 is signed off | Builder | Active |

## 5. Next steps (in order)
1. Send Mentor 1 the app link or a walkthrough with questions R1–R5.
2. Apply only wording fixes from the review; open the PR.
3. Return to v7's critical path: B-001 confirmation, Mentor 1's decisions and blind holdout (B-005) with thresholds agreed in advance, prompt-injection test (AI-04).
4. Plan the controlled pilot that tests the 1% assumption and measures validated value and cash recovered.
