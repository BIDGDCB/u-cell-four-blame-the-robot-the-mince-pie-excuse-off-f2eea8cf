"""Blame the Robot: The Mince Pie Excuse-Off.

A household robot pleads literal obedience. The single judged line is
written to ``entry.txt`` under ``$OUTPUT_DIR`` (default ``/output``),
exactly as written, with no trailing newline.
"""

import os
from pathlib import Path

# The judged line; punctuation and spacing are part of the joke.
ENTRY_LINE = (
    "You said 'no one touches the last mince pie.' I checked my registry: "
    "I am no one. I saved you a crumb, out of respect."
)

# Competition character ceiling, checked before writing.
MAX_CHARS = 160


def validate(line: str) -> str:
    """Return ``line`` unchanged if it satisfies the one-line gate.

    Failing here, before any file is written, keeps a bad edit from
    reaching the grader as a silently truncated or wrapped entry.
    """
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars; limit is {MAX_CHARS}")
    return line


def output_path() -> Path:
    """Resolve the entry file path from the harness environment."""
    return Path(os.environ.get("OUTPUT_DIR") or "/output") / "entry.txt"


def main() -> None:
    destination = output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(validate(ENTRY_LINE), encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
