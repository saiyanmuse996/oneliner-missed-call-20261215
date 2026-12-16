"""Missed 9 AM: the dog buried the evidence, proudly."""

import os

LINE = ("Sorry I missed the 9 AM — my dog buried my phone; it surfaced "
        "at 9:20, still ringing, beside a very proud hole.")


def main():
    assert 0 < len(LINE) <= 120, len(LINE)
    folder = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(len(LINE), LINE)


if __name__ == "__main__":
    main()
