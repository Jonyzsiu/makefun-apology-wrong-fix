#!/usr/bin/env python3
"""The Apology After the Wrong Fix.

Writes one apology line to /output/entry.txt. Deterministic, no
randomness, no network access.
"""

import os

LINE = (
    "Sorry \u2014 I was so sure I'd fixed your bug "
    "that I fixed the wrong one twice, just to be thorough."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters.
    assert 1 <= len(LINE) <= 200, "entry line out of gate range"
    assert LINE.strip(), "entry line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
