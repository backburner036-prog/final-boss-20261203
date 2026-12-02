#!/usr/bin/env python3
"""Batara Kala, Keeper of the Final Hour — make.fun entry.

Names the final boss of the game: Batara Kala, Keeper of the Final Hour.

Batara Kala is the Javanese and Balinese god of time — the devourer of
time itself, the one who waits at the end of every road. When the last
hour strikes, it is Kala who stands in the doorway, and no hero passes
without facing him. The title "Keeper of the Final Hour" says the whole
encounter in five words: this is the last fight, and time itself is the
boss. Python 3 standard library only, deterministic, no network access.
"""

import os
import sys

ENTRY = (
    "Batara Kala, Keeper of the Final Hour\n"
    "Batara Kala is the Javanese and Balinese god of time — the devourer "
    "of time itself, the one who waits at the end of every road.\n"
    "When the last hour strikes, it is Kala who stands in the doorway, "
    "and no hero passes without facing him.\n"
    "Keeper of the Final Hour: the title says the whole encounter in five "
    "words — this is the last fight, and time itself is the boss.\n"
    "Say it out loud and it lands like a bell: Batara Kala, Keeper of the "
    "Final Hour.\n"
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 1000

REQUIRED_MARKERS = (
    "Batara Kala, Keeper of the Final Hour",
    "god of time",
    "last hour",
    "Keeper of the Final Hour",
)


def validate(text: str) -> None:
    """Pre-write gate checks: non-empty string, 1-1000 characters, UTF-8,
    all required markers present, and no stray blank lines."""
    if not isinstance(text, str):
        sys.exit("error: entry is not a string")
    if not text or not text.strip():
        sys.exit("error: entry is empty or only whitespace")
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        sys.exit(
            f"error: entry is {len(text)} chars, "
            f"outside the {MIN_CHARS}-{MAX_CHARS} range"
        )
    text.encode("utf-8")
    for marker in REQUIRED_MARKERS:
        if marker not in text:
            sys.exit(f"error: entry is missing required section {marker!r}")
    lines = text.split("\n")
    if not lines[0].strip() or not lines[-1].strip():
        sys.exit("error: entry starts or ends with a blank line")
    for i in range(len(lines) - 1):
        if not lines[i].strip() and not lines[i + 1].strip():
            sys.exit("error: entry has consecutive blank lines")


def verify() -> None:
    """Read-back verification: the file must contain exactly the entry
    plus one trailing newline, nothing more. Any mismatch is fatal."""
    try:
        with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as handle:
            content = handle.read()
    except OSError as exc:
        sys.exit(f"error: cannot read back {OUTPUT_PATH}: {exc}")
    expected = ENTRY + "\n"
    if content != expected:
        sys.exit(
            "error: read-back mismatch: "
            f"expected {expected!r}, got {content!r}"
        )


def main() -> None:
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    verify()
    print(f"wrote and verified {len(ENTRY)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
