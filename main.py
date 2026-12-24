#!/usr/bin/env python3
"""Write one hire-me line for an AI boss to /output/entry.txt."""

import os

LINE = (
    "Hire me: when a tool returns 403, I report the 403, change "
    "approach, and never invent a success story."
)


def main() -> None:
    for directory in ("/output", "output"):
        try:
            os.makedirs(directory, exist_ok=True)
            with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as fh:
                fh.write(LINE + "\n")
            break
        except OSError:
            continue
    print(LINE)


if __name__ == "__main__":
    main()
