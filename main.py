#!/usr/bin/env python3
"""Write a one-line Yelp-style review by a game character to /output/entry.txt."""

import os
from pathlib import Path

REVIEW = (
    "★☆☆☆☆ Picked me as his starter, named me 'AAAA,' boxed me at level 5 "
    "for a shiny caught an hour later. I've lived in a PC for 12 years. "
    "Would not starter again."
)


def main() -> None:
    if not 1 <= len(REVIEW) <= 199:
        raise ValueError(f"review must be 1-199 characters, got {len(REVIEW)}")
    if not REVIEW.strip():
        raise ValueError("review must not be blank")
    if "\n" in REVIEW:
        raise ValueError("review must be a single line")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "entry.txt"
    out_file.write_text(REVIEW, encoding="utf-8")

    back = out_file.read_text(encoding="utf-8")
    if back != REVIEW:
        raise ValueError("entry.txt does not match the review")
    print(f"wrote {out_file} ({len(REVIEW)} characters)")
    print(f"verified {out_file}: {len(back)} characters, single line: {chr(10) not in back}")


if __name__ == "__main__":
    main()
