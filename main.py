#!/usr/bin/env python3
"""Write one brutally honest roast of a messy codebase to /output/entry.txt."""

import os

ROAST = "Your codebase has a function called doStuff() that is 900 lines long, and after three hours of reading it I still cannot tell you what the stuff is."
# One line, no second sentence, no trailing newline: the gate counts every
# character in /output/entry.txt, so the file holds exactly this line.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ROAST)


if __name__ == "__main__":
    main()
