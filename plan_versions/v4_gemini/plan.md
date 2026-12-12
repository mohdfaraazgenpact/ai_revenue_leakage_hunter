> **v4 change note**: the LLM is now the free Google Gemini API, with a disk cache for responses and data-policy rules. Adds the plan-versioning section.

# AI Revenue Leakage Hunter: Jury-Winning 2-Week PoC Plan (1 builder + 2 mentors)

## Context
The idea (from `AI Revenue hunter.xlsx`) is shortlisted with 9 others and will be judged at a showcase. The team is **1 PoC builder** and **2 mentors**: Business/O2C and AI/Engineering. Constraints:
- local Python on a laptop;
- the LLM is the **free Google Gemini API** (Google AI Studio key);
- **synthetic data only**.

**Gemini usage rules**:
- Free-tier prompts may be used by Google to improve its products, so send **only synthetic data**, never client or confidential documents. Mentor 2 confirms this is acceptable under Genpact policy on D1.
- Free-tier rate limits apply, so every LLM response is **cached to disk**. This lets the demo run from cache if the network or the quota fails.

The MVP covers **one leakage type, done very well**: contracted price vs. invoiced price, including **missed annual price escalations**. Surcharges and minimum commitments are future enhancements.

A Day 1 slice already exists in `ai_revenue_leakage_hunter_poc/`. This plan builds on it to deliver a live demo that holds up in front of a jury:
- upload a contract;
- AI extracts the terms with clause citations;
- deterministic reconciliation against invoices;
- quantified leakage with evidence;
- a recommended recovery action, approved by a human.

---

## 0. Plan Versioning (first action after approval)
Create `AI Revenue Hunter/plan_versions/`, with one folder per plan version, each holding a copy of that version's plan:
- `v1_2-person-poc-plan/plan.md`: the original 2-week, 2-FTE plan with 3 leakage types.
- `v2_jury-lens/plan.md`: v1 plus the jury perspective (scoring criteria, wow moments, Q&A, showcase flow).
- `v3_1-builder-2-mentors/plan.md`: rewritten for 1 builder and 2 mentors, the single leakage type, the review of the existing `ai_revenue_leakage_hunter_poc`, and the file-level build plan.
- `v4_gemini/plan.md`: this version, with the free Gemini API as the LLM.

Each later revision adds a new `vN_<short-name>/plan.md` with a one-line change note at the top.

## 1. Jury Lens: What Makes This Idea Win Against the Other 9

### 1.1 What the jury will score, and the proof to put on screen
| Jury criterion | What they want | Proof in this PoC |
|---|---|---|
| **Business value ($)** | A hard number, not "efficiency" | The KPI header opens on the $ of unbilled revenue. A **value calculator** turns any client's revenue × leakage rate × recovery rate into $ (every 1% of $1B is $10M). |
| **Real, painful problem** | Clients would pay today | McKinsey (O2C leakage of 3–5% of EBITDA) and Deloitte references. A quote from 1–2 account or O2C leaders, sourced by Mentor 1. |
| **Why us** | Not just a software vendor play | O2C and F&A operations are core Genpact domains. It sells into the installed base as an add-on to existing F&A engagements. |
| **AI that is essential** | "Could rules do this?" | The same escalation obligation written **5+ different ways**, some buried in amendments. A regex baseline misses several; AI extraction gets them. Show the comparison side by side. |
| **It actually works** | Live, not slides | A live end-to-end run, plus the **jury clause-edit test** (a juror changes 3% to 5% and the $ updates). |
| **Trust** | "How do I know it's right?" | An **accuracy scorecard** against ground truth. The LLM never computes $. Every finding cites the clause quote and invoice lines. A human approves every action. |
| **Scalable / reusable** | Platform or one-off? | The same term schema and engine. New leakage types plug in as new rules (roadmap). The design is industry-agnostic. |
| **Commercial model** | How we make money | Diagnostic (fixed fee) → recovery (share of recovered $) → continuous revenue assurance (managed service). |
| **Feasibility** | Low risk to pilot | Built by 1 person in 2 weeks. A pilot needs only read-only extracts. First value in 6–8 weeks. |
| **Responsible AI** | Privacy and hallucination control | Synthetic data, approved endpoint only, verified citations, no automated customer contact, an audit log. |

**Position the narrow scope as a strength:** "We chose depth over breadth. One leakage type, measured, explainable and production-shaped. The other types plug into the same engine."

### 1.2 Wow moments to build in
1. **The opening number**: "Across this synthetic portfolio of ~30 contracts, the Hunter found **$X of unbilled revenue in under 2 minutes**."
2. **The price-over-time chart**: the contracted (escalated) price as a step line vs. the invoiced price as a flat line. The gap is the money. Instantly understood by a CFO.
3. **The evidence panel**: the clause quote with page number, next to the affected invoice lines and the $ calculation.
4. **The jury test**: a juror edits a clause → re-run → the $ changes live.
5. **AI vs. rules**: extraction accuracy of the regex baseline vs. AI on varied wording.
6. **The closing loop**: owner routing and a drafted rebilling review note, with Approve or Reject.
7. **The scorecard**: precision, recall, $ accuracy, and a **blind test** on contracts written by the mentor.

### 1.3 Q&A to prepare
| Question | One-line answer |
|---|---|
| "Isn't this an ERP pricing control or a CLM tool?" | ERP only enforces the prices someone loaded. CLM only stores contracts. Neither checks the signed contract against what was actually billed. |
| "Recovery audit firms do this." | They work periodically, manually and mostly on spend. This is continuous, AI-driven and revenue-side. |
| "It's synthetic. Will it work for real?" | Ground truth makes accuracy measurable, and the blind test shows generalization. Next step is a 6–8 week pilot with a named client. |
| "What if it's wrong?" | A human approves every finding. Evidence is attached. Nothing goes to the customer automatically. |
| "What do you need?" | A sponsor, one pilot client introduction, an LLM endpoint, and 8 weeks of the builder plus mentor time. |

### 1.4 Avoid
- Opening with architecture.
- Claiming "every client leaks X%". Say the PoC **measures** it.
- Mocked screens. Present live, with a recorded backup.
- Presenting the 100% precision/recall from the current toy data as evidence.

### 1.5 10-minute showcase flow
1 minute hook ($) → 1 minute problem and evidence → **5 minutes live demo** → 1 minute scorecard and responsible AI → 1.5 minutes business case, commercial model and ask → 0.5 minute close: *"We find money our clients have already earned."*

---

## 2. Current State (Day 1): Review Findings
The existing code works: generator, `reconcile.py` (Decimal arithmetic, anniversary logic, evidence refs), `evaluate.py`, and 2 tests. It's a solid base. Gaps to close for a jury-grade demo:

| Gap | Impact | Fix (day) |
|---|---|---|
| 5 contracts, 1 SKU each, 60 lines, $2,268 total | The number doesn't impress, and 100% P/R is trivial | Synthetic data v2 (D2) |
| Contract `.txt` files are one-liners with pre-tagged clause IDs | There is nothing for AI to "find", so the AI story is weak | Realistic multi-page PDF/DOCX contracts with boilerplate and varied wording (D2) |
| Terms are read from the generator's JSON, so extraction is skipped | The core GenAI capability is missing | Extraction layer emitting the same schema (D3–4) |
| Generator and reconciler each implement escalation logic, and the generator only handles 2025 | Risk of drift. Multi-year cases are untested. | Generator writes an explicit expected-price schedule as ground truth, independent of `reconcile.py`, over 24 months (D2) |
| No false-positive traps | Precision is untested | Seed approved discounts (side letter), credit notes and correctly applied escalations (D2) |
| Line-level output only | The jury needs findings, not 60 rows | Aggregate into findings by contract × SKU × issue (D6) |
| Clause selection by keyword match (`reconcile.py` ~L66–78) | Fragile | Use the clause IDs cited by the extractor (D5) |
| The test regenerates real data as a side effect | Data gets overwritten during tests | Use `tmp_path` fixtures (D7) |

---

## 3. Target Architecture (local, single orchestrated workflow)
```
data/contracts/*.pdf|docx ─► extract/ (loader → rule OR LLM extractor) ─► data/extracted/*.json  (schema-validated, citations, confidence)
                                                                              │
data/invoice_lines.csv, credit_notes.csv ─────────────────────────────────────┤
                                                                              ▼
                                      price_schedule.py (effective-dated expected price per contract × SKU)
                                                                              ▼
                                      reconcile.py (deterministic) ─► findings.py (aggregate, classify, prioritize)
                                                                              ▼
                                      explain.py (template + optional LLM wording, numeric guardrail, owner routing, rebill note)
                                                                              ▼
                                      app/streamlit_app.py      evaluate*.py ─► reports/evaluation.md
```
- **The LLM is pluggable**: `EXTRACTOR=rule|llm`. The rule extractor always works.
- **The LLM extractor uses Gemini** through the `google-genai` SDK:
  - `GEMINI_API_KEY` and `GEMINI_MODEL` are environment variables, with the current Flash model as the default.
  - Structured output uses `response_mime_type="application/json"` and a `response_schema` derived from the Pydantic models.
  - `temperature=0`.
  - Calls are retried with backoff on 429 (rate-limit) errors.
- **The provider sits behind a small interface** (`LLMClient.generate_json(prompt, schema)`). Swapping to Azure OpenAI or Claude for a client pilot changes only one file.
- **Response cache**: `data/llm_cache/<sha256(prompt+model)>.json`. Batch runs and demo replays hit the cache. Only the live jury test makes a fresh call (about 1 call).
- **Citation verification**: every extracted value must carry a verbatim quote, and the code checks that the quote exists in the document text. If not, the value goes to the review queue.
- **No multi-agent framework, process mining, ERP integration or ML anomaly model.**

### Files (in `ai_revenue_leakage_hunter_poc/`)
| File | Status | Purpose |
|---|---|---|
| `src/schema.py` | new | Pydantic `ContractTerms`, `PriceTerm`, `EscalationTerm` (fixed % or CPI with cap/floor), `Amendment`, and `Citation` (clause_id, page, quote), plus confidence |
| `src/generate_synthetic_data.py` | rewrite | ~30 contracts, 1–4 SKUs each, 24 months (2024–25), realistic volumes. 6–8 escalation wording variants and amendments. Renders PDF/DOCX. Writes `gold/` terms, `ground_truth.csv`, `expected_price_schedule.csv` and `credit_notes.csv`. |
| `src/extract/document_loader.py` | new | PDF/DOCX → page-numbered text (pdfplumber, python-docx) |
| `src/extract/rule_extractor.py` | new | Regex baseline. Also the "rules can't do this" comparison. |
| `src/llm/client.py` | new | `LLMClient` interface, `GeminiClient` (google-genai, JSON schema, retry/backoff), disk cache, `.env` loading |
| `src/extract/llm_extractor.py` | new | Prompt and schema for contract terms via `LLMClient`, quote verification, confidence, review queue |
| `.env.example` | new | `GEMINI_API_KEY=`, `GEMINI_MODEL=`, `EXTRACTOR=rule`. `.env` is git-ignored and never committed. |
| `src/extract/run_extraction.py` | new | Batch extraction → `data/extracted/` and `data/review_queue.csv` |
| `src/price_schedule.py` | new | Reuses and extends `expected_unit_price()` from `src/reconcile.py` for amendments, CPI caps and per-SKU prices |
| `src/reconcile.py` | modify | Read extracted terms. Handle multiple SKUs, credit notes and approved-discount exceptions. Cite clauses from extraction. |
| `src/findings.py` | new | Aggregate lines → findings (`MISSED_ESCALATION`, `PRICE_BELOW_CONTRACT`, `AMENDMENT_NOT_APPLIED`), $ total, line count, period, priority score |
| `src/explain.py` | new | Explanation, owner routing table, recommended action, rebilling review note. The LLM is only used for wording, and a numeric check falls back to the template. |
| `src/pipeline.py` | new | One `run(contract_dir, invoices) → results` call, used by the CLI and the app |
| `src/evaluate.py` | extend | Line-level and finding-level P/R, $ error %, per scenario → `reports/evaluation.md` |
| `src/evaluate_extraction.py` | new | Field-level accuracy against `gold/`, rule vs. LLM |
| `app/streamlit_app.py` | new | Overview KPIs, findings list, finding detail (chart + evidence), review, jury test, value calculator, scorecard |
| `tests/` | extend | Escalation edge cases (leap day, mid-month anniversary, CPI cap), credit netting, citation verification, schema validation |
| `requirements.txt` | modify | Add pydantic, pdfplumber, python-docx, fpdf2, plotly. Add google-genai and python-dotenv. |

---

## 4. 10-Day Plan
| Day | Builder | Mentor involvement | Exit check |
|---|---|---|---|
| **1** ✅ | Done: scope, schema, environment, first slice. **Also:** create the Gemini API key in Google AI Studio and make a smoke-test call. | Both sign off on scope and acceptance criteria. Mentor 2 confirms that using free Gemini with synthetic data is acceptable. | One Gemini JSON call works |
| **2** | Synthetic data v2: the contract generator with varied wording and amendments, PDF/DOCX rendering, seeded leakage and traps, an independent expected-price schedule, gold terms | Mentor 1 validates the contract scenarios and rules (rounding, anniversary, credits) | ~30 contracts. Leakage ≈ 1–2% of billed revenue. Gold set exists. |
| **3** | `schema.py`, `document_loader.py`, `rule_extractor.py`, `evaluate_extraction.py` | Mentor 2 reviews the schema and extraction approach | Baseline field accuracy measured |
| **4** | `llm/client.py` (Gemini + cache) and `llm_extractor.py` with quote verification and a review queue. Run on all contracts, then compare rule vs. Gemini. | Mentor 2 reviews prompts and citations | Gemini ≥ 90% on key fields. The cache is populated. |
| **5** | Extracted terms → `price_schedule.py`. Reconcile uses the extracted terms. **Checkpoint demo**: contract in → terms with citations. | Both mentors review | Rule vs. Gemini accuracy shown |
| **6** | `reconcile.py` upgrade (multi-SKU, credits, exceptions) and `findings.py` | Mentor 1 validates the $ calculations on 5 findings | Findings table |
| **7** | `evaluate.py` extension, scorecard report, test fixes and edge-case tests. Tune false positives. | Mentor 1 checks whether the findings are actionable | Recall ≥ 90%, precision ≥ 80%, $ within ±5% |
| **8** | `explain.py`: owner routing, rebilling note, numeric guardrail, review log | Mentor 2 reviews the guardrails | Every finding has an explanation and evidence |
| **9** | `pipeline.py` and the Streamlit app, including the jury test and the value calculator | Both review the demo | End-to-end run in under 10 minutes |
| **10** | **Blind test**: Mentor 1 writes 3 contracts in their own wording, run unchanged, results reported honestly. Fix defects, record the backup video, rehearse the 10-minute pitch. | Both run a mock jury | Pitch, demo and backup ready |

**Mentor 1 parallel track** (D2–D8): source the client or account-leader quote and pilot interest; size the opportunity for 3–5 target accounts; draft the commercial model; build the Q&A sheet.

**Blocker log**: `docs/blockers.md`, reviewed at the kickoff, mid-point (D5) and final (D10) mentor sessions.

---

## 5. Acceptance Criteria (targets, to be reported honestly)
- Extraction: ≥ 90% on key fields (customer, SKU, base price, escalation %, effective dates, clause reference) on the labelled set.
- Detection: ≥ 90% recall and ≥ 80% precision on seeded cases, including the traps.
- $: within ±5% of the seeded ground truth.
- Evidence: 100% of findings cite a verified clause quote and invoice-line IDs.
- Demo: from upload to an approved action in under 10 minutes.
- Disclaimer on screen: synthetic data, not real-world recovery.

## 6. Key Risks
| Risk | Mitigation |
|---|---|
| **Gemini free-tier rate limits or an outage during the demo** | Disk cache for all extractions and explanations, with backoff on 429. The demo runs from cache, and only the jury test makes a live call, with a cached fallback. |
| **Free-tier data terms** | Synthetic data only. Mentor 2 sign-off. For a client pilot, switch to an enterprise endpoint through the `LLMClient` interface. |
| Synthetic data too clean | Varied wording, amendments, side letters, credits, SKU naming noise. Mentor 1 writes the blind-test contracts. |
| Overfitting to the generator | Ground truth is computed independently of `reconcile.py`, plus the blind test |
| Solo-builder overload | Scope frozen. Cut order if late: CPI variant → DOCX (keep PDF) → LLM narrative polish (keep the template). |

## 7. Verification
```powershell
cd ai_revenue_leakage_hunter_poc
python -m venv .venv; .\.venv\Scripts\Activate.ps1; pip install -r requirements.txt
python -m src.generate_synthetic_data
copy .env.example .env                        # add GEMINI_API_KEY
python -m src.extract.run_extraction          # EXTRACTOR=rule (default) or llm (Gemini)
python -m src.evaluate_extraction
python -m src.pipeline                        # reconcile → findings → explanations
python -m src.evaluate                        # writes reports/evaluation.md
pytest -q
streamlit run app/streamlit_app.py            # demo dry run: upload → findings → jury test → approve
```
