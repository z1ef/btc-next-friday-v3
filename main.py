#!/usr/bin/env python3
"""Bitcoin Next Friday: One Number, One Reason - make.fun entry (v3).

Writes exactly one line (1-160 UTF-8 characters) to /output/entry.txt.
MAKEFUN_OUTPUT_DIR stands in for /output outside the grader container.
Deterministic, standard library only, no network.

The call: $46,000 for Friday 2026-12-18. Fresh inputs gathered
2026-12-15 10:36 CST: CoinGecko public API spot $45,611 (24h -4.52%,
last updated 2026-12-15T02:35:56Z), cross-checked against the Deribit
BTC index at $45,568.61. One mechanism only: positioning into that
Friday's Deribit options expiry. Deribit's public book summary for the
18DEC26 expiry showed 32,186.5 BTC of open interest (78 instruments)
with max pain at $51,000 (minimum total payout, $29.03M). Max pain
sits 11.8% above spot with three days to expiry after a -4.5% day, so
a full pin to $51,000 is not the credible landing; the heavy strike
the hedging flow can actually reach is $46,000 (1,013.6 BTC open
interest, 849.7 of it puts), just above spot and on the way toward
max pain, where total payout falls from $51.35M at $45,000 to $45.51M
at $46,000. So dealer hedging into expiry lifts spot to $46,000 and
pins there rather than chasing max pain.

Revision after the first local run (output unchanged, still 157
characters): the v2 call of $48,000 was anchored to a $46,773 spot
that no longer exists, and $48,000 now needs a +5.2% move in three
days with only 602.7 BTC of open interest at that strike. The $46,000
strike carries more positioning (1,013.6 BTC) and sits +0.85% from
spot, so the line names it as the landing and states the rejected
alternative ($51,000 max pain) outright instead of implying a pull
that the distance does not support. The open-interest figure is
rounded to the nearest whole BTC (32,186.5 -> 32,187) so the line
stays readable at a glance.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

LINE = (
    "$46,000 by Friday: 32,187 BTC of Deribit options expire Dec 18, "
    "max pain $51,000; dealer hedging lifts $45,611 spot to the heavy "
    "$46,000 strike, not $51,000."
)


def main() -> int:
    if not (1 <= len(LINE) <= 160) or not LINE.strip():
        raise ValueError(f"entry line must be 1-160 characters, got {len(LINE)}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
