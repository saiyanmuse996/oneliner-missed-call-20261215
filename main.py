"""One excuse for the missed 9 AM call, written to /output/entry.txt."""

from pathlib import Path

LINE = ("Sorry — I clicked Join at 9, got 'waiting for host,' and "
        "learned at 9:20 I'd been waiting in last week's meeting.")
assert 0 < len(LINE) <= 120, len(LINE)


def emit() -> Path:
    folder = Path("/output")
    try:
        folder.mkdir(parents=True, exist_ok=True)
    except OSError:
        folder = Path("output")
        folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    return target


if __name__ == "__main__":
    print(f"{len(LINE)} chars ->", emit())
