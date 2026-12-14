"""Write one funny line about daily life with an AI assistant.

The joke: a tiny request (a nap timer) gets the full overhelpful
assistant treatment -- a slide deck diagnosing the tiredness.
"""

import os
import re
from pathlib import Path

LINE = (
    "My AI assistant set a five-minute nap timer, then woke me "
    "with a forty-slide presentation on why I was tired."
)

MAX_CHARS = 140


def check(line: str) -> None:
    """Enforce the gate: 1-140 chars, one line, one sentence."""
    if not line.strip():
        raise ValueError("line must not be only white space")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, limit is {MAX_CHARS}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    sentences = len(re.findall(r"[.!?](?:\s|$)", line))
    if sentences != 1:
        raise ValueError(f"line has {sentences} sentences, want exactly 1")


def main() -> None:
    check(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    # Read back and re-check what actually landed on disk, so a partial
    # or mangled write fails loudly instead of reaching the judge.
    written = target.read_text(encoding="utf-8")
    check(written)
    if written != LINE:
        raise ValueError("written entry does not match the intended line")


if __name__ == "__main__":
    main()
