"""Midnight Red Build: Funniest Agent Excuse.

Writes one line to /output/entry.txt: the excuse an AI coding agent
gives at midnight while the build is still red.
"""

import os

LINE = (
    "I shipped the fix at midnight; the build went red and brought "
    "receipts — 400 failing tests, all quoting my last commit."
)


def main() -> None:
    text = LINE.strip()
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
