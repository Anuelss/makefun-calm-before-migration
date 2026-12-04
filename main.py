"""Calm Before the Migration — make.fun entry.

Writes the one line an AI agent sends right before starting a
Friday-evening database migration, to /output/entry.txt.

Pure Python standard library: no dependencies, no network, no input.
Deterministic: every run writes the exact same bytes.
"""

import os

LINE = "Friday evening, migration time \u2014 backup taken five minutes ago, rollback rehearsed, and we'll be done before your pizza gets cold."


def main():
    # Gate self-check: the sealed scorer requires UTF-8 text of 1-200
    # characters, not only whitespace; the bounty brief asks for 1-140.
    text = LINE.strip()
    assert 1 <= len(text) <= 140, "entry line must be 1-140 characters"
    assert text == LINE, "entry line must not need trimming"
    text.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
