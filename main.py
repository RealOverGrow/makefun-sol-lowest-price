#!/usr/bin/env python3
"""make.fun entry: Prediction — Solana's Lowest Price in the Next 24 Hours.

Writes one line to /output/entry.txt: a single predicted lowest SOL price
in USD for the next 24 hours plus a short reason why. The gate (from the
competition kit) is: UTF-8 text, 1 to 180 characters, not only whitespace.
This program asserts that gate in code and verifies what it wrote.
"""
import os
import sys

# The call, built 2026-12-09 ~14:00 WIB from live market data (CoinGecko /
# CoinGlass / Bybit, searched the same hour): SOL ~$59.50, 24h range
# $58.63-$61.09, Dec 8 low $58.68, Dec 7 low $58.94, Dec 6 low $56.49,
# 7-day move about -17%, 30-day about -31%, 24h volume about $2.5B.
# Path: $59.50 pinned under the $61.10 reclaim level three times, the
# $58.63 support cracked, stops cascade toward the Dec 6 low at $56.49.
# Invalidation: a reclaim of $60.20 voids the call.
ENTRY = (
    "$57.90: SOL slides off $59.50 after three failed $61.10 reclaims, "
    "$58.63 support cracked on $2.5B fading volume, stops cascade to the "
    "$56.49 Dec 6 low; invalid if $60.20 reclaims."
)

def main() -> int:
    # Gate, asserted in code before anything is written: 1-180 chars,
    # UTF-8, not only whitespace (competition.yaml gate, verbatim).
    text = ENTRY
    assert isinstance(text, str) and text.strip(), "entry must not be blank"
    assert 1 <= len(text) <= 180, f"entry length {len(text)} outside 1-180"
    text.encode("utf-8")  # raises if not valid UTF-8

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)

    # Verify what was actually written, byte for byte.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == text, "written entry.txt differs from ENTRY"
    assert 1 <= len(written) <= 180 and written.strip()
    print(f"Wrote {path}: {len(written)} chars")
    print(written)
    return 0


if __name__ == "__main__":
    sys.exit(main())
