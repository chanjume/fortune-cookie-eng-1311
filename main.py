#!/usr/bin/env python3
"""Fortune Cookie Funnies for Engineers.

Writes one fortune-cookie message for a software engineer to
/output/entry.txt (a single line, at most 120 characters).
"""

import os

FORTUNE = "Your 'one-line fix' will page Linh at 3 a.m. \u2014 all 47 lines of it, still failing on line 12."
# Why this line: a named on-call engineer (Linh), a 3 a.m. page, the classic
# "one-line fix" lie, then two counted twists (47 lines, line 12) with the
# funniest detail saved for the end. Specific, fresh, one read to land.


def main() -> None:
    text = FORTUNE.strip()
    assert 1 <= len(text) <= 120, f"fortune must be 1-120 chars, got {len(text)}"
    assert "\n" not in text, "fortune must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
