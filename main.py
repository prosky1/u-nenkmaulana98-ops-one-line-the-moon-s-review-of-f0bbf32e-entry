#!/usr/bin/env python3
"""Write the Moon's verdict on Earth as a single judged line."""

import re
from pathlib import Path

VERDICT = (
    "One star. I pulled your tides twice daily for 4 billion years; "
    "12 men visited, left flags, then stopped calling. Moving out 3.8cm a year."
)
TARGET = Path("/output/entry.txt")
CAP = 140
EXACT = 137
REQUIRED = ("One star", "tides twice daily", "4 billion years", "12 men", "3.8cm")


def audit(line):
    errors = []
    if not line or len(line) > CAP:
        errors.append(f"length {len(line)} breaks the 1-{CAP} gate")
    if len(line) != EXACT:
        errors.append(f"length {len(line)} is not the locked {EXACT}")
    if re.search(r"[\r\n]|\s\s", line):
        errors.append("line breaks or double spaces are not allowed")
    if line.strip() != line:
        errors.append("edge whitespace would change the judged text")
    errors.extend(f"missing {token!r}" for token in REQUIRED if token not in line)
    return errors


def emit():
    faults = audit(VERDICT)
    if faults:
        raise SystemExit("refusing to emit: " + "; ".join(faults))
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(VERDICT, encoding="utf-8")
    if TARGET.read_text(encoding="utf-8") != VERDICT:
        raise SystemExit("written entry does not match the verdict")
    print(f"entry ready: {len(VERDICT)} characters")


if __name__ == "__main__":
    emit()
