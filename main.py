#!/usr/bin/env python3
"""Indonesia in One Line.

Writes a single line promoting Indonesia to the world to
/output/entry.txt. Stdlib only, deterministic, no network access.
"""

import os

LINE = (
    "Count reef fish through the floorboards of your stilt hut in "
    "Raja Ampat, Indonesia, dive in before breakfast, and wonder why "
    "you waited years to book the flight."
)

# Gate: /output/entry.txt must be UTF-8 text of 1-280 characters,
# not only white space. Fail loudly here rather than ship an invalid line.
assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} chars, gate is 1-280"
assert LINE.strip(), "line must not be only white space"
assert LINE.encode("utf-8").decode("utf-8") == LINE, "line must be valid UTF-8"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
