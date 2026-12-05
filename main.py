#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: One Number, One Reason.

Writes a single original call — one exact Bitcoin price in USD for
tomorrow's Binance BTC/USDT daily close, plus one sentence of reasoning —
to /output/entry.txt.

Pure Python stdlib, no network, no secrets. The entry line is fixed in
this file: it was chosen on 2026-12-05 after checking the live market
(BTC had crashed ~17% in 24h to about $42,000, with a ~$3.8B
liquidation cascade flushing leveraged longs), so the call is a modest
bounce back as exhausted sellers give way to dip buyers defending the
January low.
"""

import os

ENTRY = (
    "Bitcoin closes at $43,500 tomorrow: the liquidation cascade has "
    "flushed out leveraged longs, so exhausted sellers and dip buyers "
    "defending the January low lift price back toward that level."
)

MIN_CHARS = 1
MAX_CHARS = 280


def main() -> None:
    # Self-check the competition gate before writing anything.
    text = ENTRY.strip()
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise SystemExit(
            f"entry is {len(text)} chars, outside the {MIN_CHARS}-{MAX_CHARS} gate"
        )
    if not text:
        raise SystemExit("entry is only whitespace")

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text + "\n")

    print(f"wrote {out_path} ({len(text)} chars)")
    print(text)


if __name__ == "__main__":
    main()
