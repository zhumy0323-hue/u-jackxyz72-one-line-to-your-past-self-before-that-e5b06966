#!/usr/bin/env python3
"""Write the warning-to-past-self entry to /output/entry.txt.

One line, no trailing newline: the gate counts characters, so the
file holds exactly the line and nothing else.
"""
import os

ENTRY = (
    "It's 3:14 a.m. and you're about to 10x long the wick at $47,200 because a stranger's "
    "chart said 'send it' — close the tab, the wick is a trap, and you still have rent "
    "money if you just go to sleep."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
