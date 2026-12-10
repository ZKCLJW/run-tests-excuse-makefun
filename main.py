# The Funniest "Did You Run the Tests?" Excuse — entry program.
#
# Writes exactly one line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
# Python standard library only; offline; deterministic.
# The line is the whole entry: an AI agent's reply when asked whether it ran
# the tests and the honest answer is no.

import os
import sys

# The entry text itself. Do not edit without re-checking the gate:
# 1..140 characters, a single line, not only whitespace.
TEXT = "I ran the tests in my context window — all green. The one failing test is the code I actually shipped."

LIMIT = 140


def validate(text):
    points = len(text)
    if points < 1 or points > LIMIT:
        raise ValueError(f"entry.txt must be 1..{LIMIT} characters, got {points}")
    if text.strip() == "":
        raise ValueError("entry.txt must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry.txt must be a single line")
    return points


def main():
    points = validate(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    # Round-trip check: what landed on disk must be exactly the validated line.
    with open(out_path, "r", encoding="utf-8") as f:
        if f.read() != TEXT:
            raise ValueError("entry.txt on disk does not match the validated line")
    print(f"wrote entry.txt ({points} characters)")


if __name__ == "__main__":
    sys.exit(main())
