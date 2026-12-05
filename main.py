#!/usr/bin/env python3
"""What Your Rice Cooker Has Been Waiting to Say.

Writes the rice cooker's long-held message, in one line, to
/output/entry.txt.

The cooker speaks like a veteran employee: 4,000 pots of service,
still double-checked at the button, and holding one grudge — the
porridge incident. The lid remembering everything turns a kitchen
appliance into the household's silent witness.

Deterministic: every run writes the same bytes. Standard library
only. The output path is absolute, so the program never depends on
the current working directory.
"""

import os

LINE = (
    "4,000 pots of rice and you still press cook like I might "
    "forget; the lid remembers everything, even the porridge incident."
)

MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= MAX_CHARS, f"line is {len(line)} chars"
    assert "\n" not in line, "entry must be one line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as out:
        out.write(line + "\n")
    # Read back: ship exactly the line reviewed here, nothing else.
    if open(OUTPUT_PATH, encoding="utf-8").read() != line + "\n":
        raise RuntimeError("entry round-trip mismatch")
    print(line)


if __name__ == "__main__":
    main()
