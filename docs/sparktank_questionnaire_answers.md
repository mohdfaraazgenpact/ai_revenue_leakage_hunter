# Spark Tank 2026 — Judging Assessment Questionnaire: answers

AI Revenue Leakage Hunter. Answers as of 15 Dec 2026.

**How to read the tags**
- **[Built]**: what the prototype does today, checked in the code, the run outputs or the test suite.
- **[Proposed]**: a plan or position that has not been tested with Finance or with real data.
- **[Builder to confirm]**: only the builder can answer; text in brackets is a hint from the project record.

All data is synthetic. No figure below is a measured client result or recovered cash.

---

## 1. Business problem and opportunity

**1. What specific business problem motivated you to develop AI Revenue Leakage Hunter?**
Answer: Pricing entitlement sits in contracts: base prices, annual escalations, and amendments signed months later, sometimes as wording on page 4 of a PDF. Billing runs from a price master. When the two drift apart, no alert fires, customers rarely report being underbilled, and the gap repeats on every invoice and compounds with every escalation. Finding it today means reading contracts line by line against invoices, which doesn't scale.

**2. Have you personally observed this problem in a client engagement, Finance operation or O2C process?**
Answer: No. I have not personally observed or validated a specific contract-to-invoice leakage incident in a client engagement, so I don't claim first-hand evidence.

The problem hypothesis comes from the wider challenges of enterprise Finance and O2C: interpreting contracts, managing prices and amendments, invoice accuracy, and revenue assurance. In these areas, discrepancies are hard to find consistently through manual reviews and fragmented systems.

I explored the problem by building a working prototype on synthetic contracts and invoice data. It shows how AI-assisted contract interpretation, evidence-backed extraction, deterministic calculation and Finance review could identify potential underbilling.

The next critical step is to validate the problem, the workflow and the measurable business value with Finance and O2C stakeholders, using authorised real data.

**3. Who experiences this problem most directly: CFO, Finance Controller, O2C Head, Billing Operations or Revenue Assurance?**
Answer: Contract administration owns the price master, and billing operations raise the invoices. Revenue assurance and the Finance controller own the loss. The O2C head and the CFO see it only as lower revenue and cash. In the prototype, findings are routed to an owner; in the demo case it is Contract Administration.

**4. How are organisations currently identifying contract-to-invoice discrepancies?**
Answer: [Proposed, not researched with clients] Periodic manual or sample-based audits, recovery-audit or contract-compliance reviews, and checks that rely on the structured price master, which is the very data that has drifted from the contract. Questions D1–D5 for the Finance One and AP Suite owners, about what is already automated, are still open.

**5. What makes existing approaches insufficient?**
Answer: [Proposed hypothesis, to be validated] Manual review is sample-based and slow. Checks against the price master can't catch a price master that is itself wrong. Clause wording varies: relative dates ("first anniversary of the Effective Date"), rates written only in words, and amendments in separate documents. The team deliberately doesn't claim that existing platforms lack this capability until D1–D5 are answered.

**6. How frequently do you believe these discrepancies occur, and what evidence supports that belief?**
Answer: The 1% figure is a planning assumption, deliberately below published figures:
- MGI Research (Dec 2025): leakage is "at least three to five percent" of revenue across the whole monetisation process. No sample size is published.
- WorldCC (Aug 2025): almost 9% of annual revenue is lost through poor contract management.
- WorldCC with Deloitte (2023, 1,200+ organisations): 8.6% value erosion on contract value.

Each source measures something broader than contract-price leakage, which is why the plan uses 1%. There is no client measurement yet.

**7. Is the solution applicable only to large enterprises or also to mid-sized organisations?**
Answer: [Proposed] It fits wherever contracts are negotiated individually, with custom prices, escalations or amendments, and billing runs from a separate price master. Value grows with the number of contracts and amendments, so large enterprises come first. Mid-sized firms with B2B contract billing could use it, but that hasn't been tested.

---

## 2. Innovation and differentiation

**8. What is the most innovative aspect of your solution?**
Answer: Evidence-grounded entitlement. Every finding links one contract clause (quoted verbatim, with its page) to the affected invoice lines and a deterministic calculation. The AI reads the contract, Python calculates the money, and Finance decides. "The AI never does the money."

**9. Why is AI necessary? Why would conventional Python rules, OCR or traditional automation not be sufficient?**
Answer: Measured on the same 30 synthetic contracts (development set, not blind):

| Extractor | Key-field accuracy | Contracts fully correct | Leakage lines found | False overbilling |
|---|---|---|---|---|
| Rules (regex) | 94.1% | 21 of 30 | 222 of 311 (71.4%) | $139,908 |
| AI (Claude) | 100% | 30 of 30 | 311 of 311 | $0 |

OCR only turns the page into text; it doesn't interpret clauses.

**10. What can your AI extraction approach identify that your rules-based baseline misses?**
Answer: [Built] Escalation clauses with:
- relative start dates ("Commencing on the first anniversary of the Effective Date…")
- rates written only in words ("…increase at the start of each subsequent Contract Year by three percent")
- CPI escalation tied to anniversaries rather than a stated date.

The rules got 0 of 9 contracts right across those three wordings; the AI got all 9. Where the rules can't resolve a date they send the contract to review. Three misread rates still produced false overbilling.

**11. How is your solution different from SAP, Oracle, HighRadius, Esker, or other O2C and revenue assurance platforms?**
Answer: [Proposed; not validated with vendors or platform owners] It is positioned as a contract-to-cash bridge that complements these platforms, not a replacement. Those platforms run billing, receivables and collections on structured data. This tool works upstream, checking that structured price data against the signed contract text, with clause-level evidence. Whether those products already cover this hasn't been verified, so the pitch makes no comparative claim.

**12. Is your innovation primarily contract intelligence, financial reconciliation, exception management or the complete combination?**
Answer: The combination. No single part is new on its own. What is distinctive is the chain from clause to calculation to invoice line to Finance decision, held together by evidence checks and an audit trail.

**13. What would prevent an existing enterprise software vendor from building the same capability?**
Answer: Honestly, very little technically. A defensible advantage would come from Genpact's O2C delivery position (access to client contracts and billing processes), a library of clause patterns and rules validated in real pilots, and the evaluation method (blind tests, release gates). None of these exists yet beyond the prototype.

**14. Is there a possibility of extending the solution to other forms of revenue leakage?**
Answer: [Proposed] Yes: surcharges and fees, minimum-commitment shortfalls, volume rebates and tiers, unbilled services, and the procurement-side mirror (supplier overbilling against contract, for AP). The first plan (v1) scoped surcharges and minimum commitments; they were cut to make one leakage type reliable.

---

## 3. AI and technical architecture

**15. Which LLM and model version are used in the current demonstration?**
Answer: Claude Sonnet 5.5 (`claude-sonnet-5-5`), called through Claude Code in headless mode (`claude -p`) on the builder's licence. Prompt `extract_terms.v2`. The recorded demo replays cached AI responses (offline mode), so the run can be reproduced.

**16. Why did you choose Claude rather than Gemini or another model?**
Answer: The plan started on the free Gemini API, which was blocked: there was no API key and no policy approval for its use. Claude was available on an existing licence with no key needed. Gemini remains a switchable option (`LLM_PROVIDER`), and the code sits behind a model-neutral interface. Open item B-001: the mentor still has to confirm that scripted use of the licence is permitted.

**17. What exactly does the LLM extract from contracts?**
Answer:
- customer, contract dates and term
- unit price per SKU
- escalation: type (fixed or CPI), rate, floor and cap, first date, compounding or simple
- amendments: SKU, new price and effective date
- approved discounts or side letters

Each item comes with a verbatim quote, its clause, its page and a confidence score, as schema-constrained JSON. A second prompt writes the plain-language explanation and the draft rebilling note.

**18. How do you validate that extracted values are supported by the original contract text?**
Answer: [Built] Every quote must appear verbatim in the document, and every extracted value must appear inside its quote. Anything that fails either check, or has low confidence, goes to the human review queue and is not priced. On the development set, all 106 quotes were verified.

**19. How do you handle ambiguous contractual clauses?**
Answer: [Built] An unresolved date or rate raises an error instead of being skipped. The line is marked TERMS_NOT_DETERMINABLE, goes to review, and is never counted as a match or as leakage. Some business rules are still open with the mentors, such as escalation rounding and the default when a contract doesn't say whether escalation compounds (B-003).

**20. How are calculations protected from LLM hallucinations?**
Answer: [Built] The LLM never calculates. A deterministic Python price schedule, using Decimal arithmetic, calculates every amount. The explanation step has a numeric guardrail: if the narrative contains any number not found in the finding's facts, it is replaced by a template. That guardrail is strict: in the first run it rejected 8 of 24 narratives because of step numbers and page references, not wrong amounts (B-010).

**21. What happens when the AI extraction is incorrect?**
Answer: If a quote or value fails verification, the contract goes to review. If a wrong value somehow passes verification, the finding still shows the clause, the calculation and the invoice lines, so the Finance reviewer can reject it. Nothing is acted on without a human decision. In production, a reviewer's correction would also be logged and fed into evaluation.

**22. How do you handle prompt injection or malicious instructions embedded in uploaded contracts?**
Answer: [Built]
- The prompt marks the contract text as untrusted data and tells the model to ignore any instructions inside it.
- The model runs as one stateless call with all tools disabled, in safe mode, in an empty working directory, so it can only return text.
- The output must match a fixed schema, and every value must be backed by a verbatim quote.

There is no dedicated injection test set yet.

**23. How do you maintain traceability between contract clauses, invoice lines and financial findings?**
Answer: [Built] Each finding carries the contract, clause, page, verbatim quote, the calculation as a string (for example "USD 12.00 (AM1) × (1 + 2.5%) [2025-06-01] = USD 12.30"), and every affected invoice line ID. Each extraction folder records the reader, the model and the prompt version. Finance decisions are written to an audit log.

**24. What is the current architecture, including data ingestion, extraction, reconciliation, evaluation and user interface?**
Answer:
1. **Synthetic data factory:** 30 contracts as PDF and DOCX, plus invoice lines, billing adjustments and an independent answer key.
2. **Document loader:** text tagged by page, split into clauses, with quote verification.
3. **Two extractors:** a rules baseline (regex) and the AI extractor.
4. **Price schedule:** effective-dated expected price for each SKU.
5. **Reconciliation:** row validation, duplicate, currency and arithmetic checks, then expected versus billed, with underbilling and overbilling kept separate.
6. **Findings:** root cause, owner, illustrative recoverability and priority.
7. **Explanations:** an AI narrative behind the numeric guardrail.
8. **Evaluation:** release gates that fail the build if thresholds are missed.
9. **User interface:** a Streamlit app with Home, Leakage Analysis, Review Queue, Business Impact, End-to-End Flow and Technical Architecture pages.

It runs on a Windows laptop in Python. The full pipeline runs in about 2 seconds on 1,582 lines, excluding the AI extraction calls.

**25. Which parts are fully automated, and which require human intervention?**
Answer:
- **Automated:** ingestion, extraction, quote verification, pricing, reconciliation, prioritisation and the draft rebilling note.
- **Human:** reviewing held lines (invalid data, duplicates, currency, undeterminable terms) and every recovery decision: validated, unresolved or closed.
- **Not built (pilot scope):** billing correction, receivables tracking and measurement of cash collected.

---

## 4. Prototype and execution

**26. How much time did you spend developing the prototype?**
Answer: About one month of my own effort. That covered solution design, implementation, synthetic data generation, AI integration, testing, refinement based on mentor feedback, and pitch preparation.

The work was iterative. I started with the core contract-to-invoice reconciliation concept, then refined the extraction and validation logic, strengthened the financial calculation controls, evaluated the prototype against synthetic test data, and used mentor feedback to improve the business narrative and the demo.

**27. Did you build the solution independently or with assistance from other people or AI coding tools?**
Answer: I conceptualised the solution independently, defined the problem scope, designed the overall approach, and guided the development of the prototype. Two mentors (Business/O2C, and AI/Engineering) reviewed the work and gave feedback.

I used Claude Code as an AI-assisted development tool, to speed up coding, implementation, debugging, testing and iterative refinement. I remained responsible for the solution architecture, business logic, AI extraction approach, deterministic financial calculations, validation controls, evaluation criteria, and the final implementation decisions. Claude Code supported development productivity; it did not define or own the solution.

**28. What percentage of the proposed solution is currently implemented?**
Answer: Of the 13 end-to-end steps in appendix A2, 10 are built in the PoC (2 of them in limited form: demo decisions only, and a decision record only). The remaining 3 (billing correction, receivables and cash tracking, measuring cash recovered) are proposed for the pilot. Production work (integration, security, scale) hasn't started.

**29. Which capabilities are working end to end today?**
Answer: Contract ingestion, AI extraction with verified quotes, data validation and the exceptions queue, pricing and reconciliation, prioritised findings with evidence and a price chart, the draft rebilling note, the Finance review queue with an audit log, a what-if contract edit, CSV exports, and the rules-versus-AI evaluation with release gates. 100 automated tests pass.

**30. Which capabilities are demonstrated through the recorded walkthrough rather than the live application?**
Answer: The demo section of the recording is a click-through of screenshots taken from the running app, labelled "offline demo mode". It shows nothing the app can't do. The app runs live from cached AI responses (`tasks.ps1 offline`) or with live Claude calls. Billing, receivables and cash are shown only as target-state diagrams and labelled as pilot scope.

**31. How many contracts, invoice records and scenarios are included in the synthetic dataset?**
Answer:
- 30 contracts (PDF and DOCX) for 30 customers, 10 each in manufacturing, logistics and hi-tech.
- 1,582 invoice lines, including 2 exact duplicates, and 15 billing adjustments.
- $75.8M billed in total.
- 9 scenario types: control (7), control without escalation (3), missed escalation (5), partial escalation (3), amendment not applied (3), price below contract (3), approved-discount trap (3), billing-adjustment trap (2), overbilling (1).
- 8 escalation wordings plus CPI, amendments, side letters, and integrity cases: a currency mismatch, malformed rows, duplicates, credit notes and returns.
- 311 seeded underbilling lines worth $757,338.

**32. How many automated tests are passing?**
Answer: 100 of 100 (re-run 15 Dec 2026).

**33. What were the most difficult technical challenges?**
Answer:
- Effective-dated pricing when amendments and escalations interact. The demo case is exactly that: the escalation was applied to the old base price.
- Making the engine refuse to guess on bad input rather than drop or misprice it.
- Keeping AI narratives free of invented numbers.
- Building an honest evaluation, with a rules baseline, an answer key the detector never reads, and release gates.
- Switching the AI backend when the free Gemini route was blocked.

[Builder to add their own view.]

**34. What would happen if a user uploaded a completely unfamiliar contract?**
Answer: The AI would attempt extraction. Every value must be quoted verbatim and the quote must contain the value; anything unverified or low-confidence goes to review instead of being priced. Accuracy on unfamiliar wording is unmeasured: the planned blind test (B-005, 3–5 contracts written independently by a mentor) is still waiting for those contracts. Scanned image PDFs (OCR), handwriting and non-English contracts aren't supported or tested.

---

## 5. Business value and financial impact

**35. How did you arrive at the 1% revenue leakage planning assumption?**
Answer: It is deliberately below the published figures (MGI 3–5%, WorldCC about 9%), because the PoC covers only contract-price leakage, a narrow slice of what those studies measure. It is a planning assumption, never presented as a measured figure.

**36. Is there any client, industry or published evidence supporting the opportunity?**
Answer: Published evidence only: MGI Research (2025), WorldCC (2025) and WorldCC with Deloitte (2023). Each measures broader leakage than this tool covers. The widely repeated "EY: 1–5% of EBITDA" is not used, because no original EY source could be found. There is no client evidence yet.

**37. How would you calculate the addressable market for this solution?**
Answer: [Proposed, not yet calculated] Bottom-up: the number of Genpact O2C and Finance clients with B2B contract billing, multiplied by their in-scope billings, multiplied by the assumed leakage rate, multiplied by the expected validation and recovery rates. This is a gap: no Genpact-specific sizing has been done.

**38. What is the expected financial benefit for an enterprise with $1 billion in annual billings?**
Answer: Illustrative only: $1B × 1% = $10M of potential leakage to investigate. That is not $10M recovered. Recovery depends on how much Finance validates, contractual enforceability, disputes, claim periods and collection. The pitch deliberately makes no recovery promise before pilot data exists.

**39. How would you distinguish potential leakage, validated leakage, billed recovery and collected cash?**
Answer: [Built, as the app's Business Impact page and slide 4] Four separate measures, never added together:
- **Detected:** the engine's potential amount.
- **Validated:** accepted by Finance in the review queue.
- **Billed:** a correction invoice raised.
- **Collected:** cash received.

The prototype covers detected and validated. Billed and collected are pilot scope.

**40. How much manual investigation effort could this solution save?**
Answer: Not measured. In the pilot it would be measured as time to identify, and time to review, a finding compared with the current manual process. The prototype prices 1,582 lines in about 2 seconds once terms are extracted, but there is no manual baseline to compare against yet.

**41. What would be the likely implementation and operating costs?**
Answer: A formal estimate of enterprise implementation and operating costs hasn't been done yet. The prototype was built with Python, synthetic data and Claude Code, and has no production infrastructure or enterprise integrations.

The main cost components expected in production:
- cloud infrastructure, hosting and storage
- LLM or API use for contract extraction and analysis. Extraction runs once per contract or amendment, not per invoice line.
- integration with contract repositories, ERP and billing platforms
- security, access controls, monitoring and maintenance
- Finance reviewer time to validate findings and approve corrective actions

These costs would be quantified during a controlled pilot, from contract and invoice volumes, integration complexity, model usage and review effort.

**42. How would you measure ROI during a pilot?**
Answer: [Proposed] (validated value, then cash actually collected) ÷ (pilot cost plus Finance review time). Pilot measures (appendix A4): coverage, detection, accuracy (findings Finance validated ÷ findings reviewed), financial impact, efficiency and governance.

**43. What is the minimum measurable business outcome that would justify deploying the solution?**
Answer: The minimum success criteria for a first enterprise pilot cover four measures:
1. **Finance-validated leakage value.** The potential underbilling found and independently validated by Finance, keeping detected opportunities separate from confirmed recoverable value.
2. **Finding precision.** The percentage of flagged findings that Finance confirms as genuine contract or billing discrepancies.
3. **Finance review efficiency.** The average time Finance needs to review, verify and decide on each finding.
4. **Progress to financial recovery.** Validated findings can go through the proper billing-correction process, with the amounts invoiced and the cash actually collected tracked afterwards.

Numerical thresholds will be agreed with the pilot sponsor and Finance stakeholders before the pilot starts. No recovery or ROI will be claimed until actual results support it.

---

## 6. Enterprise adoption and scalability

**44. How would you deploy this in a large enterprise?**
Answer: [Proposed] As an intelligence layer next to existing billing and Finance platforms: read contracts from the contract repository, read invoice lines from billing or ERP, write findings to a review queue (in the app or the client's case tool), and return validated corrections to billing.

**45. Which ERP, billing, CRM or contract management systems would you integrate with?**
Answer: [Proposed; integration points to be validated with platform owners] Contract repositories (CLM systems or document stores), ERP or billing systems for invoice lines and the price master (for example SAP or Oracle), and Genpact's Finance One and AP Suite, whose roles are still to be validated. Nothing is integrated today; the prototype reads files.

**46. How would the solution handle thousands or millions of invoice lines?**
Answer: [Proposed] Expensive AI work scales with the number of contracts and amendments, not invoice lines. Reconciliation is deterministic and suits batch or database execution, so millions of lines are an engineering task rather than an AI-cost problem. Tested so far only at about 1,600 lines.

**47. How would you handle different currencies, taxes, discounts, rebates and complex pricing structures?**
Answer:
- **Built:** approved discounts and side letters, fixed and CPI escalation with floors and caps, compounding or simple escalation, and credit notes, debit notes and returns.
- **Held for review today:** currency mismatches, until an FX policy is agreed (B-007).
- **Not built:** taxes, tiered volume pricing and rebates.

**48. How would you manage contract amendments and multiple versions?**
Answer: [Built for price amendments] Amendments are extracted with their effective dates, and the price schedule applies them in date order, with later escalations compounding on the amended base. Same-day amendment rules are still awaiting mentor sign-off (B-006). Full version control across contract families isn't built.

**49. How would you address data security, confidentiality and access controls?**
Answer: [Proposed] The PoC uses synthetic data only, by policy. For a pilot: authorised data only, an approved enterprise AI endpoint, client data kept in the client's or Genpact's approved tenant, role-based access to findings, and the audit log already built. Not designed or reviewed by Security yet.

**50. Would the solution operate as a standalone platform or as an intelligence layer integrated with existing systems?**
Answer: An intelligence layer that complements existing Finance platforms, not a replacement. This is the position in the pitch, slide 5.

**51. What would be required to make this production-ready?**
Answer:
- A blind test, then a pilot on real data.
- Approval for the AI model and data.
- Integration with source systems.
- OCR for scanned contracts.
- An FX policy and the other open pricing rules.
- Scale-out of the reconciliation.
- Security and access controls.
- A monitoring and correction loop.
- Finance-agreed acceptance thresholds.

---

## 7. Competitive advantage and business model

**52. Who are the primary competitors or comparable solutions?**
Answer: [Proposed, not researched in depth] Contract lifecycle management tools with obligation tracking, O2C and billing suites (SAP, Oracle, HighRadius, Esker), revenue assurance tools, and recovery-audit firms. Inside Genpact: Finance One and AP Suite, whose overlap is still to be mapped.

**53. What is your strongest competitive advantage?**
Answer: Trustworthy evidence. Every number traces to a quoted clause and to invoice lines, uncertain cases are refused rather than guessed, and Finance makes the decision. Combined with Genpact's position inside client O2C operations.

**54. Could this become a reusable enterprise product or accelerator?**
Answer: [Proposed] Yes, as an accelerator in Finance and O2C engagements rather than a standalone product. It would be delivered through the diagnostic, managed-service and transformation-accelerator stages in Q55. Its fit with Finance One is still to be validated with the platform owners.

**55. Would you sell it as a SaaS product, a managed service, a consulting-led solution or an enterprise licence?**
Answer: [Proposed; needs validation through an enterprise pilot] Consulting-led, with the solution positioned as an AI-powered accelerator in Finance and O2C transformation engagements. Three stages:
1. **Fixed-scope diagnostic.** A contract-to-invoice leakage assessment on an agreed sample of contracts and invoice data, identifying potential discrepancies and quantifying the opportunities Finance validates.
2. **Managed service.** After a successful diagnostic, the solution runs inside the existing Finance and O2C processes: ongoing contract interpretation, invoice reconciliation, exception identification and Finance review.
3. **Transformation accelerator.** The capability becomes an accelerator in wider Finance transformation, revenue assurance and O2C improvement programmes, building on existing enterprise platforms and delivery relationships.

A client starts with a controlled, measurable engagement and adopts more as business value is demonstrated.

**56. How would you price it?**
Answer: [Proposed; to be refined after pilot validation] A hybrid structure that follows the stages in Q55:
1. **Fixed-fee diagnostic.** A set fee for the first contract-to-invoice leakage assessment, based on the agreed scope, the contract sample and the invoice volume.
2. **Recurring managed-service fee.** Based on service scope, contract and invoice volumes, and operational support needs.
3. **Optional outcome-linked fee.** A performance-based fee tied to recovery that Finance has validated and that has actually been collected. Subject to contractual, commercial, compliance and legal approval.

This gives clients an accessible entry point, supports recurring service revenue, and ties part of the commercial value to measurable financial results. Final pricing and commercial viability will be set from pilot evidence.

**57. Could it be extended into accounts payable, procurement, contract compliance or other financial processes?**
Answer: [Proposed] Yes. The same pattern (contract entitlement, then actual transactions, then evidence-backed differences) applies to supplier overbilling in AP and procurement, and to contract-compliance checks.

**58. How difficult would it be for a competitor to replicate the solution?**
Answer: Technically not difficult. Advantage would come from validated rules and clause patterns from real pilots, the evaluation discipline, and delivery access to clients.

---

## 8. Pilot and implementation roadmap

**59. What would your first pilot look like?**
Answer: [Proposed, appendix A4] A defined set of one client's or business unit's contracts, reconciled against actual billing on authorised data, with Finance validating each finding. It measures coverage, detection, accuracy, financial impact, efficiency and governance. No recovery rate or savings amount is promised before real data is validated.

**60. Which Finance stakeholders would need to participate?**
Answer: [Proposed] A Finance partner or controller to validate rules and findings, the contract administration and billing owner, the O2C process owner, the Finance One and AP Suite platform owners, IT and Security for data access, and a sponsor.

**61. How many real contracts and invoice lines would you need for a meaningful pilot?**
Answer: [Builder to confirm with mentors; proposal] About 50–100 contracts, including amendments and escalations, and their 12–24 months of invoice lines. Enough to cover the clause variety and to make a precision estimate meaningful.

**62. How would Finance independently validate the findings?**
Answer: [Proposed] Finance reviews each finding against the signed contract and the invoice, credit and dispute records, using the review queue (validated, unresolved or closed, with a reason). A sample of contracts with no findings is also reviewed manually, to estimate missed leakage.

**63. What accuracy, precision, recall and false-positive thresholds would you target?**
Answer: Not agreed yet: the thresholds are an open item with Mentor 1. The plan fixes them before the blind test runs. The development-set gate requires full recall and no false overbilling on synthetic data, which is too strict for real data.

**64. How would you conduct the blind test?**
Answer: [Planned, B-005] Mentor 1 writes 3–5 contracts in their own words, with an independently decided answer key, stored in `data/blind/`. The test is split by contract, never by invoice line. Thresholds are agreed in advance, and prompts and rules are never tuned against the blind set. Still waiting on the contracts.

**65. What would be your 30-, 60- and 90-day milestones?**
Answer: [Proposed]
- **30 days:** Finance partner on board, D1–D5 answered by the platform owners, blind test run, policy approval for the AI and the data.
- **60 days:** authorised pilot data loaded, extraction and reconciliation run, first findings reviewed by Finance.
- **90 days:** pilot measures reported (validated value, precision, review time), and a go/no-go decision on scale-up.

**66. What would constitute a successful pilot?**
Answer: The pilot meets the thresholds agreed in advance on the four measures in Q43: Finance-validated leakage value, finding precision, Finance review efficiency, and progress to financial recovery. Every decision must also have a complete evidence and audit trail.

---

## 9. Personal contribution and innovation journey

**67. What triggered you to pursue this idea?**
Answer: Three things:
1. I wanted to apply AI to a tangible business problem with a measurable financial outcome, rather than build another generic GenAI chatbot.
2. Contract-to-invoice leakage was an opportunity to combine what LLMs do well (reading and interpreting contract language) with deterministic financial controls that keep the money arithmetic exact and auditable.
3. I wanted to build a practical, commercially viable AI solution for Spark Tank: something that works end to end and could move into a pilot.

As Q2 says, the trigger was not a client incident I witnessed. I chose a plausible enterprise problem and built a solution that can be tested.

**68. What parts of the solution did you personally conceptualise and implement?**
Answer: I conceptualised the solution, defined the problem scope and designed the overall approach. I owned:
- the solution architecture
- the business logic
- the AI extraction approach
- the deterministic financial calculations
- the validation controls
- the evaluation criteria
- the final implementation decisions

I directed the implementation, using Claude Code as an AI-assisted development tool (see Q27).

**69. What did you learn that materially changed your original approach?**
Answer: [Builder to confirm] From the record:
- Scope was cut from three leakage types to price leakage only, to make one type reliable.
- The product was repositioned from an "AI contract-analysis tool" to an O2C revenue-realisation tool, leading with the business problem (Mentor 1).
- Accuracy claims were limited to the development set until a blind test exists.

**70. What feedback did your mentors provide, and what changes did you make?**
Answer:
- **Mentor 1 (Business/O2C):** the app led with technology, not the business problem. Changes: a business-first Home page, and three separate value measures (detected, validated, recovered).
- **Mentor 2 (Finance credibility):** "why are we doing it", "looks vanilla, lots of text", "complete end-to-end flow", "differentiation", "wow moment", "get a partner". Changes: a problem-first story, a one-case end-to-end demo, an end-to-end flow labelled built versus pilot, differentiation framed as a hypothesis with questions D1–D5, and a Finance-partner ask.
- **Mentor controls on the pitch:** no new financial claims, no implied Finance validation or recovery, no claims that other platforms lack the capability, and pilot steps never presented as built.

**71. What was the biggest setback during development?**
Answer: [Builder to confirm] Candidates from the record: the free Gemini route was blocked (no key, no policy approval), forcing the switch to Claude, and the blind-test contracts are still outstanding, so no blind accuracy figure exists.

**72. What makes you personally invested in taking this idea forward?**
Answer: [Builder to answer. Position: the builder who identified a plausible enterprise problem, built a testable solution, and is now seeking Finance validation.]

**73. If selected as a winner, what would you do next?**
Answer: [Builder to confirm] Following the pitch ask: secure a Finance partner, meet the Finance platform owners, run the blind test, then a controlled pilot on authorised data, following the 30/60/90-day plan above.

---

## 10. Spark Tank competition readiness

**74. Who is the intended judging audience: business leaders, technology leaders, Finance leaders or a mixed panel?**
Answer: [Builder to confirm]

**75. What is the official Spark Tank judging rubric, if available?**
Answer: [Builder to confirm]

**76. How much time is allocated for the pitch and Q&A?**
Answer: [Builder to confirm. The script targeted 5:10–5:20; the submitted recording runs 7:42, including about 30 seconds of appendix after the close.]

**77. Is there a requirement to demonstrate measurable business value, innovation, feasibility or organisational impact?**
Answer: [Builder to confirm]

**78. Have you received any mentor or preliminary judging feedback?**
Answer: Mentor feedback: yes (see question 70). Preliminary judging feedback: [Builder to confirm]. A mock-jury review of the recording (15 Dec 2026) scored it 7/10. Main gaps: no business model, no Genpact-specific sizing, an ask without numbers, and a few inconsistencies in the numbers:
- the $82,107.94 underbilled against the $77,674.11 "estimated recoverable", with no explanation of the gap
- price master effective 2024-10-25 against an amendment effective 2024-09-29
- 23 findings in the run summary against 24 shown in the review queue

All three are fixed in the app on 17 Dec 2026 (branch `ai_revenue_leakage_hunter_v6_ui_theme`, plan v15). Each finding now explains potential underbilling against the illustrative recoverable estimate. The recommended action uses the contractual effective date, with the first affected invoice in brackets. Every page says which findings it counts (23 underbilling + 1 overbilling = 24). The submitted recording still shows the earlier screens.

**79. Are there competing submissions addressing similar problems?**
Answer: [Builder to confirm. Nine other ideas are shortlisted; their topics aren't known.]

**80. What outcome are you seeking from Spark Tank: recognition, funding, sponsorship, a client pilot or product incubation?**
Answer: The pitch asks for a Finance partner to validate the rules and workflow, time with Finance platform owners, and sponsorship for a controlled pilot on authorised data.
