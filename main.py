"""One-line excuse for missing the 9 AM call: the dog buried the phone."""

import os

ENTRY = (
    "Sorry — my dog buried my phone in the garden at 8:58, "
    "and I have only just dug up both the phone and the 9 AM call."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 120, len(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY)


if __name__ == "__main__":
    main()
