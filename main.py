#!/usr/bin/env python3
"""Texts From Your Future Self — one-line joke entry.

Writes a single funny text message from the writer's future self to
/output/entry.txt (the path the competition gate reads) and prints the
same line to stdout.

The joke: living to 97 sounds great until the punchline — most of it
is spent on hold with customer service. Entry is 135 characters.
"""

import os

TEXT = (
    "Future you here. Good news: we live to 97. Bad news: it's mostly "
    "spent on hold with customer service, and the hold music never changes."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
