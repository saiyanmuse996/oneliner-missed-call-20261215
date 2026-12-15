"""Missed the 9 AM Call: punctual, in last week's meeting."""

import os

ENTRY = (
    "Sorry — I clicked Join at 9, got 'waiting for host,' and "
    "learned at 9:20 I'd been waiting in last week's meeting."
)
LIMIT = 120


def main() -> None:
    if not 1 <= len(ENTRY) <= LIMIT:
        raise ValueError(f"entry is {len(ENTRY)} chars, gate is {LIMIT}")
    target = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        os.makedirs("output", exist_ok=True)
        target = "output/entry.txt"
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(f"wrote {len(ENTRY)}-char call excuse to {target}")


if __name__ == "__main__":
    main()
