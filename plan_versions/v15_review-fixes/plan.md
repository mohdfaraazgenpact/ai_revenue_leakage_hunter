# AI Revenue Leakage Hunter: PoC Plan, v15 (Review Fixes)

> **v15 change note**: fixes the numerical and workflow issues raised by an external review of the v6 UI-theme branch. A mock jury had flagged three of them on 15 Dec. Same branch as v14 (`ai_revenue_leakage_hunter_v6_ui_theme`). Engine results are unchanged: same 24 findings, same amounts, same evaluation. v13 remains the pitch design; the submitted recording still shows the earlier screens.

## 1. Issues and fixes

| # | Issue raised | Cause | Fix |
|---|---|---|---|
| 1 | Home shows 23 findings, Review Queue 24 | Different scopes, unlabelled: 23 underbilling + 1 overbilling | Every count says what it counts: "23 underbilling findings"; "All 24 findings (23 underbilling, 1 overbilling)"; a Review Queue caption explains the split; "Data exceptions (5 held, 2 duplicates)" replaces "(7)" |
| 2 | $82,107.94 potential vs $77,674.11 recoverable, unexplained | The recoverable figure is an illustrative age-weighted estimate (100% / 60% / 20%), shown without its basis | Each finding shows a "Two different measures" note under the narrative: full calculated gap vs illustrative recoverable, weights stated, not validated, neither is cash |
| 3 | Amendment effective 29 Sep 2024, price master "effective 25 Oct 2024" | The action inserted the first affected invoice date where it said "effective" | `entitlement_date()` in `src/findings.py`: the action uses the contractual date the correct price took effect, with the first affected invoice in brackets. 18 actions changed (amendments and escalations) |
| 4 | Review decision defaults to "Validated" | `st.radio` selects the first option | No decision preselected; Record decision is disabled until one is chosen |
| 5 | Simulated validation must stay unmistakable | — | Already labelled on every page that shows it ("Finance validated (demo)", "Simulated decisions", "Simulated Finance decisions in this demo"). No change |

## 2. Found and fixed along the way
- **AI narratives falling back to the template.** The number guardrail treated numbered-step markers ("2. Load the amended Unit Price…") as unverified figures, so 8 of 24 narratives used the template text. List markers at the start of a line are now ignored; numbers inside the steps are still checked (2 new tests). Result: 23 of 24 narratives from Claude. F-018 still falls back: it numbers steps inline as "(2)".
- **`.env` has `EXTRACTOR=rule`.** A plain `python -m src.pipeline --explain` uses the rules-baseline terms, not the Claude terms the demo uses. The first regeneration run did this. Its outputs were replaced, and its 25 unused cache entries deleted. **Always run the demo pipeline with `--terms data/extracted/llm`**, or change `.env`.

## 3. Regeneration
- `python -m src.pipeline --terms data/extracted/llm --explain`: 18 new Claude explanations through `claude -p` (B-001, Mentor 2's confirmation of scripted use, is still open), then a check run in readonly cache mode to prove that every narrative comes from cache.
- Same 24 findings, same amounts, IDs and priority order as before (compared field by field). `src.evaluate --check` is unchanged (root-cause accuracy 1.0).
- F-003's narrative is new Claude text: it now states the 29 September 2024 effective date. The capture scripts' text checks follow the new wording.
- 102 tests pass; ruff clean. Demo walkthrough 6/6 and jury story 12/12 recaptured; `review_decisions.csv` removed afterwards.

## 4. Open points
1. The submitted recording shows the pre-fix screens: 23/24 counts, no recoverable explanation, and the 25 Oct date in the action. Prepare a one-line answer for each in case judges ask, or re-record if allowed.
2. F-018 inline "(2)" guardrail case (minor; $1,600 finding).
3. The "Two different measures" note uses Streamlit's blue info style, which is off-palette (cosmetic).
4. Add the 18 new cache entries to git so the offline demo works from a fresh clone (done in this commit).
