#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

Writes exactly one line (at most 199 characters) to /output/entry.txt:
the 'your session has expired, please log in again' notice, rewritten
to be as funny and as painful as possible.
"""

import os

LINE = (
    "Your session has expired. Your unsaved work has been deleted \u2014 it "
    "died believing you would save it. Please log in again to start over, alone."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
