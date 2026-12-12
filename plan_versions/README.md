# Plan Versions — AI Revenue Leakage Hunter PoC

Each plan revision lives in its own folder. **v11 is the current plan** (v5 remains the approved base plan; v6 adds the hardening phase; v7 switches the LLM to Claude; v8 repositions the product as an O2C business solution; v9 prepares it for Mentor 1's review; v10 responds to Mentor 2 with the Finance story and live reveal; v11 records the review of the v5 branch).

| Version | Folder | Change |
|---|---|---|
| v1 | [v1_2-person-poc-plan](v1_2-person-poc-plan/plan.md) | Original 2-week, 2-FTE plan with 3 leakage types (price, surcharges, minimum commitment) |
| v2 | [v2_jury-lens](v2_jury-lens/plan.md) | Adds the jury perspective: scoring criteria, wow moments, Q&A, showcase flow, and an SME parallel track |
| v3 | [v3_1-builder-2-mentors](v3_1-builder-2-mentors/plan.md) | 1 builder + 2 mentors, single leakage type (price incl. missed escalation), review of existing code, file-level plan |
| v4 | [v4_gemini](v4_gemini/plan.md) | Free Google Gemini API as the LLM, response cache, data-policy rules |
| v5 | [v5_complete-llm-plan](v5_complete-llm-plan/plan.md) | Approved base plan. Complete end-to-end plan: scope, assumptions, tech stack, LLM design, development pipeline, success criteria with fallbacks, risk register |
| v6 | [v6_integrity-hardening](v6_integrity-hardening/plan.md) | Responds to the source-code review: freezes v1 as baseline, adds the integrity-hardening phase (P0 fixes, validation, evaluation integrity, synthetic integrity scenarios, generated README results), release gates and jury storyline |
| v7 | [v7_claude-backend](v7_claude-backend/plan.md) | LLM backend switches from free Gemini (blocked: no key, no policy approval) to Claude via Claude Code headless mode (`claude -p`) on the signed-in licence; first measured rules-vs-AI run on the development set |
| v8 | [v8_o2c-business-positioning](v8_o2c-business-positioning/plan.md) | Mentor 1 feedback: repositions the product as an O2C revenue-realisation and cash-inflow solution. Business-first home page, illustrative opportunity model, three value measures (detected / validated / recovered), end-to-end flow page, technical architecture link, audience-led navigation. Mockups in `mockups/` |
| v9 | [v9_mentor-review-ready](v9_mentor-review-ready/plan.md) | 1% rate presented as a conservative planning assumption (not a benchmark) with source caveats; jury wording; Mentor 1's five review questions; pre-PR checklist results; feature freeze until review |
| v10 | [v10_mentor2-finance-story](v10_mentor2-finance-story/plan.md) | Mentor 2 feedback: problem-first story, Home redesigned around potential / validated / recovered and one priority case, 2-minute four-reveal live demo (`docs/live_reveal.md`), differentiation as a hypothesis with questions D1-D5 for Finance One / AP Suite owners, partner roles, Finance meeting message, 6-slide deck outline |
| v11 | [v11_v5-branch-review](v11_v5-branch-review/plan.md) | Review of the v5 branch: no new features; priorities re-ranked (Finance validation, D1-D5, blind holdout, deck and rehearsal, B-001); watch points W1-W3 (synthetic potential label, 2024-25 dates, don't lead with AI accuracy); deck built on evidence in hand |
| v12 | [v12_recorded-pitch](v12_recorded-pitch/plan.md) | Previous recording baseline. Recorded pitch: external runbook checked against the repo; eight fixes (timing, script/screen order, extraction-source check, W1–W3, slide 2 source, no recorded decision); six-slide Genpact deck with speaker notes; revised `docs/pitch_script.md` and `docs/live_reveal.md` |
| **v13** | [v13_deck-restructure-proposal](v13_deck-restructure-proposal/plan.md) | **Current. Mentor-approved (A1, B1, C2, D1, E1) and built.** Click-through demo page replaces live app navigation; one opportunity/gap/solution slide; "complements the existing Finance ecosystem" on slide 5; Meridian slide hidden as fallback; appendix A1–A4 (end-to-end flow, where each step lives, $82,107.94 line by line, pilot proposition) |

To add a revision, create `vN_<short-name>/plan.md` with a one-line change note at the top, and add a row here.
