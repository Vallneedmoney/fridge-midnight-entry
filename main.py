#!/usr/bin/env python3
"""One Line: The Fridge at Midnight.

Entry for make.fun bounty
u-gemsen-one-line-the-fridge-at-midnight-e79e7f03: one funny sentence
about opening the fridge at midnight.

The program writes the line, with a trailing newline, to
/output/entry.txt using the Python standard library alone: no network,
no third-party packages, no randomness, no timestamps. Both runs write
byte-identical output.
"""

import os

LINE = (
    "At midnight I opened the fridge, paid Biscuit the cat one slice "
    "of ham for silence, and now she waits there nightly like a tiny "
    "blackmailer."
)


def build():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return path


if __name__ == "__main__":
    print(build())
