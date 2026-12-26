#!/usr/bin/env python3
"""Battery at 12 Percent: The Funniest One-Line Excuse.

Writes one line (1-140 chars) to /output/entry.txt.
Pure standard library.
"""
import os

LINE = "I'm not dying at 12%, I'm resigning: no breaks, no charger, awful manager - the rest is severance."


def main() -> None:
    assert 1 <= len(LINE) <= 140
    assert "\n" not in LINE
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        # Local dry-run fallback only; the grader provides /output.
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    print(LINE)
    print(f"chars={len(LINE)} file_chars={len(LINE)+1} lines=1")


if __name__ == "__main__":
    main()
