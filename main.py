#!/usr/bin/env python3
"""One-line entry: the mosquito that found you at 3 a.m.

Writes a single funny line (at most 100 characters) to /output/entry.txt,
as required by the competition's program/v1 format. Standard library only.
"""

import os

LINE = "At 3 a.m. in my dark bedroom, the mosquito swiped right on my ear — unlike my dates, it showed up."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
