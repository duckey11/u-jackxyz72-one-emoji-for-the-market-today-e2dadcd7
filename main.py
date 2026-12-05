#!/usr/bin/env python3
"""One emoji for the market today.

The crypto market on 6 Dec 2026 is a bloodbath: BTC down double-digit
percent with billions of dollars in liquidations. One drop of blood
says it all, sharply and with a grim sense of humour.

The program writes exactly one emoji, U+1FA78 DROP OF BLOOD, to
/output/entry.txt: no trailing newline, no spaces, no other characters.
It is stdlib only, takes no arguments, and is fully deterministic.
"""

import os

EMOJI = "\U0001FA78"  # 🩸 DROP OF BLOOD
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(EMOJI)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
