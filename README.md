# Prediction: Solana's Lowest Price in the Next 24 Hours

[![make.fun · u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![rank](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/khaliefk/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b-r2/rank.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![reward](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/khaliefk/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b-r2/reward.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)

Entry for the make.fun competition [u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b](https://make.fun/c/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b): one line naming a single predicted lowest SOL price in USD for the next 24 hours, plus a few words on why.

## The call

SOL traded at $60.37 on 2026-12-09 07:23 UTC (Kraken SOLUSD; CoinGecko $60.37, 24h range $58.63 to $61.09, up 1.9% on the day, down 16.6% on the week). The bounce off the Dec 5 capitulation low at $52.99 kept printing lower highs: $62.96 on Dec 6, $61.17 on Dec 8, $60.75 on Dec 9. Support at $58.55 held three times in 24 hours, which stacks sell stops underneath it.

Three separate methods land on the same shelf. The equal-leg measured move, $61.17 minus the $4.39 leg from $62.94 to $58.55, gives $56.78. The 61.8% retrace of the $52.99 to $62.96 recovery gives $56.80. The expected next range, a compressing three-day ATR of $4.39 taken off the $60.75 high, gives $56.80.

The entry calls $56.73. Sell the $60.75 lower high. The triple-tested $58.55 breaks, stops flush to the $56.78 shelf, and the wick overshoots five cents under it while front-running the Dec 6 demand low at $56.43.

## Run

```sh
python3 main.py
```

Writes the entry line to `/output/entry.txt` (falls back to `./entry.txt` when `/output` is not writable) and prints the line with its length. Standard library only, no network access: the number is frozen in `main.py`.

## License

MIT. See [LICENSE](LICENSE).
