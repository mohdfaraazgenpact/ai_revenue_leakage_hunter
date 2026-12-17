# Jury Q&A Prep: AI Revenue Leakage Hunter (plan v17)

Short, speakable answers for the live Q&A. Every figure comes from the synthetic run (30 contracts, 1,582 invoice lines, Claude extraction, fingerprint `cca8a43cec67`) and is **synthetic, potential and unvalidated**. Pick the first sentence; add the rest only if asked to go deeper.

**The rule behind every answer:** sell what is built, show what works, explain what comes next, never present roadmap as delivered.

## 1. Numbers on the screens (one line each)

| If asked | Answer |
|---|---|
| Why 23 findings in one place and 24 in another? | 23 underbilling findings plus 1 overbilling finding: 24 in total. Overbilling is reported separately and never netted. |
| $82,107.94 or $77,674.11? | $82,107.94 is the full calculated gap on 15 invoice lines. $77,674.11 is an illustrative recoverable estimate that weights older invoices lower (100%, 60%, 20%); it's not validated by Finance or Legal, and neither figure is cash. |
| 29 September or 25 October? | 29 September 2024 is when the amendment took effect under the contract; 25 October is the first invoice after it, on the monthly billing cycle. The price master should change from 29 September. |
| What's the $757,338? | Potential underbilling across the 30 synthetic contracts: 311 invoice lines, 23 findings. Synthetic, not a client figure. |
| How many tests? | 102 automated software tests. They test the code; they're not an accuracy sample. Accuracy comes from the 30-contract development set. |
| The recorded pitch showed different screens | The recording predates three fixes made today: labelled counts, the recoverable explanation and the contractual date. The engine results didn't change. |

## 2. Market

**Who would buy this?**
Enterprises that negotiate B2B contracts individually, with escalations and amendments, and bill from a separate price master. Value grows with the number of contracts and amendments, so large enterprises first. Our synthetic data models logistics, manufacturing and high-tech services contracts.

**How big is the market?**
We haven't sized it, and we won't invent a number. Sizing needs client and industry data, and that's part of the pilot. The $10M on slide 2 is an illustration of one business ($1B billings × a 1% planning assumption), not a market size.

**Why 1% and not 3–5%?**
MGI's 3–5% covers the whole monetisation process. We address only contract-price leakage, so 1% is a deliberately narrower planning assumption.

**Is this a real problem? Have you seen it at a client?**
It's a hypothesis built from how O2C works: entitlements sit in contracts, billing runs from a price master, and nothing reconciles the two. We haven't validated it with a client yet. That's why the first ask is a Finance partner, and why the pilot measures validated value before anything else.

## 3. Differentiation

**What's new here?**
The chain: clause, then calculation, then invoice line, then Finance decision, held together by evidence checks and an audit trail. AI interprets, rules calculate, Finance decides. No single part is new; the combination, and the refusal to guess, is.

**Why couldn't SAP, Oracle or a CLM vendor build this?**
Technically, they could. That's why Hunter is positioned as a layer that complements those platforms, not a replacement. The advantage is Genpact's, not the LLM's: Genpact already works inside Finance and O2C operations, and each pilot refines reusable rules and clause patterns, within client permissions and governance.

**How is this different from Contract Co-Pilot or Pricing Dispute Management in the AI Solutions Store?**
We haven't mapped the overlap with their owners yet, and we won't claim they can't do this. From the listings, Hunter's focus is narrow: contract price entitlement against invoiced price, with a deterministic calculation and Finance-ready evidence, including underbilling that no customer will ever dispute. The next step is to map the overlap with both owners, and the ask for time with platform owners covers that.

**Why AI and not rules?**
Contract wording varies: relative dates ("first anniversary of the Effective Date"), rates written in words, amendments in separate documents. On the development set, rules alone found 222 of 311 leakage lines and produced $139,908 of false overbilling; the AI found all 311 with no false overbilling. That's a development set, not a blind test.

## 4. Technical

**How does it work?**
AI reads each contract and returns the terms with a verbatim quote and page for each. The quote is checked against the document. Deterministic Python reprices every invoice line and calculates the gap. Findings go to a Finance review queue with an audit trail. The AI never does the arithmetic.

**What if the AI reads a contract wrongly?**
Every extracted term must quote its source text, and that quote is verified. Missing or uncertain terms hold the contract for review instead of producing a number. The money is calculated by deterministic code, and Finance decides every finding. The blind test in stage 1 measures extraction on contracts the system has never seen.

**Does it hallucinate numbers in the explanations?**
A guardrail checks every number in the AI-written narrative against the finding's facts. If one doesn't match, the narrative is replaced by a plain template.

**Has it been tested on real data?**
No. Synthetic data only, by policy. Real data comes in the pilot, under authorised access.

## 5. Integration and scale

**Does it integrate with ERP, CLM or billing today?**
No. The prototype reads files: contract documents and invoice-line extracts. On slide 3, the solid lines are the data it uses today; the dashed lines are proposed integrations.

**How would it scale?**
The expensive AI work scales with the number of contracts and amendments, not invoice lines. Reconciliation is deterministic and suits batch or database execution, so millions of lines are an engineering task, not an AI-cost problem. Tested so far at about 1,600 lines.

**What else could it detect?**
Roadmap, not built: surcharges and fees, minimum-commitment shortfalls, volume tiers and rebates, unbilled orders and usage; later, supplier overbilling in AP. Built today: price, escalations, amendments, unsupported credit notes, overbilling, held exceptions.

**What's needed for production?**
A blind test, then a pilot on real data; AI and data policy approval; source-system integration; OCR for scanned contracts; an FX policy; security and access controls; monitoring; acceptance thresholds agreed with Finance.

## 6. Security and governance

**What about confidential client data?**
The PoC uses synthetic data only. For a pilot: authorised data only, an approved enterprise AI endpoint, data kept in the client's or Genpact's approved tenant, and role-based access to findings. The audit log already exists. The security design hasn't been reviewed by Security yet; we'd do that before any client data.

**Who approves a recovery?**
Finance, always. The system recommends; it never records a decision or triggers a rebill. Every decision is audit-logged with the reviewer and reason.

## 7. Pilot

**What does the pilot look like?**
Ninety days on authorised data, about 50–100 contracts with 12–24 months of invoices (a proposal, to confirm with Finance). Days 1–30: data access, a blind test, thresholds agreed in advance, and a baseline. Days 31–60: Finance decides every finding, and contracts without findings are sampled to estimate misses. Days 61–90: measure and decide go/no-go.

**What are the success criteria?**
Agreed with Finance in the first 30 days, before results exist. We measure Finance-validated value, precision, review effort per finding against the baseline, and progress to billing correction. We don't set targets before there's a baseline.

**How will you prove ROI?**
Validated value and review effort against the baseline, then billing corrections and cash actually collected. No recovery rate or saving is promised before real data is validated.

## 8. Commercial

**How does Genpact make money from this?**
Proposed, to be validated in a pilot: a fixed-fee diagnostic first, then a recurring managed-service fee, then an accelerator inside Finance and O2C programmes. An optional outcome-linked fee would apply only to Finance-validated, collected recovery, subject to commercial and legal approval.

**Product or service?**
An accelerator delivered through Genpact's Finance and O2C work, not a standalone product.

## 9. Do not say
- "Recovered", "we found $X of revenue", "Finance validated" (as fact).
- "Integrates with SAP / Oracle / CLM" (today).
- "Surcharges, minimum commitments or rebates are covered" (roadmap).
- "Other tools can't do this."
- "100% accurate" (development set only).
- Any market-size number.
