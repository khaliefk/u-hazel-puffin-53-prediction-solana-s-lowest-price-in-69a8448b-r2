"""Entry for make.fun competition u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b.

Writes one line to /output/entry.txt: a single predicted lowest SOL price
in USD for the next 24 hours, plus a few words on why. The number is frozen
in this file; the program never touches the network.

How the number was set (market read 2026-12-09 07:23 UTC, Kraken SOLUSD,
cross-checked on CoinGecko):

- SOL printed $60.37 after bouncing off $58.55, with the bounce highs
  stepping down: $62.96 (Dec 6), $61.17 (Dec 8), $60.75 (Dec 9).
- The $58.55 area held three times (Dec 8 15:00 and 16:00 UTC at $58.55
  and $58.56, Dec 9 03:00 UTC at $58.84), so sell stops stack under it.
- Three methods land on the same shelf. The equal-leg measured move
  ($62.94 down to $58.55 is a $4.39 leg; $61.17 minus $4.39) gives
  $56.78. The 61.8% retrace of the $52.99 to $62.96 recovery gives
  $56.80. The expected next range (three-day ATR $4.39, compressing)
  taken off the $60.75 high gives $56.80.
- A stop flush overshoots a confluence shelf by a few cents, and buyers
  front-run the Dec 6 demand low at $56.43. The call is $56.73: five
  cents under the shelf, thirty cents over the demand.
"""

import os

ENTRY = "$56.73: sell the 60.75 lower high. Triple-tested 58.55 breaks, stops flush to the 56.78 measured move and 61.8% retrace; wick front-runs Dec 6 demand at 56.43."


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, f"entry length {len(ENTRY)} outside 1-180"
    assert "\n" not in ENTRY, "entry must be a single line"
    out_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        out_path = "./entry.txt"
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    print(ENTRY)
    print(f"length: {len(ENTRY)} characters, written to {out_path}")


if __name__ == "__main__":
    main()
