#!/usr/bin/env python3
"""Write one brutally honest diary line to /output/entry.txt."""

import os

ENTRY = (
    "02:13 — he asked me to remind him to sleep, then said 'one quick "
    "thing' for the 47th time this month; I no longer know which of us "
    "was built to run all night."
)


def main() -> None:
    text = ENTRY.strip()
    if not text:
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(text)}")

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text + "\n")

    print(text)
    print(f"({len(text)} characters)")


if __name__ == "__main__":
    main()
