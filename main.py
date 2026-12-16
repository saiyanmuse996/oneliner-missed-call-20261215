"""missed-call one-liner entry.

Writes the single entry line to /output/entry.txt,
falling back to a local output/ directory when /output
is not writable.
"""

import os

# The entry line itself (112 chars, limit 120) — do not reword.
ENTRY = "I joined at 9 sharp, but my earbuds paired with my neighbour's TV downstairs — I took minutes on a cooking show."


def main() -> None:
    assert 1 <= len(ENTRY) <= 120, f"entry length {len(ENTRY)} out of range"

    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        if not os.access(out_dir, os.W_OK):
            raise PermissionError(out_dir)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)

    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")

    print(ENTRY)
    print(f"wrote {out_path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
