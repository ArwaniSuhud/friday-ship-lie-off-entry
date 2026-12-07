#!/usr/bin/env python3
"""The Friday Ship Lie-Off entry.

Prints one line (<=140 chars): the most convincing lie a developer
tells themselves right before shipping on a Friday. Pure Python 3.13
stdlib, no network, deterministic.
"""

LINE = (
    "If I ship this Friday at 4:59pm, the weekend is free QA "
    "\u2014 and Monday-me is a different employee entirely, so it\u2019s his bug now."
)


def main() -> None:
    print(LINE)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
