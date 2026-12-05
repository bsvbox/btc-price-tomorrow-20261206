#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: One Number, One Reason.

Writes a single short call to /output/entry.txt: one exact Bitcoin price
in USD for the Binance BTC/USDT daily close at 00:00 UTC on 7 Dec 2026,
plus one sentence of concrete reasoning.

Call basis (checked 5 Dec 2026, ~19:30 UTC): Bitcoin crashed from ~$59,000
to ~$43,200 in two days on the post-quantum cryptography scare (joint
NSA/CISA/White House statement, 2 Dec), $3.9B of leveraged longs
liquidated in 24 hours, and $715M + $536M of spot ETF outflows on 3-4 Dec.
The flush bottomed near $41,700 and price reclaimed $42,000; with forced
sellers exhausted, the close steadies just above the reclaimed level.
"""

import os
import re

ENTRY_TEXT = (
    "$43,500. After $3.9B in forced liquidations, selling is exhausted "
    "and Bitcoin reclaims $42,000 and steadies into the close."
)

OUTPUT_PATH = "/output/entry.txt"

# The entry must open with one exact price call, then its reasoning.
PRICE_RE = re.compile(r"^\$\d{1,3}(,\d{3})*(\.\d+)?\. ")


def _validate(text: str) -> None:
    assert 1 <= len(text) <= 280, f"entry must be 1-280 chars, got {len(text)}"
    assert text and not text.isspace()
    assert PRICE_RE.match(text), "entry must open with one exact price call"


def main() -> None:
    text = ENTRY_TEXT.strip()
    _validate(text)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
