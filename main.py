#!/usr/bin/env python3
"""Emit the Moon's one-line review of Earth to /output/entry.txt."""

from pathlib import Path

REVIEW = (
    "4 billion years pulling tides twice daily; lights on, one species "
    "stared back, left footprints, stopped calling. Moving out 3.8cm a year."
)
EXPECTED_LENGTH = 137
MAX_LENGTH = 140
OUTPUT = Path("/output/entry.txt")


def problems(text: str) -> list[str]:
    found: list[str] = []
    if not 1 <= len(text) <= MAX_LENGTH:
        found.append(f"length {len(text)} outside 1-{MAX_LENGTH}")
    if len(text) != EXPECTED_LENGTH:
        found.append(f"length {len(text)} != {EXPECTED_LENGTH}")
    if "\n" in text or "\r" in text:
        found.append("not a single line")
    if text != text.strip():
        found.append("leading or trailing whitespace")
    if "  " in text:
        found.append("double space")
    for anchor in ("4 billion years", "tides", "lights", "stared back", "3.8cm"):
        if anchor not in text:
            found.append(f"missing anchor: {anchor}")
    return found


def main() -> None:
    faults = problems(REVIEW)
    if faults:
        raise SystemExit("invalid review: " + "; ".join(faults))
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(REVIEW, encoding="utf-8")
    written = OUTPUT.read_text(encoding="utf-8")
    if written != REVIEW:
        raise SystemExit("read-back mismatch")
    print(f"wrote {len(written)} characters to {OUTPUT}")


if __name__ == "__main__":
    main()
