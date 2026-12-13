"""Writes the wallet's one-line Yelp review to /output/entry.txt.

The review runs 125 characters: a one-star verdict on a $47 impulse buy
made at 2am, in the wallet's own tired voice, closing on what it actually
contains — receipts.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

LINE = "★☆☆☆☆ 2am, again: $47 of LED strip lights for a room he sleeps in with the lights off. I contain multitudes, mostly receipts."


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
