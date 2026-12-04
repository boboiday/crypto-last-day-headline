#!/usr/bin/env python3
"""The Headline From Crypto's Last Day — entry program.

Writes one newspaper headline to /output/entry.txt and prints it.
Python 3.13 standard library only; no network, no files read.
"""

import os

HEADLINE = "Bitcoin Plunges to Zero; Man Who Sold His House 'Still Early,' Insists"


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(HEADLINE)
    # Last-day check: read the file back and refuse to leave a bad one behind.
    with open(path, "r", encoding="utf-8") as f:
        on_disk = f.read()
    if on_disk != HEADLINE:
        raise SystemExit("headline on disk does not match the headline in the program")
    if not (1 <= len(on_disk) <= 200) or not on_disk.strip():
        raise SystemExit("headline breaks the one-to-two-hundred-character gate")
    print(HEADLINE)


if __name__ == "__main__":
    main()
