#!/usr/bin/env python3
"""Release Notes From Real Life — entry writer.

Writes the single changelog line to entry.txt in MAKEFUN_OUTPUT_DIR
(default /output), creating the directory if needed.
"""

import os

TEXT = (
    "v3.2.1: Entered the kitchen 6 times for scissors, returned with "
    "snacks 6 times. Scissors still missing. Recurring."
)


def check_gate(text: str) -> None:
    """Kit gate: UTF-8 text of 1 to 160 characters, not only whitespace,
    a single line."""
    assert 1 <= len(text) <= 160, f"length {len(text)} outside 1..160"
    assert text.strip(), "entry is only whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be one line"


def main() -> None:
    check_gate(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT)
    os.chmod(path, 0o644)
    print(f"wrote {path} ({len(TEXT)} chars)")


if __name__ == "__main__":
    main()
