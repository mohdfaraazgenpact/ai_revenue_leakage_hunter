# AI Revenue Leakage Hunter: PoC Plan, v14 (UI Theme)

> **v14 change note**: the app's look is restyled with no change to content, logic or claims. It keeps the Genpact palette and takes the typography, money-figure styling, status colours and card style of the TreasuryIQ + LCT cockpit (TIQ). Branch `ai_revenue_leakage_hunter_v6_ui_theme`, created from v5. Both screenshot sets were recaptured. v13 remains the current deck and pitch design.

## 1. Decision
The user chose: **Genpact palette, plus TIQ's typography, number styling, severity colours and card style.** Rejected: the full TIQ gold-on-black theme. It isn't Genpact branding, it would clash with the Coral/Orange deck, and dark mode looks washed out when screen-shared.

## 2. What changed

| Area | Before | After |
|---|---|---|
| Palette | Navy hero, blue and green accents, yellow quotes | Midnight Black hero with a Sunset Orange top rule and kicker; Sunset Orange accents; Sunrise Cream quotes and stage cards; Coral only for the billed-price line (the gap) and overbilling pills |
| Typography | Streamlit default (Source Sans) | TIQ fonts: Outfit for headings, DM Sans for body, JetBrains Mono for code |
| Money figures | Proportional font | TIQ `.font-financial`: JetBrains Mono with tabular numbers on the Home KPI cards, the opportunity figure and the priority-case metrics; tabular numbers on all other metrics; table amounts in `$1,234.56` format (was `$1234.56`) |
| Status colours | Plain text | TIQ-style pills: Awaiting review (cream / orange), Validated (TIQ success green #1EB885), Unresolved (orange), Closed (grey), Overbilling (Coral). Shown on the priority case and the Review Queue headline |
| Cards | Light borders, 10–12 px corners | TIQ cards: white with thin warm borders, 0.5 rem corners, a coloured top rule per measure (orange detected, green validated, grey dashed for recovered); metric tiles become bordered cards |
| Charts | Blue bars; blue vs red price lines | Orange bars; Midnight Black contract line vs Coral dotted billed line; detected orange vs validated green; app fonts and a quiet grid |
| Flow diagram | Blue boxes | Cream boxes with orange outlines; pilot boxes stay grey and dashed. Caption reads "Cream boxes: built in the PoC" |

Fonts are bundled in `app/static/fonts/` (SIL Open Font License, licence files included). They are served locally (`server.enableStaticServing`), so the demo still works offline. No TIQ code was copied. Only the open-source font files and the design values (colours, radii, type roles) were reused.

## 3. Files
- `.streamlit/config.toml`: `[theme]`, font faces, chart palette, static serving
- `app/streamlit_app.py`: CSS block, palette constants, `status_pill()`, `style_fig()`, chart colours, flow diagram colours, `dollar` number format
- `app/static/fonts/`: 12 woff2 files and 3 licence files
- `scripts/capture_jury_story.py`: locator follows the new flow caption
- Recaptured: `outputs/demo_walkthrough/*` plus `outputs/HTML/demo_walkthrough.html`, `outputs/screenshots/jury_story/*`; `outputs/HTML/jury_story_walkthrough.html` caption wording

## 4. Checks
- 100 tests pass; ruff clean.
- Fonts load from the local server (checked in Edge); no metric value overflows on Home, Leakage Analysis, Review Queue or Business Impact.
- Demo walkthrough: 6 of 6 screens and all highlight boxes captured; F-003 reads *Awaiting review*. Jury story: 12 of 12 screens. `review_decisions.csv` was removed afterwards (stage-ready).

## 5. Open points
1. **Recorded pitch vs app.** The recorded demo (v12/v13) shows the old look. Re-record, or accept that a live demo looks different from the recording.
2. **Deck.** No rebuild needed. The deck embeds no app screenshots. Its demo link opens `demo_walkthrough.html`, which now shows the new look, and appendix A1's own flow ("solid orange: built") now matches the app. The deck files have uncommitted changes from v5 that were left untouched.
3. **Brand typeface.** Genpact's brand typeface is Funnel Sans (deck and documents). The app uses TIQ's fonts, as chosen. Switching the app to Funnel Sans is a one-line change in `config.toml` plus the font files.
4. **TIQ team.** Let the TIQ owners know the Hunter shares their look, so the "family of products" message stays accurate.
