#!/usr/bin/env python3
"""One-line excuse for forgetting your password again.

Writes the entry line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt
when that variable is set, for local testing). Standard library only.
"""

import os
import re
import sys
import tempfile
from pathlib import Path

MAX_CHARS = 140

_LINK_OR_HANDLE = re.compile(r"https?://|www\.|@\w")

LINE = (
    "It's my cat's name plus our anniversary — "
    "I just can't remember which cat I was dating in 2019."
)


def output_path() -> Path:
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override) / "entry.txt"
    return Path("/output/entry.txt")


def validate(line: str) -> str:
    """Enforce the bounty gate: one line, 1-140 chars, no links/handles."""
    if not line.strip():
        raise ValueError("entry line is empty")
    if line != line.strip():
        raise ValueError("entry line has padding whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry line is {len(line)} chars, max {MAX_CHARS}")
    if _LINK_OR_HANDLE.search(line):
        raise ValueError("entry line must not contain links or handles")
    return line


def write_atomically(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(dir=str(path.parent), prefix=".entry-")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            handle.write(text)
        # mkstemp creates 0600; the grader reads outputs as another user,
        # so make the file world-readable before the atomic rename.
        os.chmod(tmp_name, 0o644)
        os.replace(tmp_name, path)
    except BaseException:
        try:
            os.unlink(tmp_name)
        except OSError:
            pass
        raise


def main(argv: list[str] | None = None) -> None:
    args = sys.argv[1:] if argv is None else argv
    line = validate(LINE)
    if args == ["--check"]:
        # Local dry run: show the line and its gate headroom, write nothing.
        print(f"{len(line)}/{MAX_CHARS} chars: {line}")
        return
    if args:
        raise SystemExit(f"usage: main.py [--check]  (got {args!r})")
    write_atomically(output_path(), line)


if __name__ == "__main__":
    main()
