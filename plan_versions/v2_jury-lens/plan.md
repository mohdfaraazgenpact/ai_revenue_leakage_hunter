> **v2 change note**: adds the jury perspective (Section 0: scoring criteria, wow moments, Q&A, what loses, showcase format), the jury-test and value-calculator features on D9, a showcase-readiness D10, and the SME parallel track.

# 2-Week PoC Plan — AI Revenue Leakage Hunter
*"Recover Value Hidden in Contracts and Transactions"*

## Context
The attached workbook (`AI Revenue hunter.xlsx`) describes the idea. Companies lose money between signing a contract and collecting the cash. Negotiated prices, escalations, surcharges, minimum commitments and rebates don't make it onto invoices. McKinsey puts O2C leakage at 3–5% of EBITDA in one manufacturer and about 2% of spend in procurement. Deloitte names contract terms, billing errors and missed entitlements as sources.

The workbook proposes a 2–3 week PoC: a 2-person team (an AI engineer and an O2C SME), synthetic or anonymized data, and the existing Azure/Databricks/Python/LLM stack. It starts with one leakage type (contracted price vs. invoiced price).

This plan fits that into **10 working days**. The PoC has to prove one storyline end to end:

> The contract says what should happen → the transactions show what did happen → AI finds the gap → it calculates the money at risk → it shows the evidence → it recommends the recovery action.

**Update:** the PoC will be showcased against 9 other shortlisted ideas. Section 0 sets out the jury's view, and the build plan below includes the features needed to win: the live clause-edit test, the accuracy scorecard, and the commercial and pipeline story.

## 0. Jury Lens: What Wins Against the Other 9 Ideas

The jury is likely to be senior leaders: business unit heads, a CTO or AI lead, sales and transformation leaders, and possibly a CFO-type evaluator. They will see 10 polished demos. Most of them will be "a GenAI chatbot over documents." They will pick the idea that is **easiest to believe, easiest to sell, and biggest in $**.

### 0.1 Scoring criteria a jury typically applies (and how we win each)
| # | Jury criterion | What they want to see | How this PoC proves it |
|---|---|---|---|
| 1 | **Business value ($)** | A hard number, not "efficiency" | Show recovered $ on screen in the first 60 seconds. Use a value formula they can apply to any client: revenue × leakage rate × recovery rate. Every 1% of $1B = $10M. |
| 2 | **Real problem / client pull** | Proof that clients would pay for this today | Cite McKinsey (3–5% of EBITDA) and Deloitte. Name 2–3 target accounts or industries where O2C is complex (Hi-Tech, Manufacturing, CPG, Logistics, Life Sciences). Bring a quote or validation from 1–2 account leaders or an O2C delivery lead. |
| 3 | **Fit with our strengths** | "Why us, and not a software vendor?" | O2C and F&A operations are a core Genpact domain. Existing delivery teams, process know-how and client access mean it can be sold straight into the installed base as an add-on to existing F&A engagements. |
| 4 | **AI that is essential, not cosmetic** | "Could this be done without GenAI?" | Rules engines can't read 500 differently worded escalation clauses. GenAI turns unstructured contracts into machine-checkable terms. Show 3 different wordings of the same clause, all extracted correctly. |
| 5 | **Working PoC, not slides** | A live, end-to-end demo | Live run: contract in → $ leakage out → evidence → action. No mocked screens. |
| 6 | **Trust & accuracy** | "How do I know it's right?" | Measured precision and recall against a ground truth. Every $ comes from a deterministic calculation. Every finding cites its clause and invoice lines. A human approves before anything goes to a customer. |
| 7 | **Scalability / reusability** | One client or a platform? | Configurable leakage-rule library, industry-agnostic data model, one design reusable across clients and new leakage types (rebates, SLA credits, usage billing). |
| 8 | **Commercial model** | How the firm makes money | Diagnostic (fixed fee) → recovery (outcome-based, % of recovered $) → continuous revenue assurance (managed service). Self-funding for the client. |
| 9 | **Feasibility & time to value** | Low risk, fast to pilot | Built by 2 people in 2 weeks. A client pilot needs read-only extracts, not integration. First value in 6–8 weeks. |
| 10 | **Responsible AI & risk** | Data privacy, hallucination, customer relationship | Synthetic data, approved LLM endpoint, no automated customer contact, an audit trail, and the "LLM never computes $" principle. |

### 0.2 The "wow" moments to build into the demo
1. **The opening number**: "In this portfolio of 45 contracts, the Hunter found **$1.8M of unbilled revenue in 4 minutes**." Lead with money, then show how.
2. **The jury test (most memorable)**: hand a juror a contract and let them change one clause live (e.g. raise the escalation from 3% to 5%). Re-run and show the leakage $ change. This proves it's real and not scripted.
3. **The "rules can't do this" moment**: show the same escalation obligation written 3 different ways (one buried in an amendment). All three are caught.
4. **The evidence panel**: the clause highlighted on the contract page, side by side with the underbilled invoice lines. This is the moment a CFO says "I'd act on that."
5. **The closing loop**: the agent routes the finding to the owner and drafts the rebill or customer note, so the result is an action, not just an insight.
6. **The scorecard**: precision, recall and $ accuracy against ground truth on one slide. Most competing ideas will have no accuracy evidence at all.

### 0.3 Questions the jury will ask (prepare one-line answers)
| Likely question | Answer to prepare |
|---|---|
| "Isn't this just an ERP pricing control or a CLM tool?" | ERP validates the rules that someone configured. CLM tools store contracts. Neither reconciles **what the contract says** against **what was actually billed** across systems. That gap is where the leakage is. |
| "Recovery audit firms already do this." | They do it periodically, manually, and mainly on the spend side. This is continuous, AI-driven, and on the revenue side. |
| "Synthetic data. Will it work on real contracts?" | The ground truth makes accuracy measurable. Next step: a 6–8 week pilot on one client's anonymized data. Name the candidate client. |
| "What if it's wrong and we upset a customer?" | A human approves every finding. Evidence is attached. Nothing is sent automatically. Confidence thresholds apply. |
| "How big is the market or pipeline?" | Clients with complex B2B contracts × typical revenue × conservative 0.5–1% leakage. Show the top 5 target accounts. |
| "What do you need from us?" | A sponsor, one pilot client introduction, LLM and Databricks access, and 2 FTE for 8 weeks. Be specific. |
| "Why now?" | GenAI has made contract understanding cheap and accurate enough, and CFOs are under margin pressure. Recovered revenue is margin without new customers. |

### 0.4 What would lose (avoid these)
- Opening with architecture diagrams instead of $ and the business problem.
- A generic "AI revenue analytics" pitch. Stay sharp on **contract-to-cash leakage**.
- Claiming that "every client leaks 3–5%." Say the PoC **measures** the real rate.
- A demo that breaks or relies on pre-recorded screens. Keep a recorded backup video, but present live.
- No accuracy numbers, or a black box with no evidence.
- No answer to "who buys it and how do we charge."

### 0.5 Showcase format (about 10 minutes)
| Time | Segment |
|---|---|
| 0:00–1:00 | The hook: "$X of revenue is earned but never billed." One client-relatable story. |
| 1:00–2:00 | Problem and evidence (McKinsey, Deloitte). Why existing controls miss it. |
| 2:00–7:00 | **Live demo**: the opening number → drill-down evidence → jury clause test → agent action. |
| 7:00–8:00 | Accuracy scorecard and responsible AI. |
| 8:00–9:30 | Business case, commercial model, target accounts, pilot ask. |
| 9:30–10:00 | The ask and a one-line close: "We find money our clients have already earned." |

## 1. PoC Objective & Scope

**In scope (the core of the demo)**: contract → invoice leakage, with 3 leakage types:
1. **Price variance**: the invoiced unit price is below the contracted price. This includes **annual escalation/CPI uplifts never applied**, which is the main showcase for GenAI because the clause wording varies between contracts.
2. **Missed surcharges/fees**: fuel, expedite, or late-payment interest that the contract allows but that was never billed.
3. **Minimum-commitment (take-or-pay) shortfall**: volume fell below the committed minimum and the shortfall charge was never invoiced.

**Stretch (only if Day 7 is on track)**: discounts or rebates applied after they expired.

**Out of scope for the PoC** (these go on the scale-up roadmap): process mining, live ERP/CRM connectors, ML anomaly detection on collections, production security and SSO, and real client data unless it is formally approved.

**Data**: a synthetic but realistic dataset with known leakage **seeded into it**. This gives a ground-truth ledger, so detection accuracy and dollar accuracy can be measured objectively.
- About 40–50 contracts (PDF/DOCX), varied in wording, including amendments and side letters.
- About 20 customers, 50 SKUs, roughly 5k orders, roughly 6k invoice lines, and payments.
- About 8–10% of contracts get seeded leakage across the 3 types.

## 2. Solution Architecture (PoC grade)

```
Contracts (PDF) ──► [1] GenAI Term Extraction ──► Contract Term Store (effective-dated, with clause citations + confidence)
                                                          │
Orders / Invoices / Payments (CSV) ──► [2] Canonical Data Model ──┤
                                                          ▼
                                   [3] Reconciliation Engine (deterministic: expected vs. billed)
                                                          ▼
                                   [4] Scoring & Prioritization (value × confidence × recoverability)
                                                          ▼
                                   [5] AI Agent: classify → explain with evidence → route owner → recommend action / draft rebill note
                                                          ▼
                                   [6] Streamlit app: upload → findings dashboard → drill-down evidence → approve / reject
```

**Design principles**
- **The LLM extracts and explains. It never does the arithmetic.** All dollar amounts come from the deterministic reconciliation engine. This prevents hallucinated numbers and makes every result auditable.
- **Every finding is traceable** to the exact clause quote, page number, and invoice/order line IDs.
- **Structured outputs**: extraction uses a JSON schema (term type, value, unit, effective dates, conditions, clause text, page, confidence). Low-confidence extractions go to an SME review queue.
- **Stack**: Python, Databricks or local (pandas/SQL), enterprise LLM endpoint (Azure OpenAI or another approved model), and Streamlit for the UI.

**Proposed repo layout** (in the working directory):
`data/synthetic/`, `src/extraction/`, `src/model/`, `src/reconcile/`, `src/agent/`, `app/`, `eval/`, `docs/`

## 3. Day-by-Day Plan

### Week 1: Foundations, data and contract intelligence
| Day | Focus | Key activities | Output |
|---|---|---|---|
| **D1** | Mobilize & lock scope | Kickoff. Confirm the 3 leakage types, success criteria and demo storyline. Define the canonical data model (Customer, Contract, ContractTerm, SKU, PriceBook, Order, InvoiceLine, Payment). Set up the environment and LLM endpoint. | Scope note, data model, environment ready |
| **D2** | Synthetic data | SME drafts 8–10 contract templates in realistic legal language. LLM generates wording variants and amendments. Python generator creates orders, invoices and payments. A **leakage injector** writes a ground-truth ledger (type, customer, $ amount). | Dataset + ground-truth ledger |
| **D3** | Extraction v1 | Extraction schema and prompts (pricing, tiers, escalation, surcharges, minimum commitments, rebates, payment terms). Clause citations. SME hand-labels a **gold set of 10 contracts**. | Extraction pipeline v1, gold set |
| **D4** | Extraction tuning | Evaluate against the gold set (field-level accuracy). Iterate on prompts and chunking. Add confidence scoring and a low-confidence review queue. Handle amendments that override base terms. | Extraction ≥90% on key fields |
| **D5** | Data model & checkpoint | Load extracted terms into an effective-dated term store. Map contract ↔ customer ↔ SKU (fuzzy matching if names differ). **Week-1 demo** to the sponsor: contract in → structured terms with citations. | Term store, checkpoint sign-off |

### Week 2: Detection, AI agent, demo and business case
| Day | Focus | Key activities | Output |
|---|---|---|---|
| **D6** | Reconciliation engine | Calculate expected billing per line and per period from the terms. Compare against invoiced amounts. Apply rules for price variance (incl. escalation), missed surcharges and minimum-commitment shortfall. Calculate leakage $. | Findings table with $ per finding |
| **D7** | Scoring & evaluation | Prioritization score (value × extraction confidence × recoverability, including aging and the contractual claim window). Evaluation harness against the ground truth (precision, recall, $ accuracy). Tune false positives. Start the stretch type if ahead. | Evaluation report v1 |
| **D8** | AI agent | For each finding: classify the leakage type, explain it in business language with evidence (clause quote + invoice lines), route it to an owner (Billing, Pricing, Sales Ops, Collections), recommend an action, and draft a rebill or customer note. Guardrails: amounts are passed in from the engine and never generated. | Agent output per finding |
| **D9** | Demo app | Streamlit app with: upload/run, a KPI header (total leakage $, # findings, by type and customer), a ranked findings list, a drill-down with evidence side by side (clause highlighted on the page), and approve/reject with a reason. **"Jury test" mode**: edit a clause live, re-run, and see the $ change in under 60 seconds. **Value calculator**: enter any client's revenue to see the projected recovery. *Optional*: run on 3–5 anonymized real contracts if approved. | Working demo |
| **D10** | Showcase readiness | Harden the app. Record a backup video. Write the 10-minute pitch (Section 0.5) and a Q&A sheet (Section 0.3). Business case and commercial model. A list of 3–5 target accounts with validation from an account leader. Two full rehearsals with a mock jury. | Final demo, pitch deck, backup video |

## 4. Team & Roles (as per the workbook: 2 FTE)
- **AI / Data Engineer (lead builder)**: environment, extraction pipeline, data generator, reconciliation engine, agent, app, evaluation harness.
- **Finance / O2C SME**: leakage taxonomy, realistic contract language, gold-set labelling, rule validation, reviewing explanations ("would a billing manager act on this?"), business case, readout.
- **Part-time support**: a sponsor for the D5 and D10 checkpoints. An architect or security contact (about 2 hours) for the LLM endpoint and data-handling sign-off.

## 5. Prerequisites (before D1)
- Approved enterprise LLM endpoint and a Databricks/Python workspace.
- Confirmation that the PoC uses **synthetic data only**. Real contracts, if any, need explicit approval and anonymization.
- Ideally: 3–5 sample (redacted) real contracts so the synthetic language is realistic.

## 6. Success Criteria (agreed on D1)
| Dimension | Target |
|---|---|
| Term extraction accuracy (key fields vs. gold set) | ≥ 90% |
| Leakage detection recall (seeded cases found) | ≥ 90% |
| Detection precision (findings that are real) | ≥ 80% |
| $ quantification accuracy vs. ground truth | within ±5% |
| Explainability | 100% of findings cite a clause and transaction lines |
| Speed | Full portfolio analyzed in minutes vs. days of manual audit |
| Demo | End-to-end flow shown live in under 10 minutes |

## 7. Demo Script (D10)
1. Upload the contract pack and the transaction extract.
2. Show the extracted terms, for example *"3.5% annual price escalation from 1 Jan 2025, clause 7.2, p.4."*
3. Run the hunt. The dashboard shows *"$X leakage across N findings."*
4. Drill into the top finding: the escalation was never applied → 1,240 invoice lines underbilled → $412k. Show the clause and the lines side by side.
5. The agent explains, routes the finding to the Pricing team, and drafts a rebill note. The SME approves it.
6. Close with the evaluation scorecard and the extrapolated business case.

## 8. Key Risks & Mitigations
| Risk / pitfall | Mitigation |
|---|---|
| No access to real data | Synthetic data with seeded leakage. Measurable ground truth is a strength, not a weakness. |
| LLM hallucinates terms or amounts | Schema-constrained extraction, mandatory citations, gold-set evaluation, deterministic arithmetic |
| Synthetic data too "clean" to be credible | SME adds realistic mess: amendments, side letters, ambiguous clauses, mismatched SKU names, credit notes |
| Too many false positives erode trust | Precision target, confidence threshold, and context the engine must respect (e.g. approved one-off discounts) |
| Master-data mismatch (customer/SKU) | Simple mapping table plus fuzzy matching. Flag mismatches separately rather than calling them leakage. |
| Scope creep (process mining, ML, connectors) | Scope locked on D1. Extras go to the roadmap. |
| Confidentiality | No client data without approval. Approved enterprise LLM endpoint only. |

## 8a. Parallel Track for the SME (non-technical, runs alongside the build)
- **D2–D4**: speak with 2–3 account leaders or O2C delivery leads. Get a quote ("our client X loses money on unapplied escalations") and their interest in a pilot.
- **D5–D7**: size the opportunity across target accounts (revenue × conservative 0.5–1%), and draft the commercial model (diagnostic → outcome-based recovery → managed service).
- **D8–D10**: write the pitch storyline and Q&A sheet. Run a mock jury with 2–3 colleagues who play the skeptics.

## 9. Deliverables
1. A working demo app (Streamlit) and code repository.
2. The synthetic dataset, ground-truth ledger and gold-labelled contracts (reusable for future client demos).
3. An evaluation report (extraction accuracy, precision, recall, $ accuracy).
4. A business case template (client revenue × measured leakage rate × recovery rate).
5. A readout deck with the scale-up roadmap:
   - **Pilot (6–8 weeks)**: on a client's real data.
   - **Expansion**: process mining, ML anomaly detection, rebates, usage-based billing and SLA credits, ERP/CPQ connectors.
   - **Offering**: implementation, managed service, and an outcome-based (share of recovered value) commercial model.

## 10. Verification (how to know the PoC works)
- **Automated**: `eval/` runs extraction against the gold set and detection against the ground-truth ledger. It reports precision, recall and $ error for each leakage type, and is re-run after each tuning iteration (D4, D7, D10).
- **Human**: the SME reviews the top 20 findings for business validity and the quality of the explanations.
- **End to end**: a dry run of the demo script from a clean upload on D9, and the final rehearsal on D10.

## Next step after approval
Build the PoC plan into a stakeholder-ready output: a Genpact-branded deck or a Word document. Then start scaffolding the repo and synthetic data generator in this workspace.
