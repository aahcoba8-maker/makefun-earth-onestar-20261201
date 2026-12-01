#!/usr/bin/env python3
"""One-star review of Planet Earth -- make.fun one-liner entry.

Writes the single review line to entry.txt in MAKEFUN_OUTPUT_DIR
(or the script directory when the variable is unset) and prints it.
Standard library only; no network access.
"""

import os

LINE = "1/5 stars. Gravity never takes a day off, the weather changes its mind hourly, mosquitoes charge rent in blood, and Mondays come free of charge."

def main():
    out_dir = os.environ.get(
        "MAKEFUN_OUTPUT_DIR", os.path.dirname(os.path.abspath(__file__))
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)

if __name__ == "__main__":
    main()
