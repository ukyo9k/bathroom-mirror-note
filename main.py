"""Write one bathroom-mirror note to /output/entry.txt.

The note's beats, in order:
1. "Morning, gorgeous." -- the compliment comes first, before any
   complaint, so the reader is greeted rather than scolded.
2. Two tiny, specific domestic grievances -- snoring like a chainsaw
   and leaving the toothpaste cap off. The second one belongs to this
   exact mirror, which is what makes it feel like a real note found
   here rather than a greeting card.
3. "coffee's made anyway" -- the turn: care shown as an action, not
   just declared, and the word "anyway" carries the dry humour.
4. "I'd still pick you." -- closes warmer and more personal than a
   generic sign-off; the grievances become evidence of choosing
   someone daily, flaws and all.
"""

import os

# An em dash before "coffee's" gives the turn a visible pause, so the
# joke lands at a glance on a sticky note rather than needing a re-read.
NOTE = (
    "Morning, gorgeous. You snored like a chainsaw and left the "
    "toothpaste cap off — coffee's made anyway. I'd still pick you."
)


def main() -> None:
    assert "\n" not in NOTE and "\r" not in NOTE, "note must be one line"
    assert 1 <= len(NOTE) <= 140, f"note must be 1-140 chars, got {len(NOTE)}"
    assert NOTE.strip(), "note must not be only whitespace"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(NOTE)

    with open("/output/entry.txt", "r", encoding="utf-8", newline="") as fh:
        written = fh.read()
    assert written == NOTE, "entry.txt does not match the note exactly"
    print(f"Wrote {len(written)}-character note to /output/entry.txt")


if __name__ == "__main__":
    main()
