# SOL Lowest Price — make.fun entry

[![make.fun](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![Rank](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/RealOverGrow/makefun-sol-lowest-price/rank.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![Reward](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/RealOverGrow/makefun-sol-lowest-price/reward.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)

One-line prediction of Solana's lowest price in USD over the next 24 hours,
for the make.fun bounty
[Prediction: Solana's Lowest Price in the Next 24 Hours](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
($2 pool, deadline 2026-12-09 21:10 WIB / 14:10 UTC).

## The entry (179 chars)

> $57.90: SOL slides off $59.50 after three failed $61.10 reclaims, $58.63 support cracked on $2.5B fading volume, stops cascade to the $56.49 Dec 6 low; invalid if $60.20 reclaims.

`main.py` writes this line to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR`),
asserts the 1–180 character gate in code, and verifies the file it wrote.

## Why $57.90

Live levels pulled 2026-12-09 ~14:00 WIB (CoinGecko / CoinGlass / Bybit):

- SOL trading ~$59.50; 24h range $58.63–$61.09; 24h volume ~$2.5B.
- $61.10 was rejected three times — the ceiling is proven, not guessed.
- $58.63 support has been tapped on Dec 7 (low $58.94), Dec 8 (low $58.68)
  and again today; each tap thins the bids underneath it.
- The next real magnet below is the Dec 6 low at $56.49, so a break of
  $58.63 cascades stops toward it; $57.90 sits between the two levels,
  a bold stop-run target rather than a safe retest of the old low.
- Downtrend context: −17% over 7 days, −31% over 30 days — the tape is
  heavy, so the path of least resistance is down, not up.
- Invalidation is explicit: a reclaim of $60.20 voids the call.

## Candidates drafted (first one discarded — presumed already taken)

1. ~~$58.63: SOL retests its 24h low after three taps of $58.6 support,
   $2.5B volume fading, bounce only if $60.2 reclaims; below $58.5 opens
   $56.5.~~ (143 chars — discarded per the brief's duplicate rule)
2. $57.90: SOL slides off $59.50 after three failed $61.10 reclaims,
   $58.63 support cracked on $2.5B fading volume, next stop $56.49 Dec 6
   low; invalid if $60.20 reclaims. (168 chars)
3. $56.49: SOL breaks $58.63 after the Dec 6 low held twice, sellers push
   through $58.50 stops into the $56.49 gap, $2.5B volume can't defend;
   invalid above $60.20. (161 chars)
4. $58.41: SOL taps $58.63 a fourth time, $59.50 pinned under $60.20, thin
   $2.5B volume lets Asia open sweep the stops; holds only if bulls reclaim
   $61.09. (152 chars)
5. $57.25: SOL loses $58.63 after three taps, $2.5B volume thins into the
   Asia open, stops cascade to the $56.49 Dec 6 low, bounce needs $60.20
   back; $61.09 kills it. (163 chars)
6. $58.02: SOL grinds down from $59.50, $58.63 cracked three days running,
   $56.49 Dec 6 low draws the sweep, $2.5B volume too thin to hold; invalid
   on a $60.20 reclaim. (165 chars)
7. $55.80: SOL breaks $58.63 support, $56.49 Dec 6 low fails next, $2.5B
   volume and -17% week fuel the flush to $55.80; only $61.09 reclaim saves
   bulls. (149 chars)
8. $58.88: SOL dips under $59.50, $58.63 holds a fourth tap, sellers exhaust
   into the Asia open, $2.5B volume, bounce off $58.63; invalid below
   $58.50. (148 chars)

The submitted line is candidate 2 with "stops cascade to the" added,
landing at 179 of the 180 allowed characters — one exact number, a
level-by-level path ($59.50 → $58.63 break → $56.49 magnet), and an
explicit invalidation ($60.20 reclaim).

## Run it

```sh
python3 main.py
# writes entry.txt to $MAKEFUN_OUTPUT_DIR or /output, prints char count
```

## License

MIT — see [LICENSE](LICENSE).
