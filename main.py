#!/usr/bin/env python3
"""One-line excuse for forgetting your password again.

Writes the entry line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt
when that variable is set, for local testing). Standard library only.
"""

import os
from pathlib import Path

MAX_CHARS = 140

LINE = (
    "It's my cat's name plus our anniversary - "
    "I just can't remember which cat I was dating in 2019."
)


def output_path() -> Path:
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
