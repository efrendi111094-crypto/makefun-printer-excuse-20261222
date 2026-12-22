"""One-line printer excuse: page 47, 8:58, a grudge against recycled paper."""

import os
from pathlib import Path

# The printer speaks in first person. Concrete petty details carry the joke:
# the exact page, the exact minute before the deadline, the coffee-ringed
# sheet it was fed, and a cyan cartridge it has sworn was empty since March.
# The punchline lands in the back half: it wanted witnesses.
LINE = (
    "Page 47, 8:58, two minutes to deadline: I ate the bent, coffee-ringed "
    "'recycled' sheet on purpose — cyan's been 'empty' since March and I "
    "demanded witnesses."
)
# Scene check: the jam happens at page 47 with two minutes left, so the
# excuse reads as a confession made in front of the whole office queue.
# The 160-char cap keeps it to one breathless sentence, no extra pleading.
assert len(LINE) <= 160, f"printer excuse over 160 chars: {len(LINE)}"
assert LINE == LINE.strip() and "  " not in LINE
MAX_CHARS = 160


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    assert "\n" not in LINE
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
