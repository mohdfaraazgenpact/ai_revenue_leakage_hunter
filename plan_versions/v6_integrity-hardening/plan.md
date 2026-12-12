# AI Revenue Leakage Hunter: PoC Plan, v6 (Integrity Hardening)

> **v6 change note**: responds to the external source-code review of branch `ai_revenue_leakage_hunter_v1`. It freezes v1 as the baseline and adds a hardening phase before any further features. That phase covers financial-integrity and evaluation fixes, missing synthetic scenarios, a reproducible results pipeline and release gates. Everything else in v5 still applies.

## 1. Why the plan changed
The review found four P0 issues that could put wrong numbers in front of the jury:
- cross-currency comparisons
- duplicate lines counted twice
- the `compounding` field ignored
- duplicate keys distorting evaluation

It also found a silent fallback to answer-key terms, plus row-level validation gaps that crashed a whole run. Its verdict was that fixing correctness and evaluation is worth more than adding features. v6 puts that first.

## 2. Branching
- `ai_revenue_leakage_hunter_v1`: baseline, pushed, frozen.
- `ai_revenue_leakage_hunter_v2`: hardening work, in small testable commits. Merge to `main` after mentor review.

## 3. Work items and status (2026-10-15)
| # | Item | Status |
|---|---|---|
| 1 | P0 fixes: currency → REVIEW; duplicate handling (exact / conflicting / possible); `compounding` honoured; evaluation fails on ambiguous or unmatched keys | Done |
| 2 | No fallback to `data/eval/gold`; `--oracle` mode labelled in outputs and app | Done |
| 3 | Row validation and quarantine with `input_issues.csv`; invoice arithmetic check; strict adjustment types incl. `return_credit` | Done |
| 4 | Unresolved escalation date or rate → REVIEW instead of ignoring the clause | Done |
| 5 | Regression test for every defect + hand-computed boundary tests (64 tests) | Done |
| 6 | Synthetic integrity overlay (credits, unsupported credit, returns, duplicates, currency, malformed rows) + `expected_outcome` labels | Done; Mentor 1 review (B-009) |
| 7 | Evaluation: separate underbilling / overbilling / review-routing / contract metrics; line-level $ error; TN and denominators | Done |
| 8 | README results generated from the run, with dataset fingerprint + commit; byte-identical regeneration | Done |
| 9 | UI: no claim-style labels, illustrative recoverability, simulated value calculator, CSV exports, review queue, oracle banner | Done; walkthroughs UX-01/UX-04 open |
| 10 | Prompt v2: compounding field, untrusted-data instruction | Done; live test needs key |
| 11 | Blind contract-level holdout (B-005) | Open, Mentor 1 |
| 12 | Live Gemini run and rules-vs-AI comparison (B-001, B-002, B-004) | Open, needs key + policy |
| 13 | Decisions needing sign-off: rounding/compounding default, FX, adjustment signs, recoverability (B-003, B-007, B-008) | Open, Mentor 1 |

## 4. Release gates
Defined in `ai_revenue_leakage_hunter_poc/docs/release_gates.md`: financial correctness, data integrity, ground truth, evaluation, AI comparison, UI and claims, reproducibility. **No AI accuracy figure goes to the jury until the Evaluation and AI comparison gates are met.**

## 5. Jury storyline
`ai_revenue_leakage_hunter_poc/docs/jury_storyline.md`. Lead with trustworthiness and evidence. State plainly what is proven and what is not yet proven.

## 6. Next steps (in order)
1. Mentor 1 reviews D-010 to D-019 and the overlay scenarios (B-003, B-006, B-007, B-008, B-009).
2. Mentor 1 writes 3-5 blind contracts with an answer key (B-005), split by contract.
3. Get the Gemini key and policy approval (B-001, B-002). Then run `tasks.ps1 all` and compare rules vs Gemini on the development and blind sets.
4. Update the app, README (auto-generated) and storyline from the measured results only.
