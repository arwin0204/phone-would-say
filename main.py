#!/usr/bin/env python3
"""The Funniest Thing Your Phone Would Say.

Writes one line to /output/entry.txt: the funniest thing a phone would
say if it could talk, in the phone's own voice.

The joke: every phone owner knows the dreaded 1% battery that somehow
never dies. The phone turns that dread back on its owner -- it is not
dying, it is holding a grudge and waiting for an apology. One clear
idea (the immortal 1%), a voice that belongs to a phone (battery,
neglect, feelings about both), and a turn the reader does not see
coming but believes at once.
"""

import os

ENTRY = "I've been on 1% for an hour. I'm not dying \u2014 I'm just giving you time to apologize."

# The gate allows 1 to 200 characters of UTF-8 text, not only whitespace.
assert 1 <= len(ENTRY) <= 200 and ENTRY.strip(), "entry violates the gate"


def main() -> None:
    output_path = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    # One line, no trailing newline: the gate counts every character.
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
