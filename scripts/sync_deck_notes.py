"""Copy the speaker notes from docs/speaker_notes.md (the canonical text) into the deck.

Writes only the notes pages of slides 1-8; slide content is never touched. Slide 4 (hidden fallback)
gets the demo walkthrough lines without the key-press cues.

    python scripts/sync_deck_notes.py           # write the notes into the deck
    python scripts/sync_deck_notes.py --check   # exit 1 if the deck notes differ

Needs python-pptx (not in the project requirements). Close the deck in PowerPoint first.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

from pptx import Presentation

ROOT = Path(__file__).resolve().parents[1]
NOTES_MD = ROOT / "docs" / "speaker_notes.md"
DECK = ROOT / "outputs" / "deck" / "AI_Revenue_Leakage_Hunter_pitch.pptx"

FALLBACK_HEAD = (
    "[HIDDEN FALLBACK. Skipped in the slide show. Use it only if the demo page fails. "
    "In the slide show type 4 and press Enter, then say these lines over it.]"
)
FALLBACK_TAIL = "[Then press → for slide 5.]"


def plain(md: str) -> str:
    """Markdown body -> presenter-view text: cues as [..], no emphasis markers, single blank lines."""
    md = re.sub(r"\*\[([^\]]*)\]\*", r"[\1]", md)
    md = re.sub(r"\*\*([^*]+)\*\*", r"\1", md)
    md = re.sub(r"\*([^*]+)\*", r"\1", md)
    md = md.replace("`", "")
    return re.sub(r"\n{3,}", "\n\n", md).strip()


def load_notes() -> dict[int, str]:
    text = NOTES_MD.read_text(encoding="utf-8")
    sections = re.split(r"^## ", text, flags=re.M)[1:]
    notes: dict[int, str] = {}
    for sec in sections:
        head, body = sec.split("\n", 1)
        m = re.match(r"Slide (\d+) · .*\((.+)\)\s*$", head)
        if m:
            n, timing = int(m.group(1)), m.group(2)
            notes[n] = f"[about {timing}]\n\n{plain(body)}"
        elif head.startswith("Demo walkthrough"):
            lines = []
            for para in body.strip().split("\n\n"):
                if para.startswith("*Before you start") or para.startswith("**Screen"):
                    continue
                para = re.sub(r"\*\[→[^\]]*\]\*\s*", "", para).strip()
                para = re.sub(r"\*\[ALT\+TAB[^\]]*\]\*", "", para).strip()
                if para:
                    lines.append(plain(para))
            notes[4] = "\n\n".join([FALLBACK_HEAD, *lines, FALLBACK_TAIL])
    missing = set(range(1, 9)) - notes.keys()
    if missing:
        sys.exit(f"speaker_notes.md has no section for slide(s) {sorted(missing)}")
    for n, t in notes.items():
        if ":" in t:
            sys.exit(f"slide {n} notes contain a colon")
    return notes


def deck_notes(prs) -> dict[int, str]:
    out = {}
    for i, s in enumerate(prs.slides, 1):
        if i <= 8:
            out[i] = s.notes_slide.notes_text_frame.text.strip() if s.has_notes_slide else ""
    return out


def main() -> int:
    want = load_notes()
    prs = Presentation(str(DECK))
    have = deck_notes(prs)
    diff = [n for n in sorted(want) if have.get(n, "").replace("\r", "") != want[n]]
    if "--check" in sys.argv:
        print("deck notes match speaker_notes.md" if not diff else f"differ on slides {diff}")
        return 1 if diff else 0
    for n in diff:
        prs.slides[n - 1].notes_slide.notes_text_frame.text = want[n]
    if diff:
        prs.save(str(DECK))
    print(f"updated notes on slides {diff}" if diff else "already in sync")
    return 0


if __name__ == "__main__":
    sys.exit(main())
