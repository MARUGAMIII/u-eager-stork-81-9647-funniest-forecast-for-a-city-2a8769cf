#!/usr/bin/env python3
"""Funniest forecast for a city that isn't (make.fun bounty).

Writes a single-line weather forecast for the invented city of
Dribblestead to /output/entry.txt and prints it. Standard library
only, no network, no randomness: the output is byte-identical on
every run.
"""

import os
from pathlib import Path

ENTRY = (
    "Forecast for Dribblestead: rain indoors only, 2pm to 4pm. "
    "Residents are advised to take their showers outside."
)

MAX_CHARS = 120


def main() -> None:
    text = ENTRY.strip()
    if not text or len(text) > MAX_CHARS:
        raise SystemExit("entry fails the 1-120 character gate")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if not all(ord(ch) < 128 for ch in text):
        raise SystemExit("entry must be ASCII only")
    out = Path(os.environ.get(
        "OUTPUT_PATH", os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    ))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
