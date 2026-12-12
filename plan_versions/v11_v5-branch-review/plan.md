# AI Revenue Leakage Hunter: PoC Plan, v11 (Review of the v5 Branch)

> **v11 change note**: records the review of branch `ai_revenue_leakage_hunter_v5_finance_story`, plan v10, `docs/live_reveal.md` and `docs/technical_architecture.md` (received 2026-10-26; reviewer not named). Verdict: a meaningful improvement. No new features: the next gain comes from Finance validation, evidence of differentiation, independent testing and live delivery. Re-ranks the open work, and makes the blind holdout and B-001 jury-critical. Everything in v10 still applies.

## 1. What the review found strongest
1. **A business problem people recognise.** "The contract says one thing. The invoice says another. The cash never tells you why." beats leading with AI, extraction or architecture.
2. **A specific live-demo moment.** The amendment changes the contract price, billing keeps the old price, and the app shows the gap with clause and invoice evidence. The currency mismatch then shows the system knows when not to calculate.
3. **Credibility through financial controls.** Detected → Validated → Recovered, with cash recovery explicitly not yet implemented, protects the pitch from overstating the PoC.

## 2. Priorities before the jury (replaces v10 section 10)
| Priority | Action | Why | v10 / earlier item |
|---|---|---|---|
| 1 Critical | A Finance / O2C stakeholder validates the problem and workflow | Turns a technically strong idea into a business-backed one | 30 |
| 2 Critical | D1–D5 answered by the Finance One / AP Suite owners | Establishes the real gap and defensible differentiation | 31 |
| 3 Critical | Complete the blind holdout test | The AI-vs-rules comparison is development-set only, not independent validation | B-005 (v7) |
| 4 High | Build and rehearse the 6-slide deck with the live demo | Keeps the pitch on business impact, evidence and the ask | 33, 34 |
| 5 High | Confirm approval for Claude headless execution | Avoids a governance or licensing challenge in technical review | B-001 (v7) |

The blind holdout and B-001 were on the v7/v9 critical path. v11 moves them up to sit with the Finance work, not after it.

## 3. Three points to watch
| # | Point | What to do |
|---|---|---|
| W1 | The $82,108 F-003 figure is synthetic **potential underbilling**, not recovered revenue | The live reveal already says so. Carry the same label onto slides 4 and 5: "synthetic · potential · unvalidated" |
| W2 | Invoice dates are 2024–2025 | Say once, on stage and in the speaker notes: the dates are an intentional synthetic history that tests amendment and escalation handling, not current market pricing |
| W3 | Don't lead with the AI accuracy result | Proof slide order: clause-level evidence → deterministic calculation → safe escalation to review → audit trail → *then* development-set results, labelled "not blind", with the blind holdout as the next milestone |

## 4. Finance conversation: focus
Before any more technical polish, ask Finance for:
1. One example of a missed billing entitlement (anonymised or synthetic).
2. How the team detects and resolves it today.
3. What evidence would make Finance trust a finding.
4. Which existing platform already covers parts of the process.

This sharpens v10 section 6 and feeds D1–D5.

## 5. Deck: built on the evidence we have
| # | Slide | Change from v10 |
|---|---|---|
| 1 | The revenue gap | |
| 2 | Illustrative opportunity: $1B × 1% = $10M *to investigate*, not a recovery forecast | Wording fixed |
| 3 | The bridge between contract intelligence and Finance execution | Still waits on D1–D5 |
| 4 | The live amendment-to-invoice reveal | W1 label; W2 note in speaker notes |
| 5 | Detected vs validated vs recovered | W1 label |
| 6 | Proof, outstanding validation, Finance partnership, pilot ask | W3 order; blind holdout shown as outstanding until done |

**Visual references shared with the review** (for the deck's look, not content to copy):
- Analysts working through stacks of contracts, purchase orders and invoices by hand: the problem today (slide 1).
- A statement-matching card (matched / discrepancy / under review, with action buttons): a pattern for showing one case's status at a glance (slides 4 and 5).
- An order-to-cash wheel (credit, invoicing, payments, cash application, collections): context for where the bridge sits (slide 3).

Use only images we are licensed to use, or draw our own.

## 6. Work items
| # | Item | Owner | Status |
|---|---|---|---|
| 30 | Finance meeting, with the four asks in section 4 | Builder + P1 | Open, priority 1 |
| 31 | D1–D5 answered | P2 | Open, priority 2 |
| 36 | Blind holdout: 3–5 unseen contracts, answer key and thresholds agreed in advance (B-005) | Mentor 1 + Builder | Open, priority 3 |
| 33 | 6-slide deck per section 5 (W1–W3 applied) | Builder | Open, priority 4 |
| 34 | Rehearse the live reveal with the deck, under 2 minutes, from a clean decision log | Builder | Open, priority 4 |
| 37 | Confirm approval for Claude headless execution (B-001) | Mentor 2 / governance | Open, priority 5 |
| 38 | Add the W2 dates note to `docs/live_reveal.md` and the jury storyline | Builder | Open |
| 39 | Feature freeze on the app until items 30, 31 and 36 are done; wording fixes only | Builder | Active |
