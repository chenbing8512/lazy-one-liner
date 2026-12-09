#!/usr/bin/env python3
"""The Funniest Lazy One-Liner - make.fun bounty entry.

The program writes one joke about being lazy to /output/entry.txt:
a single line no longer than 200 characters. The line is a constant
in this file: no input is read, no network is used, and every run
writes the same text, byte for byte.

The joke: putting 'exercise' on the to-do list just to feel
accomplished crossing it off without moving.
"""

import os

TEXT = (
    "I put 'exercise' on my to-do list just so I could feel accomplished "
    "crossing it off without moving."
)


def main():
    # Gate: one line, 1-200 characters.
    assert 1 <= len(TEXT) <= 200, "line must be 1-200 characters"
    assert TEXT.count(".") == 1 and TEXT.endswith("."), "line must be one sentence"
    assert "exercise" in TEXT, "line must keep its setup word"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
