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
import re

# Market inputs behind the call (Kraken SOLUSD prints, 2026-12-09 07:23 UTC).
BOUNCE_HIGH = 60.75  # Dec 9 lower high, after 62.96 (Dec 6) and 61.17 (Dec 8)
SUPPORT = 58.55  # held three times on Dec 8-9; stops stack underneath
SHELF = 56.78  # measured move and 61.8% retrace confluence
DEMAND = 56.43  # Dec 6 demand low that buyers front-run
FRONT_RUN_OFFSET = 0.05  # stop-flush overshoot under the shelf

CALL = round(SHELF - FRONT_RUN_OFFSET, 2)
ENTRY = (
    f"${CALL:.2f}: sell the {BOUNCE_HIGH:.2f} lower high. "
    f"Triple-tested {SUPPORT:.2f} breaks, stops flush to the {SHELF:.2f} "
    f"measured move and 61.8% retrace; wick front-runs Dec 6 demand "
    f"at {DEMAND:.2f}."
)


def validate(entry: str) -> None:
    """Enforce the competition gate before anything is written."""
    assert 1 <= len(entry) <= 180, f"entry length {len(entry)} outside 1-180"
    assert "\n" not in entry, "entry must be a single line"
    assert re.match(r"^\$\d+\.\d{2}: ", entry), "entry must open with a $ price"
    assert DEMAND < CALL < SHELF, "call must sit between demand and shelf"


def write_entry(entry: str) -> str:
    """Write atomically to /output/entry.txt, falling back to ./entry.txt."""
    for out_path in ("/output/entry.txt", "./entry.txt"):
        try:
            os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
            tmp_path = out_path + ".tmp"
            with open(tmp_path, "w", encoding="utf-8") as fh:
                fh.write(entry)
            os.chmod(tmp_path, 0o644)
            os.replace(tmp_path, out_path)
            return out_path
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or the working directory")


def main() -> None:
    validate(ENTRY)
    out_path = write_entry(ENTRY)
    print(ENTRY)
    print(f"length: {len(ENTRY)} characters, written to {out_path}")


if __name__ == "__main__":
    main()
