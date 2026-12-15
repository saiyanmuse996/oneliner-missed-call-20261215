"""Missed 9 AM call: the phone was in the freezer."""

import os

WHO = "my toddler"
WHERE = "the freezer"
FOUND = "still ringing beside the peas"

LINE = (
    f"Sorry I missed the 9 AM — {WHO} hid my phone in {WHERE}; "
    f"I found it at 9:12, {FOUND}."
)


def check(text: str) -> str:
    assert 0 < len(text) <= 120, len(text)
    return text


def write_entry(text: str) -> str:
    folder = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    return path


if __name__ == "__main__":
    print(len(check(LINE)), write_entry(LINE))
