#!/usr/bin/env python3
"""The Funniest One-Line Thing Your Laptop Said Before Dying.

Writes exactly one line (1-120 characters) to /output/entry.txt, with a
local output/entry.txt fallback when /output is unavailable. Pure Python
standard library only; no dependencies, no network access.
"""

import os

LINE = (
    "Tell my unsaved document I loved it, "
    "and tell the charger it was always too late."
)


def main() -> int:
    line = LINE.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 120, "entry must be 1-120 characters"
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(line)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
