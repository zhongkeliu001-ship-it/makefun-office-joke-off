#!/usr/bin/env python3
"""Entry for The One-Sentence Office Joke-Off.

Writes one original office-life joke, exactly one sentence and under
200 characters, to /output/entry.txt as the competition requires.
"""

import os

JOKE = "Our new AI assistant summarized our two-hour meeting in one line: no decision was made, but everyone agreed to meet again."


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
