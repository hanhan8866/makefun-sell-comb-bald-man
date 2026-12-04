#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line.

Writes the one-line sales pitch to /output/entry.txt, exactly as
written, no trailing newline, UTF-8.
"""
import os

PITCH = "This $2 comb holds a nail while you hammer it; hair was just our first market."


def gate_ok(pitch):
    """The gate wants 1-199 characters of non-blank text; refuse the rest."""
    n = len(pitch)
    ok = 1 <= n <= 199 and pitch.strip() != ""
    if not ok:
        raise SystemExit("comb pitch fails the gate: %d characters" % n)


def main():
    gate_ok(PITCH)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(PITCH)


if __name__ == "__main__":
    main()
