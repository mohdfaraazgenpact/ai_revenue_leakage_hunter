# AI Revenue Leakage Hunter: 2-Week PoC Plan, v5 (Complete, LLM-enabled)

> **v5 change note**: full end-to-end plan, assuming an LLM (free Google Gemini API) is available from Day 1. Adds scope, assumptions, a risk register, complete success criteria with a fallback if each is missed, the development pipeline and the tech stack. It builds on v1–v4.

## Context
"AI Revenue Leakage Hunter: Recover Value Hidden in Contracts" is one of **10 shortlisted ideas** and will be judged at a showcase. The source idea is in `AI Revenue hunter.xlsx`.

The team is **1 PoC builder** and **2 mentors**: Mentor 1 for Business/O2C and Mentor 2 for AI/Engineering. Constraints:
- 10 working days;
- local Python on a Windows laptop;
- the **free Google Gemini API** as the LLM;
- **synthetic data only**.

A Day 1 slice already exists in `ai_revenue_leakage_hunter_poc/`: a synthetic generator, deterministic `reconcile.py`, `evaluate.py` and 2 tests.

**Goal**: a live, credible, measured demo of one leakage type done very well. The storyline:

> **Contract says → transactions show → AI finds the gap → $ quantified → evidence shown → recovery action approved by a human.**

---

## 0. Plan Versioning (first action after approval)
Create `AI Revenue Hunter/plan_versions/`, with each version in its own folder:
| Folder | Content |
|---|---|
| `v1_2-person-poc-plan/plan.md` | Original 2-FTE plan with 3 leakage types |
| `v2_jury-lens/plan.md` | v1 plus the jury perspective (criteria, wow moments, Q&A, showcase flow) |
| `v3_1-builder-2-mentors/plan.md` | 1 builder + 2 mentors, single leakage type, review of the existing code, file-level plan |
| `v4_gemini/plan.md` | v3 plus free Gemini as the LLM, caching, data-policy rules |
| `v5_complete-llm-plan/plan.md` | **This plan** |

Each later revision adds `vN_<short-name>/plan.md` with a one-line change note. A `plan_versions/README.md` indexes them.

---

## 1. Executive Summary
| Item | Decision |
|---|---|
| Problem | Contracted price increases and negotiated prices don't make it onto invoices. The revenue is earned but never billed. |
| MVP | Contracted price vs. invoiced price, including **missed annual escalations** and **amendment prices not applied** |
| AI role | Gemini **reads contracts** (terms, amendments, citations), **explains** findings and **drafts** the recovery note. Python **does all the arithmetic**. |
| Proof | Accuracy scorecard against seeded ground truth, a blind test on mentor-written contracts, and a live clause-edit test by a juror |
| Business hook | revenue × leakage rate × recovery rate. Every 1% of $1B = $10M. The PoC **measures** the rate rather than assuming it. |
| Commercial model | Diagnostic → outcome-based recovery → continuous revenue-assurance managed service |

---

## 2. Scope

### 2.1 In scope (MVP)
1. **Contract intelligence** with Gemini: extract the customer, SKU price table, currency, effective and end dates, escalation (fixed % or CPI-linked with cap/floor), escalation anniversary rule, amendments and side letters (which supersede what, and from when), and approved discounts. Every value has a **verbatim clause quote, clause ID, page and confidence**.
2. **Price schedule**: an effective-dated expected unit price per contract × SKU × date, computed deterministically from the extracted terms.
3. **Reconciliation**: invoice lines (and linked credit notes) vs. the expected price, giving underbilling $ per line. Overbilling is reported separately and never netted.
4. **Findings**: lines aggregated into findings by contract × SKU × root cause:
   - `MISSED_ESCALATION`
   - `PARTIAL_ESCALATION` (applied in year 1, missed in year 2)
   - `AMENDMENT_NOT_APPLIED`
   - `PRICE_BELOW_CONTRACT`

   Each finding gets a priority score.
5. **Explain and act**: a Gemini explanation with evidence, a suggested owner, a recommended action, and a draft rebilling review note. **A human approves or rejects every action**, and the decision is logged.
6. **Streamlit demo app**: the KPI overview, findings, evidence drill-down with a price-over-time chart, the review workflow, **jury clause-edit test**, **AI vs. rules** comparison, value calculator and accuracy scorecard.
7. **Evaluation**: extraction accuracy, detection precision and recall, $ accuracy, and a blind test.

### 2.2 Stretch (only if the D7 gate passes)
- **"Ask the Hunter"**: natural-language questions over the findings using Gemini **function calling** against predefined query functions (by customer, type or period). Gemini never computes $; numbers come from the function results.
- Expired-discount detection (the discount stays applied after its end date).

### 2.3 Out of scope (on the roadmap)
- Surcharges/fees and minimum-commitment shortfalls.
- Rebates, usage billing and SLA credits.
- Process mining, ML anomaly models, multi-agent frameworks.
- ERP/CRM/CPQ connectors, SSO, cloud deployment.
- Real client data, multi-currency FX, tax.

---

## 3. Assumptions
| # | Assumption | If wrong |
|---|---|---|
| A1 | The free Gemini API key works from the laptop and network (no proxy block) | Test on D1. Fallback: tethered network, or a mentor's machine for live calls. The cache covers the demo. |
| A2 | Free-tier rate limits are enough for ~30–40 contracts per run when cached | Batch with backoff. Compute once and cache. Shorten prompts by sending only the relevant sections. |
| A3 | Using free Gemini with **synthetic data only** is acceptable under Genpact policy | Mentor 2 confirms on D1. If not, switch to an approved endpoint through the `LLMClient` interface. |
| A4 | Python 3.10+ (3.12 is present) and pip install are allowed on the laptop | Otherwise use a mentor-provided environment |
| A5 | Invoice quantities are correct. Leakage is price-only. | Quantity and volume issues stay out of scope. |
| A6 | Single currency (USD). Prices are rounded half-up to 2 decimal places. Escalation compounds on each anniversary. | Mentor 1 validates on D2. Rules are configurable in `price_schedule.py`. |
| A7 | Credit notes reference the original invoice line | The generator guarantees this. In a real pilot, matching heuristics would be needed. |
| A8 | Mentors provide about 3–4 hours per week each (kickoff, D5, D9/D10, plus ad hoc) | The builder keeps a blocker log so mentor time goes to decisions |
| A9 | The showcase venue allows a laptop with internet. A recorded backup is allowed. | The demo runs fully offline from cache. |

---

## 4. End-to-End Solution Flow
```
 ┌──────────── Synthetic data factory (D2) ────────────┐
 │ term specs → Gemini paraphrases clause wording →     │
 │ value-preservation check → PDF/DOCX contracts        │
 │ + invoices, credit notes, ground truth, gold terms   │
 └──────────────────────────────────────────────────────┘
                        │
 [1] Ingest      document_loader: PDF/DOCX → page-tagged text, clause segmentation
 [2] Extract     Gemini (structured JSON schema) ─┬─► citation verifier (quote must exist on that page)
                 rule_extractor (baseline)  ──────┘    low confidence / unverified → review queue
 [3] Resolve     amendments and side letters → final effective-dated term set (Gemini proposes, code validates dates)
 [4] Schedule    price_schedule.py → expected unit price per contract × SKU × date   (deterministic)
 [5] Reconcile   invoice lines + credit notes vs. schedule → line-level under/over-billing $   (deterministic)
 [6] Findings    aggregate → classify root cause (rule-based) → priority score
 [7] Explain     Gemini: narrative + owner + action + rebill note; numbers injected, numeric guardrail
 [8] Review      human approve/reject + reason → audit log
 [9] Present     Streamlit app; evaluation scorecard; value calculator
```
**Core principle**: *the LLM reads and writes language, and code does the math.* Every $ figure traces to code, a clause quote and invoice-line IDs.

---

## 5. Tech Stack
| Layer | Choice | Why |
|---|---|---|
| Language/runtime | Python 3.12, venv | Already on the laptop |
| LLM | **Google Gemini API (free tier)** via the `google-genai` SDK. Model from `GEMINI_MODEL` (default: the current Flash model, e.g. `gemini-2.5-flash`). Optionally the Pro model for the blind test only. | Free, fast, native JSON-schema output and function calling |
| LLM settings | `temperature=0`, `response_mime_type="application/json"`, `response_schema` from Pydantic, retry with exponential backoff on 429 and 5xx errors | Repeatable, schema-safe |
| LLM abstraction | `LLMClient.generate_json(prompt, schema)` interface. `GeminiClient` is the only implementation. | Switching to an enterprise model for a pilot changes one file |
| LLM cache | Disk JSON cache keyed by sha256(model + prompt_version + input) | Rate limits, repeatability, offline demo |
| Prompts | Versioned files in `prompts/` (`extract_terms.v1.md`, `explain_finding.v1.md`, `paraphrase_clause.v1.md`) | Traceable prompt changes |
| Data validation | Pydantic v2 | Single schema for gold, rule and LLM outputs |
| Documents | `fpdf2` (generate PDFs), `python-docx` (DOCX), `pdfplumber` (read PDFs) | Pure Python, no system dependencies |
| Data/maths | pandas, `decimal.Decimal` | Exact money arithmetic |
| UI | Streamlit and Plotly | Fastest path to a polished, interactive demo |
| Quality | pytest, ruff (lint and format), pre-commit | Lightweight, one-person-friendly |
| Config/secrets | python-dotenv, `.env` (git-ignored), `.env.example` | The key never goes into code |
| Version control | Local git, with optional push to an internal or private remote approved by Mentor 2 | History and checkpoints |
| Task runner | `scripts/tasks.ps1` (setup, generate, extract, run, eval, test, app, all) | One-command reproducibility on Windows |

---

## 6. Data Design (synthetic)
- **Portfolio**: about 30 contracts across 3 "industries" (Manufacturing, Hi-Tech, Logistics), 1–4 SKUs each, 24 months of invoices (2024–2025) at realistic volumes. That gives about 3–5k invoice lines, roughly $50–100M billed, with seeded leakage at about 1–2%. All synthetic, and labelled as such on screen.
- **Contract realism**: 3–6 page PDFs or DOCX files with boilerplate (definitions, liability, termination), pricing schedules as tables, and escalation clauses written in **6–8 wording variants**. Gemini paraphrases clauses from a template, and code checks that every number and date is preserved. Some contracts have an amendment or side letter that changes the price or adds an approved discount.
- **Seeded scenarios**:
  - Leakage (positives): missed escalation; partial escalation; amendment not applied; price below contract.
  - Traps (must **not** be flagged): escalation correctly applied; approved one-off discount in a side letter; credit note that restores the correct price; contract with no escalation; overbilling (reported separately).
- **Ground truth** (computed independently of `reconcile.py`): an explicit `expected_price_schedule.csv`, line-level `ground_truth.csv` with the scenario and $, and `gold/<contract>.json` holding the true terms (extraction gold for free). Mentor 1 hand-checks 10 of these.
- **Blind set (D10)**: 3–5 contracts written by Mentor 1 in their own words, never seen during development.

---

## 7. LLM Design
| Use | Input | Output | Guardrail |
|---|---|---|---|
| Paraphrase clauses (data factory) | Clause template and values | Varied legal wording | Regex check that all numbers and dates are preserved, otherwise regenerate |
| **Term extraction** | Page-tagged contract text, segmented by clause | `ContractTerms` JSON with a citation (clause_id, page, quote) and confidence per field | Schema validation. **Quote must be found verbatim on the cited page.** Dates and %s must parse. Low confidence or a failed check sends the field to the review queue. |
| Amendment resolution | Base terms plus amendment text | Superseded fields with effective dates | Code checks date ordering and conflicts. Ambiguous cases are flagged, not guessed. |
| Explanation and rebill note | A finding object (all numbers precomputed) and the clause quotes | Narrative, owner, action, draft note | **Numeric guardrail**: every number in the output must match a number in the finding, otherwise fall back to a deterministic template. No customer-facing send. |
| (Stretch) Ask the Hunter | User question | A function call to predefined pandas queries, then a summary | Numbers come only from the function results |

Prompt engineering:
- few-shot examples from 2 gold contracts;
- the instruction "if not stated, return null; never infer";
- the prompt version is stored with every output.

---

## 8. Development Pipeline
**Repository layout** (`ai_revenue_leakage_hunter_poc/`):
```
src/  schema.py  price_schedule.py  reconcile.py  findings.py  explain.py  pipeline.py
      generate_synthetic_data.py  evaluate.py  evaluate_extraction.py
      llm/client.py  extract/{document_loader,rule_extractor,llm_extractor,amendments,run_extraction}.py
prompts/  app/streamlit_app.py  tests/  scripts/tasks.ps1  reports/  docs/{blockers.md,decisions.md}
data/{contracts,gold,extracted,llm_cache,blind}/  .env.example  requirements.txt  .pre-commit-config.yaml
```
**Workflow**
1. `git init` on D1 (the project isn't a repo yet). Use short-lived feature branches merged daily to `main`. Commit at least daily.
2. **Pre-commit**: ruff lint and format, and a block on `.env` and any `*key*` files.
3. **Test pyramid**:
   - unit tests (escalation maths: anniversaries, leap day, CPI cap/floor, compounding, rounding; credit netting; citation verifier; numeric guardrail);
   - contract tests (every extractor emits a valid `ContractTerms`);
   - an end-to-end test (the pipeline on a 3-contract fixture using cached LLM responses, so tests never call the network).
4. **Evaluation gate**: `python -m src.evaluate --check` fails if metrics fall below the thresholds in Section 10. Run it after every change to extraction or the engine.
5. **Daily build**: `scripts/tasks.ps1 all` runs generate → extract → pipeline → evaluate → test, and writes `reports/evaluation.md` with a timestamp and prompt version.
6. **Checkpoint tags**: `v0.1-d1-slice`, `v0.5-d5-extraction`, `v0.8-d8-engine-complete`, `v0.9-d9-demo`, `v1.0-showcase`. The demo always runs from a tag.
7. **Decision and blocker logs**: `docs/decisions.md` (for example "LLM never computes $") and `docs/blockers.md`, reviewed with the mentors.

---

## 9. 10-Day Plan
| Day | Builder deliverables | Mentor involvement | Gate / exit check |
|---|---|---|---|
| **1** ✅+ | Day 1 slice exists. **Add**: git init, pre-commit, `.env`, Gemini key and smoke-test JSON call, `llm/client.py` with cache, `schema.py`, plan-version folders | Kickoff: both mentors lock scope, assumptions and success criteria. Mentor 2 confirms the Gemini data policy. | A Gemini call returns schema-valid JSON |
| **2** | Data factory: term specs, Gemini paraphrasing, PDF/DOCX render, invoices, credits, traps, independent ground truth, gold terms | Mentor 1 validates the scenarios and pricing rules (rounding, anniversary, credits) | ~30 contracts. Ground-truth totals reviewed. |
| **3** | `document_loader`, clause segmentation, `rule_extractor` baseline, `evaluate_extraction` | Mentor 2 reviews the schema and approach | Baseline accuracy measured |
| **4** | `llm_extractor` (prompt v1, few-shot, citation verifier, confidence, review queue), `amendments.py`. Iterate the prompt to v2/v3. | Mentor 2 reviews prompts and the verifier | Gemini ≥ 90% on key fields. AI vs. rules gap shown. |
| **5** | `price_schedule.py` from extracted terms. `reconcile.py` refactor (multi-SKU, extracted citations). **Checkpoint demo** (CLI or notebook). Tag v0.5. | **Mid-point review** with both mentors | Go/no-go on stretch items |
| **6** | Credit notes and approved-discount exceptions. `findings.py` (aggregation, root-cause classification, priority = $ × confidence × recoverability, where recoverability = invoice age within the claim window) | Mentor 1 recalculates 5 findings by hand | Findings match the hand calculation |
| **7** | `evaluate.py` extension (line and finding P/R, $ error, per scenario, traps) and the eval gate. Edge-case tests. False-positive tuning. | Mentor 1: "would a billing manager act on this?" on the top 10 | **Gate**: thresholds met. Stretch allowed only if met. |
| **8** | `explain.py` (Gemini narrative, owner routing table, action, rebill note, numeric guardrail, template fallback), review log, `pipeline.py` CLI. Tag v0.8. | Mentor 2 reviews the guardrails and fallback | 100% of findings have verified evidence and an explanation |
| **9** | Streamlit app: overview, findings, detail (price chart and evidence), review, **jury test**, **AI vs. rules**, value calculator, scorecard. Offline cache mode. Tag v0.9. | Both mentors do a demo walkthrough | End-to-end run in under 10 minutes, offline-capable |
| **10** | **Blind test** on Mentor 1's contracts (reported honestly), defect fixes, backup video, pitch deck, Q&A sheet, 2 rehearsals. Tag v1.0. | **Mock jury** with both mentors plus 1–2 skeptics | Showcase-ready |

**Cut order if behind**: Ask the Hunter → expired discount → CPI variant → DOCX (keep PDF) → Gemini narrative (keep the template). **Never cut**: citations, the eval scorecard, human approval, the jury test.

**Mentor 1 parallel track (D2–D9)**:
- an account or O2C leader quote and pilot interest;
- opportunity sizing for 3–5 target accounts;
- the commercial model;
- the Q&A sheet;
- the blind-test contracts.

---

## 10. Success Criteria (agreed on D1, reported honestly)
| Category | Metric | Target | If missed |
|---|---|---|---|
| Extraction | Key-field accuracy (customer, SKU, base price, escalation %/type, dates, amendment effect) vs. gold | ≥ 90% (Gemini) | Show it per field. Route weak fields to the review queue. Present the human-in-the-loop design. |
| Citations | Extracted values with a verified verbatim quote | 100% (unverified → review queue) | Never show an unverified value as a finding |
| Detection | Recall on seeded leakage lines and findings | ≥ 90% | Show the missed cases and their root cause |
| Detection | Precision, including traps | ≥ 80% (target 95% on traps) | Raise the confidence threshold. Show the trade-off. |
| $ accuracy | Total detected $ vs. seeded $ | within ±5% | Report the variance and its cause |
| Generalization | Blind-test findings correct | ≥ 4 of 5 contracts | Present honestly as "next pilot hardening" |
| Explainability | Findings with clause quote + page + invoice lines + calculation | 100% | Blocking. Must fix. |
| Guardrails | LLM outputs with unmatched numbers that reach the UI | 0 | Blocking. Template fallback. |
| Performance | Full portfolio run (cached) / jury test (live) | < 2 min / < 60 s | Pre-compute. Cache-only demo. |
| Demo reliability | Rehearsals completed without failure (offline mode) | 2 of 2 | Backup video |
| Business | Value calculator, commercial model, 3–5 target accounts, ≥ 1 leader quote | All present | Use sized market assumptions |
| Quality | Tests pass. Eval gate passes on the `v1.0` tag. | 100% | No tag, no showcase build |

---

## 11. Risk Register
| # | Risk | L | I | Mitigation | Owner | Trigger |
|---|---|---|---|---|---|---|
| R1 | Gemini free-tier rate limits or an outage | M | H | Cache everything. Backoff. Offline demo mode. Live call only for the jury test, with a cached fallback. | Builder | 429s during D4 batch |
| R2 | Free-tier data terms or policy concerns | M | H | Synthetic only. Mentor 2 sign-off on D1. `LLMClient` swap path. | Mentor 2 | D1 review |
| R3 | Corporate network blocks the Gemini API | L–M | H | D1 smoke test. Hotspot fallback. Cache. | Builder | D1 |
| R4 | Extraction below 90% on varied wording | M | H | Clause segmentation, few-shot examples, prompt iteration, Pro model for hard cases, review queue | Builder / Mentor 2 | D4 eval |
| R5 | Hallucinated values or numbers | M | H | Quote verification, numeric guardrail, deterministic maths, null-if-absent rule | Builder | Any failed verification |
| R6 | Synthetic data too clean, so results look trivial | H | M | Paraphrased wording, amendments, traps, blind test, honest disclaimers | Mentor 1 | D2 review |
| R7 | Overfitting to the generator | M | M | Independent ground truth and blind-test contracts | Mentor 1 | D10 |
| R8 | Solo builder overloaded or slipping | M | H | Frozen scope, cut order, daily build, D5 and D7 gates | Builder | Behind at D5 |
| R9 | Escalation-rule ambiguity (anniversary date, compounding, rounding) | M | M | Mentor 1 decisions logged in `decisions.md`, plus unit tests | Mentor 1 | D2 |
| R10 | Demo failure on the day | L | H | Run from a tag, offline cache, backup video, 2 rehearsals | Builder | D10 |
| R11 | Jury sees it as "just rules" or a CLM tool | M | H | AI vs. rules view, wording variants, Q&A prep | Both mentors | Mock jury |
| R12 | API key leaked | L | M | `.env`, pre-commit block, key rotation | Builder | — |

---

## 12. Jury Lens (what wins against the other 9)
| Criterion | Proof on screen |
|---|---|
| Business value | Opening $ number, value calculator ($1B × 1% = $10M), commercial model |
| Real problem | McKinsey (3–5% of EBITDA) and Deloitte references, plus an account or O2C leader quote |
| Why us | O2C and F&A delivery strength. Sells into the installed base as an add-on. |
| AI is essential | **AI vs. rules**: 6–8 wordings and amendments. Rules miss them, Gemini catches them. |
| It works | Live run plus the **jury clause-edit test** (a juror changes 3% to 5% and the $ updates) |
| Trust | Scorecard, blind test, verified citations, "LLM never does the maths", human approval |
| Scalable | Same schema and engine. New leakage types are new rules. Model-agnostic `LLMClient`. |
| Feasible | 1 builder, 2 weeks. A pilot needs only read-only extracts. |

**Wow moments**:
1. the opening $;
2. the price-over-time step chart, where the gap is the money;
3. the clause-quote evidence panel;
4. the jury edit test;
5. AI vs. rules;
6. the approve → rebill note loop;
7. the scorecard and blind test.

**10-minute flow**: hook (1 minute) → problem and evidence (1) → live demo (5) → scorecard and responsible AI (1) → business case and ask (1.5) → close (0.5): *"We find money our clients have already earned."*

**Avoid**:
- opening with architecture;
- claiming a fixed leakage % for every client;
- mocked screens;
- presenting synthetic results as real recovery.

**Q&A prep**:
- "ERP or CLM already does this?" Those systems check against prices someone configured. Nothing checks the signed contract against what was actually billed.
- "Recovery audit firms?" They work periodically, manually and on the spend side. This is continuous, AI-driven and revenue-side.
- "Synthetic?" Measured ground truth and a blind test. Next step is a 6–8 week pilot.
- "Wrong findings?" A human approves every one, and evidence is attached.
- "What do you need?" A sponsor, a pilot client, an enterprise LLM endpoint, and 8 weeks.

---

## 13. Deliverables
1. Working app and repo (tagged `v1.0-showcase`), runnable with `scripts/tasks.ps1 all`.
2. A reusable synthetic contract factory, ground truth, gold terms and the blind set.
3. `reports/evaluation.md`: the extraction, detection, $ and blind-test scorecard.
4. Pitch deck (Genpact-branded), Q&A sheet, backup demo video.
5. Business case and commercial model.
6. Pilot proposal and roadmap:
   - **Pilot (6–8 weeks)**: one client's anonymized data on an enterprise LLM endpoint.
   - **Expansion**: surcharges, minimum commitments, rebates, SLA credits; process mining and ERP connectors.
   - **Offering**: diagnostic, then outcome-based recovery, then a managed service.

## 14. Existing Code: Reuse and Changes
- **Reuse**: `expected_unit_price()` and `money()` in `src/reconcile.py` (move to `price_schedule.py` and extend), the evidence-reference pattern, and the `evaluate.py` merge logic.
- **Fix**:
  - the generator's 2025-only escalation logic → independent multi-year schedule;
  - keyword-based clause selection (`reconcile.py` ~L66–78) → extracted citations;
  - `tests/test_reconcile.py` overwriting real data → `tmp_path` fixtures;
  - add pydantic, google-genai, python-dotenv, pdfplumber, python-docx, fpdf2, plotly and ruff to `requirements.txt`.

## 15. Verification
```powershell
cd ai_revenue_leakage_hunter_poc
.\scripts\tasks.ps1 setup        # venv + requirements + pre-commit
copy .env.example .env           # set GEMINI_API_KEY, GEMINI_MODEL
.\scripts\tasks.ps1 all          # generate → extract (rule + Gemini) → pipeline → evaluate --check → pytest
.\scripts\tasks.ps1 app          # streamlit run app/streamlit_app.py
```
- `reports/evaluation.md` meets the Section 10 thresholds, and `evaluate --check` exits 0.
- `pytest -q` passes offline (cached LLM fixtures).
- Manual demo dry run of the 10-minute flow, including the jury edit test, with the network on and then off.
