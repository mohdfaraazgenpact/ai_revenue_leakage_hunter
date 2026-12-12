# AI Revenue Leakage Hunter: PoC Plan, v13 (Deck Restructure Proposal)

> **v13 change note**: **approved by the mentor on 2026-12-12 (verdict A1, B1, C2, D1, E1, with four wording changes); built.** The pitch moves from live app navigation to a click-through demo page. The deck is restructured: opportunity, gap and solution on one slide; a "complements the existing Finance ecosystem" message; an appendix with the end-to-end workflow. v13 is the current design; v12 is the previous recording baseline.

## 1. What we need from you
A verdict on the five decisions in section 4 (A–E). Each lists the options and our recommendation, so a reply such as "A1, B1, C2, D1, E1" is enough. Please also flag any wording you'd change in section 5.

## 2. Already built: the demo page
The recorded pitch no longer switches to the live app. The demo runs from one self-contained page captured from the prototype.

| Item | Location |
|---|---|
| Demo page (open in Edge or Chrome; works offline) | `outputs/HTML/demo_walkthrough.html` |
| Screenshots used | `outputs/demo_walkthrough/` |
| Rebuild scripts | `scripts/capture_demo_walkthrough.py`, `scripts/build_demo_walkthrough.py` |

**How it works.** Six screens in script order:
1. Priority case
2. Contract evidence (page 4)
3. F-003 price chart
4. Evidence and action
5. Data exceptions (IL-00801)
6. Finance review

Each press of → adds one numbered highlight with a short label and dims the rest of the screen. The click path shows as a breadcrumb, and every screen is labelled "Synthetic · Potential · Unvalidated". The speaker's lines appear only when **N** is pressed, so they stay out of the recording.

**Why.** It removes the biggest recording risk, losing time to app navigation. Every highlight also lands exactly where the script points.

**Captured from the real app.** The captures used offline mode and Claude extraction, with no Finance decision recorded. F-003 reads *Awaiting review*.

GitHub doesn't render HTML: download the file and open it locally.

## 3. Proposed deck
Sources:
- **Collaboration slide:** used for collaboration invitations (`collab_slide_reference.png` in this folder).
- **3 Nov jury walkthrough:** `outputs/3rdNov/HTML/jury_story_walkthrough.html`.

| # | Slide | Change from v12 |
|---|---|---|
| 1 | Hook: "The contract says one thing…" | Unchanged |
| 2 | **Opportunity · gap · solution** | New, replacing v12 slides 2 and 3. Three columns, as on the collaboration slide: $1B × 1% = $10M; Contract → Entitlement → Invoice → Finance action and cash, with the breaks marked; Read → Reconcile → Evidence → Act, ending "AI does not calculate or invent the money". A "▶ Demo" link opens the demo page |
| — | Demo page | Six screens (section 2) |
| 3 | Meridian case (one-screen summary) | Fallback only (decision B). Fix: the first table row covers **Jun–Sep 2024 (4 lines)**, not just Sep 2024 |
| 4 | Detection is not recovery | Unchanged |
| 5 | Proof, ask and close | Adds the ecosystem message (decision A). The ask is unchanged: a Finance partner, time with platform owners, pilot sponsorship |
| A1 | End-to-end business flow | New appendix (decisions C, D): built steps vs pilot steps |
| A2 | Where each step lives | Step, status (built or pilot) and location in the app |
| A3 | The $82,107.94, line by line | Periods, units and subtotals: $43,725.75 + $38,382.19 |
| A4 | Pilot proposition | What a pilot measures: coverage, detection, accuracy, financial impact, efficiency, governance |
| A5 | Likely questions | Optional (decision C) |

**From the collaboration slide.**
- **Kept:** the opportunity / gap / solution content and the ecosystem strip.
- **Dropped:** the collaboration ask (no collaboration took place), the jury reference and the "Invitation to collaborate" badge.
- **Restyled:** the navy and teal colours become the Genpact palette, to match the rest of the deck.

**Timing.** Merging slides 2 and 3 saves about 30 seconds. The full recording runs about **5:00–5:20**, down from 5:15–5:45.

## 4. Decisions
| | Decision | Options | Recommendation |
|---|---|---|---|
| **A** | Where the ecosystem message goes | **A1** Slide 5, as a strip beside the ask · **A2** Bottom of slide 2 · **A3** Its own slide | **A1.** It pairs naturally with "time with platform owners to see where this fits". Slide 2 is already full with three columns |
| **B** | The Meridian case slide, now that the demo page shows the case | **B1** Hidden slide: skipped in the show, kept as the fallback · **B2** Move to appendix · **B3** Keep in the flow as a recap after the demo (+20 s) | **B1.** The demo covers the case; the slide stays one click away if the page fails |
| **C** | Appendix scope | **C1** A1–A2 (workflow only) · **C2** A1–A4 · **C3** A1–A5 (adds questions) | **C2.** Covers the "how does it work", "prove the number" and "what would a pilot measure" questions without a Q&A slide |
| **D** | Format of the end-to-end workflow (A1) | **D1** Redrawn natively in the deck: crisp, editable, brand colours, built steps solid and pilot steps dashed · **D2** The app's End-to-End Flow screenshot (3 Nov capture, small on a 16:9 slide) | **D1**, with the app screenshot in the speaker notes as a reference |
| **E** | How the demo is shown | **E1** Demo page (section 2) · **E2** Live app navigation, as in v12 | **E1.** Same content, no navigation risk; the page says it was captured from the prototype |

## 5. Wording guardrails
The proposal keeps v9–v12's claim rules. Changes against the collaboration slide's wording:

| Collaboration slide | Proposed | Why |
|---|---|---|
| "addressable revenue base" | "billings in scope" | The figure is billings, not revenue base; matches the spoken script |
| "conservative leakage scenario" | "planning assumption" | v9: 1% is a planning assumption, not a benchmark |
| "Where can contractual value be lost between entitlement and cash, despite existing systems?" | "Where can contractual value be lost between entitlement and cash?" | "despite existing systems" implies a gap in other platforms that their owners haven't confirmed (v10, D1–D5) |
| "AP Suite / existing tools: capability to be validated"; "Finance One: role to be validated" | Kept as written | Already framed as to-be-validated |
| (new spoken line, slide 5) | "It's designed to complement existing Finance platforms, not replace them; exactly where it fits is what we'd validate with their owners." | States the positioning without a claim about other platforms |

## 6. After the verdict
1. Build the deck changes and the appendix. Check: Genpact brand check, PowerPoint render of every slide, independent visual review, the demo link opens the page.
2. Update `docs/pitch_script.md`: merged section 2, demo page cues, the ecosystem line. Keep the speaker notes matched to the script.
3. Timed rehearsal, then record.
4. Record the final commit hash and recording time in this plan.

## 7. Mentor verdict (2026-12-12)
**Verdict: A1, B1, C2, D1, E1.** All five recommendations approved.

**Wording changes, all applied:**

| Location | Wording |
|---|---|
| Slide 2, opportunity | $1B in billings × 1% planning assumption = $10M potential leakage to investigate |
| Slide 2, solution | AI extracts and explains. Deterministic rules reconcile and quantify. Finance validates and decides. |
| Slide 5, ecosystem | Designed to complement existing Finance platforms, not replace them. The precise integration points would be validated with platform owners. |
| Appendix A1 | Every step labelled **Built in PoC** or **Proposed for pilot** (also in A2) |

**Conditions, all met:**

| Condition | How it's met |
|---|---|
| Demo page: six screens, full screen, keyboard navigation, script hidden | Unchanged six screens; F for full screen; → / ← navigation; script hidden until N |
| Slide 5 keeps the three-part ask | Finance partner, platform-owner time, pilot sponsorship |
| Appendix A1–A4 only | A5 not in the deck; its answers stay in the script's *If asked* section |
| Meridian slide kept as a hidden fallback | Slide 3, hidden; in the show, type 3 + Enter |
| Timing 5:10–5:20 | About 660 spoken words (about 4:40), plus the switches |

**Controls, all observed:**
- No new financial claims.
- No suggestion that Finance validated or recovered the amount.
- No claim that existing platforms lack capabilities.
- No implication that pilot capabilities are built or production-ready: A1 and A2 label them, and A4 says so.

## 8. As built
| Item | Result |
|---|---|
| Deck | 5 pitch slides (slide 3 hidden) + appendix divider + A1–A4; Genpact brand check 11/11; every slide rendered through PowerPoint and checked visually; the Demo link on slide 2 opens `../HTML/demo_walkthrough.html` |
| Speaker notes | Match `docs/pitch_script.md` sentence for sentence |
| Merged slide 2 | Script trimmed by about 40 words to hold the timing target |
| Meridian slide | Corrected first period: Jun–Sep 2024 (4 lines), not just Sep 2024 |
| A3 figures | Recomputed from `data/output/line_results.csv`: 4 / 8 / 7 lines; 32,293 / 58,301 / 49,847 units; $0.00 / $43,725.75 / $38,382.19; total 15 lines, 108,148 units, $82,107.94 |

## 9. Work items
| # | Item | Owner | Status |
|---|---|---|---|
| 41 | Demo page replacing live app navigation | Builder | Done, approved |
| 42 | Mentor verdict on decisions A–E | Mentor | Done: A1, B1, C2, D1, E1 |
| 43 | Deck restructure and appendix, per the verdict | Builder | Done |
| 44 | Script update and timing | Builder | Done |
| 34, 40 | Rehearse and record (v11, v12) | Builder | Open |
