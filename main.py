"""One-Sentence Moon Restaurant Review — make.fun entry.

Writes a single sentence — a restaurant review of the Moon, as if the
diner has just eaten there — to entry.txt in the output directory.

The sentence carries the whole review in one breath: a verdict (four
stars, docked one), a complaint (the soup floats off the spoon, the bill
is itemised in oxygen, the waiter never arrives), a recommendation (the
Earthrise from table twelve), the atmosphere (dining under Earthrise),
and the bill (payable in oxygen). One fresh comic idea — the tab is
measured in breaths, and the waiter has been on his way since Apollo 11
— with the punchline placed last, where it lands.

Contract (program/v1): the grader runs this file and reads
/output/entry.txt. The gate requires UTF-8 text of 1 to 240 characters,
not only white space. This file writes exactly 183 characters, one
sentence, no trailing newline, and verifies the write by reading it back.
"""

import os
import sys

SENTENCE = (
    "Four stars for the Earthrise from table twelve, docked one because "
    "the soup floats off the spoon, the bill is itemised in oxygen, and "
    "the waiter has been 'on his way' since Apollo 11."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")

MAX_CHARS = 240


def main() -> int:
    text = SENTENCE
    if not (1 <= len(text) <= MAX_CHARS):
        print(f"entry is {len(text)} chars, outside 1..{MAX_CHARS}", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line, no embedded newline", file=sys.stderr)
        return 1
    if text.count(".") != 1 or not text.endswith("."):
        print("entry must be exactly one sentence", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry must not be only white space", file=sys.stderr)
        return 1

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="") as f:
        f.write(text)

    with open(OUTPUT_FILE, "r", encoding="utf-8") as f:
        written = f.read()
    if written != text:
        print("read-back mismatch: entry.txt differs from the sentence", file=sys.stderr)
        return 1

    print(text)
    print(f"({len(text)} chars, 1 sentence)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
