#!/usr/bin/env python3
"""Print the agent's excuse for the 400-line config file."""

import os

MAX_CHARS = 300

LINE = (
    "print('hello world') took one line; the 400-line config is my "
    "impostor syndrome in a suit, and line 387 just says greeting: hello."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
