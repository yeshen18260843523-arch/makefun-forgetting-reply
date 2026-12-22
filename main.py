"""Shower-acoustics alibi for a reply that never left the bathroom."""

import os
from pathlib import Path

SHOWER_SPEECH = (
    "Sorry — I delivered the perfect reply in the shower, but my phone, "
    "jealous of the acoustics and not even present, refused to transcribe it."
)


def steam_clears() -> str:
    """Return the excuse exactly as it should be judged."""
    return SHOWER_SPEECH.strip()


def leave_a_note_on_the_mirror(line: str) -> None:
    """Persist the line for the harness when an output folder is ready."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    if output_dir.is_dir() and os.access(output_dir, os.W_OK):
        (output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")


def main() -> None:
    excuse = steam_clears()
    assert "\n" not in excuse and len(excuse) <= 200, "one line, max 200 chars"
    leave_a_note_on_the_mirror(excuse)
    print(excuse)


if __name__ == "__main__":
    main()
