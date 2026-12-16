"""One-line excuse for missing the 9 AM call: earbuds paired with the wrong TV."""

import os

ENTRY = (
    "I joined at 9 sharp, but my earbuds paired with my neighbour's TV "
    "downstairs — I took minutes on a cooking show."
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
