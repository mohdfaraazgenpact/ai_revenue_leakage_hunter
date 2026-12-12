# AI Revenue Leakage Hunter: PoC Plan, v12 (Recorded Pitch)

> **v12 change note**: adopts an external recommendation for the recorded pitch (six slides, with the Streamlit app as the live proof of the Meridian case), checked against the repo on 2026-12-12. Fixes eight issues in it, applies the v11 watch points W1–W3, and closes items 33 (deck) and 38 (W2 dates note). Everything in v11 still applies, including the feature freeze (item 39).

## 1. What was checked and holds
| Claim in the recommendation | Source in the repo | Result |
|---|---|---|
| Meridian Freightways, C-2003, AM1.1 on page 4, $11.25 → $12.00 → $12.30 vs $11.53 billed | `docs/live_reveal.md`, `data/output/findings.csv` | Matches |
| F-003: 15 invoice lines, Oct 2024 to Dec 2025, $82,107.94 | `data/output/findings.csv` (terms source: Claude extraction) | Matches |
| EUR invoice against a USD contract, no FX policy | IL-00801 in `data/output/input_issues.csv`, `CURRENCY_MISMATCH` | Matches |
| 100 automated tests | `pytest --collect-only`: 100 collected | Matches |
| Dev set: every key field read correctly, all seeded leakage found, no false overbilling; rules missed almost 30% of lines | v7 results: Claude 100% / 311 of 311 / $0; rules 94.1% / 71.4% / $140k | Matches (development set, not blind) |
| `.\scripts\tasks.ps1 offline`, delete `review_decisions.csv` | `scripts/tasks.ps1`, `app/streamlit_app.py` | Both exist and work |

## 2. Fixes to the recommendation
| # | Issue | Fix |
|---|---|---|
| 1 | The app walkthrough contained stray links to unrelated sites (third-party images and articles) and references to pasted files | Removed. Nothing from those sources goes on a slide or into the recording |
| 2 | The speaker notes total exactly 4:00 and allow no time for the app | Budget about 5:15–5:45 for the full recording (about 680 spoken words; corrected 2026-12-12 from an earlier 4:45–5:15 estimate). Record full length first, as the organisers asked |
| 3 | The "what it refuses to do" lines sat on slide 4, but Data Exceptions was shown during slide 5 | Show Data Exceptions straight after F-003, while saying those lines. Slide 5 gets about 25 s, not 15 |
| 4 | "Evidence to Action" is not a page name | It is the F-003 detail panel: contract evidence and calculation (left), recommended action and draft rebilling note (right) |
| 5 | The checklist missed the extraction source | Sidebar: *Contract terms from* = **Claude extraction (AI)**. Rules extraction gives different findings |
| 6 | W1–W3 (v11) not applied | W1: "synthetic · potential · unvalidated" on slides 4 and 5. W2: dates note in slide 4's speaker notes. W3: slide 6 leads with evidence, calculation, escalation and audit trail; dev-set result last, labelled "not blind" |
| 7 | "Published studies put leakage at 3–5%" had no source on the slide | Footnote on slide 2: MGI Research, broader definition, not a benchmark. 1% stays a planning assumption (v9) |
| 8 | Leaving F-003 *Awaiting review* departs from Reveal 4 in `docs/live_reveal.md`, which records a decision | Keep it for the recording: show the decision controls, record nothing. `docs/live_reveal.md` now has a recorded-pitch variant. Finance validated reads $0 on Home, which supports "detected is not validated" |

## 3. Recording sequence
| Time (approx.) | Screen | Script section (`docs/pitch_script.md`) |
|---|---|---|
| 0:00–0:50 | Slide 1 | 1. Hook and problem |
| 0:50–1:20 | Slide 2 | 2. Opportunity |
| 1:20–1:55 | Slide 3 | 3. Solution |
| 1:55–3:40 | App: Home → *Priority case* → **Open evidence** (C-2003, page 4) → *Prioritised findings* → F-003 (price chart, evidence panel) → Review Queue → *Data exceptions* (IL-00801) → *Findings to validate* (F-003 awaiting review, decision controls not used) | 4. The Meridian case |
| 3:40–4:05 | Slide 5 | 5. Detection to cash |
| 4:05–5:30 | Slide 6 | 6. Proof, ask and close |

Slide 4 shows the same case in one screen. Keep it in the deck as the fallback if the app fails during recording, and for anyone reading the deck without the recording.

## 4. Pre-recording checklist
1. Commit the v5 branch so the recording comes from a known state. Dataset fingerprint `cca8a43cec67`.
2. `.\scripts\tasks.ps1 offline`; open http://localhost:8501.
3. Sidebar: *Contract terms from* = Claude extraction (AI). Offline demo mode on.
4. Delete `data/output/review_decisions.csv` if it exists, so F-003 reads *Awaiting review* and Finance validated reads $0.
5. Open the app on Home; check the *Priority case* shows Meridian Freightways, $82,107.94.
6. Deck in presentation mode; rehearse the app-to-deck switch once.
7. Mic check; two timed rehearsals with a stopwatch; note the time per section.
8. Do not record a Finance decision.

## 5. Deliverables
| Item | File | Status |
|---|---|---|
| Script, six slides, with screen cues and timing | `ai_revenue_leakage_hunter_poc/docs/pitch_script.md` | Done |
| Live reveal: W2 dates note, recorded-pitch variant | `ai_revenue_leakage_hunter_poc/docs/live_reveal.md` | Done |
| Six-slide deck (Genpact template, speaker notes included) | `ai_revenue_leakage_hunter_poc/outputs/deck/AI_Revenue_Leakage_Hunter_pitch.pptx` | Done |

## 6. Review of the pushed branch (2026-12-12)
An external review of commit 8f8ef1e led to wording changes in the script, the deck notes and `docs/live_reveal.md`:
- The MGI 3–5% figure is now spoken as covering the whole monetisation process, against our narrower contract-price scope.
- "A customer will never tell you" became "is unlikely to tell you".
- The validation line became "each finding is presented for human validation, and the decision is captured in an audit trail", so it doesn't imply real Finance validation has happened.
- Slide 2 adds "not ten million recovered".
- Slide 4 leads with "the escalation was applied, but to the wrong base price".
- The rules-baseline 30% moved from the spoken script to an *If asked* answer.
- The checklist adds the app-state checks ($0 validated, cash not yet tracked), IL-00801, the fallback rehearsal and the notes-off-screen check.

Checked: the F-003 rounding is consistent. Unit prices are stored at 2 dp, the line amount is quantity × price, and the gap is $0.77 × quantity. The subtotals are $43,725.75 (Oct 2024–May 2025) and $38,382.19 (Jun–Dec 2025), totalling $82,107.94. The deck's speaker notes match the script sentence for sentence.

## 7. Work items
| # | Item | Owner | Status |
|---|---|---|---|
| 33 | 6-slide deck per v11 section 5 (W1–W3 applied) | Builder | Done (v12) |
| 38 | W2 dates note in `docs/live_reveal.md` and the pitch script | Builder | Done (v12) |
| 34 | Rehearse and record from a clean decision log | Builder | Open |
| 40 | Record the full-length pitch; log the actual time per section | Builder | Open |
| 30, 31, 36, 37 | Finance meeting, D1–D5, blind holdout, B-001 | as v11 | Open, unchanged |
