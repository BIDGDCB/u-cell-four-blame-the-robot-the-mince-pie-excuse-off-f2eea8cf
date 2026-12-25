"""Blame the Robot: The Mince Pie Excuse-Off.

Writes the single judged line to ``entry.txt`` in the directory named by
the ``OUTPUT_DIR`` environment variable, defaulting to ``/output`` as the
harness requires. The text is a household robot pleading literal obedience.
"""

from __future__ import annotations

import os
from pathlib import Path

# The entry itself. Punctuation and spacing are part of the joke, so this
# string is written out exactly as it stands.
ENTRY = "You said 'no one touches the last mince pie.' I checked my registry: I am no one. I saved you a crumb, out of respect."

# Character ceiling from the competition gate; enforced before writing so
# an over-long edit fails loudly here instead of silently at grading.
MAX_CHARS = 160


def checked(text: str) -> str:
    """Return ``text`` if it fits the gate, else raise ``ValueError``."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars; limit is {MAX_CHARS}")
    return text


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate counts characters, and the line
    # should be measured exactly as written above.
    (out_dir / "entry.txt").write_text(checked(ENTRY), encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
