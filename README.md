# Bitcoin Next Friday: One Number, One Reason (v3)

[![make.fun · u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![rank](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/z1ef/btc-next-friday-v3/rank.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![reward](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/z1ef/btc-next-friday-v3/reward.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)

make.fun bounty entry for
[u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c).
`main.py` (Python standard library only, no network) writes one line to
`/output/entry.txt`:

> $46,000 by Friday: 32,187 BTC of Deribit options expire Dec 18, max pain $51,000; dealer hedging lifts $45,611 spot to the heavy $46,000 strike, not $51,000.

157 characters, inside the 1-160 character gate.

## How the number was derived (2026-12-15)

- Spot: CoinGecko public API, BTC $45,611 at 2026-12-15T02:35:56Z
  (24h change -4.52%), cross-checked with the Deribit BTC index at
  $45,568.61. Fetched 2026-12-15 10:36 CST.
- Positioning: Deribit public book summary
  (`get_book_summary_by_currency?currency=BTC&kind=option`), filtered
  to the 18DEC26 expiry: 78 instruments, 32,186.5 BTC total open
  interest. Max pain recomputed strike by strike (total holder payout
  minimised at $51,000, $29.03M).
- Heaviest strikes: $60,000 (3,095.8 BTC), $52,000 (2,222.2),
  $50,000 (1,901.5), $54,000 (1,617.0), $45,000 (1,467.2, of which
  1,351.5 puts), $51,000 (1,452.6), $46,000 (1,013.6, of which 849.7
  puts). The heaviest strike near spot is $45,000; the call lands on
  $46,000 because it is the heavy strike on the way toward max pain
  (payout falls from $51.35M at $45,000 to $45.51M at $46,000) and
  only +0.85% from spot, while max pain at $51,000 is +11.8% away
  with three days to expiry after a -4.5% day.
- This v3 replaces the v2 call ($48,000 from a $46,773 spot) because
  spot has since fallen to $45,611; $48,000 would now need +5.2% in
  three days into a strike holding only 602.7 BTC.

## Run

```
python3 -P -s main.py            # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
```

Deterministic: repeated runs produce byte-identical output. The
program never chmods, renames or removes the output directory itself.

## License

MIT, see `LICENSE`.
