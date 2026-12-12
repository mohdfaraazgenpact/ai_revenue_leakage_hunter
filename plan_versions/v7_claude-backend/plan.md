# AI Revenue Leakage Hunter: PoC Plan, v7 (Claude Backend)

> **v7 change note**: the LLM backend switches from the free Gemini API (blocked by no key and no policy approval) to Claude via Claude Code headless mode (`claude -p`) on the builder's signed-in licence, behind the existing `LLMClient` interface. This unblocks the rules-vs-AI benchmark. Everything else in v6 still applies: validation and mentor sign-off come before new features.

## 1. Why the plan changed
The AI comparison gate was blocked on B-001 (policy approval for free Gemini) and B-002 (no API key). Claude is an enterprise-sanctioned tool that the builder already holds a licence for, and the Claude Code CLI can be called non-interactively. The design rule does not change: the LLM reads contracts and writes explanations, and deterministic Python does all the money arithmetic.

## 2. Branching
- `ai_revenue_leakage_hunter_v1`: baseline, pushed, frozen.
- `ai_revenue_leakage_hunter_v2`: hardening, frozen as tag `v2-baseline` (snapshot in `baselines/v2-1030259/`).
- `ai_revenue_leakage_hunter_v3_validation`: validation phase, 88 regression tests.
- `ai_revenue_leakage_hunter_v3_claude_backend` (new, from v3): the Claude backend and the first measured AI run. Merge into v3 validation after mentor review.

## 3. How the Claude backend works
| Aspect | Design |
|---|---|
| Call | `claude -p --output-format json --model claude-sonnet-5-5 --json-schema <Pydantic schema>`, prompt on stdin |
| Isolation | `--tools ""` (no file, shell or web access), `--safe-mode` (no CLAUDE.md, skills, hooks, MCP), `--no-session-persistence`, empty temp working directory. The model sees only the prompt, never the answer key or generator |
| Output | The CLI validates the output against the schema (`structured_output`); the existing quote verifier, value-in-quote checks and review queue then apply unchanged |
| Reproducibility | No temperature control in the CLI, so live calls can vary. The disk cache makes a run replayable offline; each cache entry records provider and models used; `provenance.txt` records reader, model and prompt version |
| Switching | `LLM_PROVIDER=claude_code` or `gemini` in `.env`. No key is stored in the repo |
| Tests | 12 new unit tests with a fake subprocess runner (100 total) |

## 4. Work items and status (2026-10-19)
| # | Item | Status |
|---|---|---|
| 1–10 | v6 hardening items | Done (v2 baseline) |
| 11 | Blind contract-level holdout (B-005) | Open, Mentor 1 |
| 12 | Live AI run and rules-vs-AI comparison (B-002, B-004) | Done on the development set (2026-10-19); B-002 and B-004 closed |
| 13 | Decisions needing sign-off: rounding/compounding default, FX, adjustment signs, recoverability (B-003, B-007, B-008) | Open, Mentor 1 |
| 14 | Confirm scripted use of the Claude licence for this synthetic-data PoC (B-001, reworded) | Open, Mentor 2 |
| 15 | Prompt-injection test (AI-04): a synthetic contract with an injected clause, run live | Open, now possible |
| 16 | Explanation guardrail over-blocks step numbers and page references: 8 of 24 narratives fell back to the template (B-010) | Open, Mentor 2 |

## 5. Results on the development set (synthetic, not blind)
Dataset fingerprint `cca8a43cec67`, 1,580 ground-truth invoice lines, 311 seeded leakage lines worth $757,338.

| Terms source | Field accuracy | Leakage lines found | $ found vs seeded | False overbilling | Lines to review | Gate |
|---|---|---|---|---|---|---|
| Answer key (engine-only check) | 100% (by definition) | 311/311 | $757,338 (0.0% error) | $0 | 5 | PASS |
| Rules baseline (regex) | 94.1% | 222/311 (71.4%) | $499,409 (34.1% error) | $139,908 | 335 | FAIL |
| Claude (`claude-sonnet-5-5`, Claude Code, prompt v2) | 100% (254/254 fields; 30/30 contracts) | 311/311 | $757,338 (0.0% error) | $0 | 5 | PASS |

All 106 citations verified verbatim; 0 contracts failed; about 10–15 s per contract. A cache-only replay with the CLI disabled gave identical results. Vetting: 37 pass, 4 blocked, 1 fail (EVAL-04, no blind set), 1 n/a.

These numbers come from the same generator the rules were built against. They are **development-set** results, not independent validation. No AI accuracy figure goes to the jury until the blind holdout (B-005) has been run with thresholds agreed in advance.

## 6. Next steps (in order)
1. Mentor 2 confirms scripted Claude use is permitted for synthetic data (B-001).
2. Mentor 1 reviews D-010 to D-021 and the overlay scenarios (B-003, B-006, B-007, B-008, B-009), and writes 3–5 blind contracts with an answer key (B-005).
3. Agree acceptance thresholds before running the blind set; run it once, without tuning the prompt or rules on it.
4. Run the prompt-injection test (AI-04) and the finance and first-time-user walkthroughs (UX-01, UX-04).
5. Update the app, README (auto-generated) and storyline from measured results only.
