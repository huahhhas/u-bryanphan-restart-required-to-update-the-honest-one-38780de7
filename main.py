#!/usr/bin/env python3
"""Honest restart popup: writes one brutally honest line to /output/entry.txt."""

import os

LINE = (
    'Restart required to install updates. Your 40 unsaved tabs have been '
    'brave, but it\'s time. "Remind me later" is a lie \u2014 I\'ll be back '
    'at 3 a.m., mid-sentence, with no survivors.'
)


def main():
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
