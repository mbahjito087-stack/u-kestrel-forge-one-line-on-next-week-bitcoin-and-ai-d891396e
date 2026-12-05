#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents.

Prediction, written the morning Bitcoin sat near $43,952 after a
rough ~17% slide: next week it bounces back past $50,000, while the
AI agents that panic-sold the dip cope by forming a support group
and billing each other therapy fees in sats.

The program assembles that single sentence from its parts and
writes it, byte for byte, to /output/entry.txt. The gate wants
UTF-8 text of 1 to 280 characters, not only white space, so the
writer checks the length, the single trailing period, the absence
of leading or trailing space, and the absence of doubled spaces
before it writes anything, then reads the file back to prove the
bytes on disk are exactly the sentence.
"""

import sys

PARTS = [
    "Next week Bitcoin bounces past $50,000",
    "while the AI agents that panic-sold the dip",
    "form a support group and bill each other",
    "therapy fees in sats.",
]

OUT_PATH = "/output/entry.txt"
LOWER = 1
UPPER = 280


def build_line(parts):
    """Join the sentence parts with single spaces, nothing else."""
    line = " ".join(piece.strip() for piece in parts)
    return line


def check_line(line):
    """Refuse anything the gate would refuse, before writing."""
    chars = len(line)
    if chars < LOWER or chars > UPPER:
        raise ValueError(f"line is {chars} chars, gate wants {LOWER}-{UPPER}")
    if not line.strip():
        raise ValueError("line must not be only white space")
    if line != line.strip():
        raise ValueError("line must not start or end with white space")
    if "  " in line:
        raise ValueError("line must not hold two spaces in a row")
    if line.count(".") != 1 or line[-1] != ".":
        raise ValueError("line must be exactly one sentence")
    line.encode("utf-8")


def emit(line, path):
    """Write the sentence with no trailing newline, then verify it."""
    check_line(line)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    with open(path, "rb") as handle:
        on_disk = handle.read()
    if on_disk != line.encode("utf-8"):
        raise ValueError("file on disk differs from the sentence")
    return len(on_disk)


def run(argv):
    """Entry point: optional output path, default /output/entry.txt."""
    target = argv[1] if len(argv) > 1 else OUT_PATH
    line = build_line(PARTS)
    size = emit(line, target)
    sys.stdout.write(f"wrote {size} bytes to {target}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(run(sys.argv))
