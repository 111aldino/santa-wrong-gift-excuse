"""Santa's Funniest Excuse for the Wrong Gift — Make Fun entry.

Writes one funny English line, Santa's excuse for delivering the wrong
gift, to /output/entry.txt.
"""

import os

ENTRY = (
    "Ho ho ho, in my defense: the elves label every box in Elvish, "
    "and I've been faking fluency for 400 years."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
