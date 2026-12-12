# AI Revenue Leakage Hunter: PoC Plan, v8 (O2C Business Positioning)

> **v8 change note**: responds to Mentor 1's feedback. The product is repositioned as an Order-to-Cash (O2C) revenue-realisation and cash-inflow solution, not primarily an AI contract-analysis tool. Adds a business-first home page, an illustrative opportunity model, three separate value measures (detected, validated, recovered), an end-to-end business flow page, a technical architecture link, and audience-led navigation. Everything in v7 (Claude backend, validation gates, blind holdout before any accuracy claim) still applies.

## 1. Why the plan changed
Mentor 1 found that the app leads with the technology (AI extraction, rules vs AI) instead of the business problem. Jury and Finance audiences need to see what the product does for revenue and cash before they see how it works. The home page must answer four questions on the first screen:

1. What business problem does it solve?
2. What financial value could it unlock?
3. Who should use it?
4. How does it get from contract terms to a validated recovery action?

Guiding line: **the home page tells the business story; the technical pages show why the solution can be trusted.**

The design principle does not change: **AI interprets contract language, deterministic logic calculates the money, and Finance validates recovery decisions.**

## 2. Home page (new)
Reference mockup: [mockups/home_page.png](mockups/home_page.png)

| Block | Content |
|---|---|
| Header | **AI Revenue Leakage Hunter**, subtitle *Intelligent O2C Revenue Assurance* |
| Headline | **Recover the revenue you've already earned.** |
| Sub-headline | Identify contract-to-invoice discrepancies, prioritise investigation, and help Finance teams turn missed billing opportunities into validated recovery actions. |
| Value chips | Contract-to-cash visibility · Evidence-backed findings · Human-validated recovery |
| Potential business value (4 cards) | **Leakage identified**: find potential underbilling and missed contractual entitlements. **Cash inflow supported**: prioritise validated corrections, rebilling and recovery follow-up. **Less manual effort**: reduce time spent reconciling contracts, orders and invoices. **Controlled decisions**: maintain evidence, review exceptions and audit financial decisions. Caption: *Illustrative opportunity sizing; replace with pilot-validated figures when available.* |
| Audience chips | Built for the people who protect revenue: O2C leaders · Finance controllers · Revenue assurance · AR & billing teams · Transformation leaders |
| Footer disclaimer | Prototype using synthetic data. Findings are potential discrepancies, not confirmed recoveries. |
| Secondary links | End-to-end business flow · Technical architecture · GitHub repository |

Style: dark navy hero band with teal chips, light cards below, icons per value card (search, wallet, clock, shield). Built in Streamlit with `st.markdown` HTML/CSS blocks and `st.columns`.

## 3. Illustrative opportunity model (new, directly below the headline)
Reference mockup: [mockups/opportunity_model.png](mockups/opportunity_model.png)

> **ILLUSTRATIVE OPPORTUNITY MODEL — NOT A VALIDATED RESULT**
>
> Addressable annual billings **$1 billion** × Assumed leakage rate **1%** = Potential gross leakage opportunity **$10 million**
>
> This is a sizing illustration, not a prediction of recoveries. The actual opportunity depends on verified leakage, contractual enforceability, customer disputes, recoverability and collection outcomes.

- Optional: let the user change billings and leakage rate (sliders); the result is labelled illustrative at all times.
- The 1% rate is a **conservative assumption**, below published benchmarks (sources checked 2026-10-22):
  - MGI Research, *Revenue Leakage Series Part 1: From Hidden Risk to Asymmetric Opportunity* (19 Dec 2025): leakage "represents at least three to five percent of every company's revenue". No sample size is published. https://mgiresearch.com/research/revenue-leakage/
  - World Commerce & Contracting, *Contract Management: An Overlooked Driver of Business Agility and Financial Performance* (Aug 2025): the average business loses "almost 9% of its annual revenue" through poor contract management; over 15% in complex industries. A broader measure than billing leakage. https://www.cfo.com/press-release/20250819-the-multi-million-dollar-leak-in-your-contracts-and-how-to-stop-it/
  - WorldCC with Deloitte, *The ROI of Contracting Excellence* (2023, 1,200+ organisations): average value erosion 8.6% of **contract value** (9.2% in 2014). https://news.worldcc.com/news-from-worldcc/are-organizations-unlocking-their-full-financial-potential
  - Not used: "EY: 1–5% of EBITDA", widely repeated in vendor blogs, but no original EY publication could be found.
- Jury line: "We assume 1%, below the 3–5% MGI Research reports and the ~9% WorldCC reports, because the PoC covers price leakage only." Never present 1% as a measured figure.

## 4. Three separate value measures
Detected leakage is not recovered cash. The app (Business Impact page) shows three measures and never adds them together or presents one as another:

| Measure | Definition | Source in the PoC |
|---|---|---|
| **Potential leakage detected** | Discrepancy value identified by the engine | Engine output on synthetic data (available now) |
| **Validated recovery opportunity** | Value confirmed by Finance after checking evidence and contract terms | Review-queue decisions (accept / reject); synthetic walkthrough only |
| **Cash actually recovered** | Money received and reconciled against the relevant receivable | Not measurable in the PoC; shown as "requires pilot" placeholder |

## 5. End-to-end business flow (new page)
Reference diagram: [mockups/end_to_end_flow.png](mockups/end_to_end_flow.png)

```mermaid
flowchart TD
    A[Contract terms and amendments] --> D[Ingest and validate data]
    B[Orders and usage] --> D
    C[Invoices, credits and payments] --> D
    D --> E[AI extracts contractual terms]
    E --> F[Verify quoted evidence and required fields]
    F --> G{Terms and data reliable?}
    G -- No --> H[Human review queue]
    G -- Yes --> I[Deterministic financial calculation]
    I --> J[Compare expected vs billed]
    J --> K[Prioritised potential leakage findings]
    H --> L[Finance validates discrepancy]
    K --> L
    L --> M{Recovery action justified?}
    M -- No / unresolved --> N[Resolve, dispute or close case]
    M -- Yes --> O[Correct billing or initiate recovery]
    O --> P[Track invoice, receivable and cash receipt]
    P --> Q[Measure validated value and cash recovered]
```

Mark each step on the page as **built in PoC** (ingest, AI extraction, evidence verification, review queue, deterministic calculation, comparison, prioritised findings, Finance validation in the review queue) or **future / pilot** (billing correction, receivable and cash tracking, cash-recovered measurement). This keeps the flow honest about what the PoC does today.

## 6. Technical architecture link (new)
- Add `docs/technical_architecture.md` to the repo: data ingestion, AI extraction (Claude via `claude -p`, isolated), quote verification, deterministic calculation, validation and evaluation, review queue, application layer, plus an architecture diagram.
- Link to it from the home page once committed. Until then, link only to the repository root: https://github.com/mohdfaraazgenpact/ai_revenue_leakage_hunter
- Detailed evaluation metrics (rules vs AI, field accuracy, vetting results) move behind this technical link, not the home page.

## 7. Audience and navigation
| Audience | Value they should see | Primary page |
|---|---|---|
| CFO / Finance leadership | Potential revenue recovery, cash impact and control | Home, Business Impact |
| O2C / AR leadership | Billing accuracy, prioritised exceptions, faster resolution | Leakage Analysis, Review Queue |
| Revenue assurance teams | Contract-to-invoice discrepancies and evidence | Leakage Analysis |
| Finance analysts | Traceable calculations, review decisions, next actions | Review Queue |
| AI / technology teams | Architecture, evaluation metrics, safeguards | Technical Architecture |

Navigation:

`Home | Leakage Analysis | Review Queue | Business Impact | End-to-End Flow | Technical Architecture`

- **Core user journey** for mentor review and the jury: Home → Leakage Analysis → Review Queue → Business Impact.
- **Secondary** (for technical reviewers): End-to-End Flow, Technical Architecture.
- Rename technology-led labels (e.g. "AI extraction", "Rules vs AI") to business terms on user-facing pages.

## 8. Work items and status (2026-10-22)

Items 17–22 were built on branch `ai_revenue_leakage_hunter_v4_o2c_positioning` (pushed to GitHub 2026-10-22). All 6 pages render, 100 tests pass, lint is clean.
Items 11–16 from v7 carry over unchanged. New items:

| # | Item | Owner | Status |
|---|---|---|---|
| 17 | Home page per section 2 (hero, value cards, audiences, disclaimer) | Builder | Done (2026-10-22, commit 77f75a3) |
| 18 | Illustrative opportunity model banner, clearly labelled, optional sliders | Builder | Done (2026-10-22, commit 77f75a3) |
| 19 | Business Impact page with the three value measures (detected / validated / recovered) | Builder | Done (2026-10-22, commit 77f75a3) |
| 20 | End-to-End Flow page with the diagram and built-vs-future markers | Builder | Done (2026-10-22, commit 77f75a3) |
| 21 | `docs/technical_architecture.md` + diagram; link from home page | Builder | Done (2026-10-22, commit 77f75a3) |
| 22 | Navigation restructure and business-language relabelling | Builder | Done (2026-10-22, commit 77f75a3) |
| 23 | Source or assumption note for the 1% leakage rate | Builder | Done (2026-10-22): sources in section 3 and on the Home page; Mentor 1 to confirm wording |
| 24 | Mentor 1 reviews the repositioned home page and journey | Mentor 1 | Open |

Branch: `ai_revenue_leakage_hunter_v4_o2c_positioning` (from the v3 Claude-backend branch). UI changes only; engine, evaluation and the 100 tests must stay green.

## 9. Guardrails for the new content
- No measured accuracy or recovery figure appears on the home page until the blind holdout (B-005) has run with thresholds agreed in advance.
- Every money figure on the home page is either labelled *illustrative* or *synthetic data*.
- "Leakage detected" is never described as "revenue recovered".

## 10. Next steps (in order)
1. v7 steps 1–3 continue (B-001 confirmation, Mentor 1 decisions and blind set, thresholds).
2. Build items 17–22 on the new branch; screenshot each page for Mentor 1.
3. Mentor 1 reviews the business journey (item 24) and the leakage-rate note (item 23).
4. Update the showcase storyline to open with the business problem and opportunity model, then the demo journey, then the trust story (architecture, validation).
