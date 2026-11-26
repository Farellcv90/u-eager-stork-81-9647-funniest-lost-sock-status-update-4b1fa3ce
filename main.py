#!/usr/bin/env python3
"""Funniest Lost Sock Status Update.

One status update, at most 120 characters, in the voice of a lost sock:
the sock ended up in the mailbox, decided it is now legally the house,
and refuses to pay any of the bills. No dryer, no lint, no dog, no
missing-partner joke — the punchline lands in the last few words.
"""

import os

ENTRY = (
    "Day 14 in the mailbox. I am now legally the house. "
    "The bills keep coming and I pay none of them."
)


def validate_entry(text):
    """Return the entry if it is one non-blank line of 1-120 chars."""
    if not text.strip():
        raise SystemExit("entry must not be blank")
    text.encode("utf-8")
    if not 1 <= len(text) <= 120:
        raise SystemExit(f"entry must be 1-120 chars, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    return text


def main():
    text = validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"entry ({len(text)} chars): {text}")


if __name__ == "__main__":
    main()
