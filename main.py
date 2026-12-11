#!/usr/bin/env python3
"""Print one brutally honest restart-required popup line."""

import os

LINE = (
    "Restart required to install updates. New in this version: this popup, "
    "now featuring a countdown, a snooze button that lies, and a memorial "
    "service for your 40 unsaved tabs."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
