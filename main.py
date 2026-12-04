"""Sell a comb to a bald man in one line.

Writes the pitch line to /output/entry.txt. Deterministic: the same
line is written on every run.

First draft: a straight pitch that names the comb, gives a price, and
lists what it can still do for a man with no hair.

Revision: the first draft ended on filler ("looking its very best
every single day") with no punchline. The revised line is tighter
("Only $5:" for "For just $5,"), swaps the flat ending for a joke that
lands in the last few words -- the comb buffs his head to a shine his
hair never managed -- so the laugh is on the baldness itself, and every
word earns its place.
"""

import os

LINE = (
    "Only $5: this comb parts your beard, scratches your back, and "
    "buffs your dome to a shine your hair never managed."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
