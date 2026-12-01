#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line.

Writes the one-line pitch to ``<output dir>/entry.txt``.

Deterministic: the pitch is a fixed constant. No wall-clock time, no
randomness, no network, no input files -- every run writes byte-identical
output. Run with no arguments; exits 0.
"""

import os

PITCH = (
    "Every penguin proposes with a pebble. This glacier cube is ten thousand "
    "years old, one of one \u2014 propose with it and she will say yes before "
    "it melts, which is more than your pebble ever did."
)


def main() -> int:
    # The sealed gate accepts 1-199 characters, not only white space:
    # refuse to write a line that could never be valid.
    if not 1 <= len(PITCH) <= 199 or not PITCH.strip():
        raise SystemExit("pitch must be 1-199 non-blank characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(PITCH + "\n")
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
