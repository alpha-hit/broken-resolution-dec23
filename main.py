#!/usr/bin/env python3
"""The Resolution I Already Broke: One Funny Line.

One original funny line of at most 160 characters: the New Year's
resolution the writer already broke, and how they broke it.

Three original candidates were drafted:
  1. I resolved to stop apologizing when it's not my fault, then at
     12:04 a.m. said sorry to the automatic door for making it open,
     and sorry for saying sorry.
  2. I resolved to stop treating my houseplant like a coworker, then at
     12:05 gave the fern a performance review for quiet-quitting winter.
  3. I resolved to stop checking whether the fridge light goes off, then
     at 12:02 left my phone inside filming the cheese in the dark.

Candidate 1 is the entry: the most relatable resolution, the most
specific breach (four minutes in, apologising to a door for doing its
one job), and a second punchline stacked on the first, because the
apology itself gets an apology.
"""

import os
from pathlib import Path

LINE = (
    "I resolved to stop apologizing when it's not my fault, then at "
    "12:04 a.m. said sorry to the automatic door for making it open, "
    "and sorry for saying sorry."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} characters, limit is 160"
    assert "\n" not in LINE, "entry must be a single line"
    assert not (LINE.startswith('"') and LINE.endswith('"')), (
        "no quotation marks around the whole line"
    )
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
