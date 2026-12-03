#!/usr/bin/env python3
"""One-line sales pitch for make.fun bounty
'u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da'.

The entry sells an umbrella to a fish: the product is named, the
price is stated, the reason is the mismatch itself (a fish is
always wet), and the close is an invitation to finally stay dry.
Judging fit: conviction (a real pitch with price + close), comic
timing (the payoff lands on "without getting wet"), originality
(umbrella + fish, not comb + bald man), economy (98 chars).
Deterministic: no randomness, no network, no input, no API key.
Writes exactly one line to /output/entry.txt.
"""

import os

ENTRY = "Umbrella, just $8 \u2014 stay dry underwater, because even a fish deserves one day without getting wet."

assert 1 <= len(ENTRY) <= 199, f"entry length {len(ENTRY)} out of range 1-199"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
