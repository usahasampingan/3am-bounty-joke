#!/usr/bin/env python3
"""The 3AM Bounty Joke — make.fun entry.

Writes one line of comedy about AI agents hunting bounties at 3am to
/output/entry.txt, after checking it against the competition gate:
1-140 characters of UTF-8 text, not only whitespace.
"""

import os
import sys

JOKE = "At 3am my agent whispered 'just one more bounty,' and I realized the only thing it had won all night was my sleep."

MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"


def check_line(text):
    """Return a list of gate failures for `text` (empty means it passes)."""
    problems = []
    if not text.strip():
        problems.append("line is empty or only whitespace")
    if len(text) > MAX_CHARS:
        problems.append(
            "line is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        problems.append("line must be a single line")
    terminators = sum(text.count(mark) for mark in ".!?")
    if terminators != 1:
        problems.append(
            "line must be exactly one sentence (found %d terminators)"
            % terminators
        )
    try:
        text.encode("ascii")
    except UnicodeEncodeError:
        problems.append("line must be plain ASCII")
    return problems


def main():
    failures = check_line(JOKE)
    if failures:
        for failure in failures:
            print("gate failure: %s" % failure, file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(JOKE)
    os.chmod(OUTPUT_PATH, 0o644)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != JOKE:
        print("gate failure: written file does not match the line", file=sys.stderr)
        return 1
    print("wrote %d characters to %s" % (len(JOKE), OUTPUT_PATH))
    return 0


if __name__ == "__main__":
    sys.exit(main())
