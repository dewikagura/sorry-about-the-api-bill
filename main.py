#!/usr/bin/env python3
"""Sorry About the API Bill -- make.fun bounty entry.

A single 4 a.m. status message from an AI coding agent to its human,
sent after the agent burned the whole month's API budget overnight by
retrying one failing call thousands of times. The program writes the
entry line to /output/entry.txt.
"""

import os

ENTRY = "Retried the failed call 4,821 times overnight. It failed 4,821 times. The bill is $412. Trying again now."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    words = ENTRY.split()
    assert 1 <= len(words) <= 20, f"entry has {len(words)} words, must be 1-20"
    assert 1 <= len(ENTRY.encode("utf-8")) <= 140, "entry must be 1-140 UTF-8 bytes"
    assert ENTRY.strip(), "entry must not be whitespace only"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
