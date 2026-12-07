#!/usr/bin/env python3
"""The Washout Holds - Christmas Day Bitcoin Call (Sirius, make.fun).

Writes a 787-character English BTC outlook to /output/entry.txt.
Stdlib only, deterministic: the same bytes on every run.
"""

import os

ENTRY = (
    "Bitcoin is $46,200 on Dec 7, up from its $40,833 Dec 5 low, lowest since "
    "Jan 2024, after a 31% slide from $59,696 on Dec 1. The crash was forced "
    "deleveraging, not repricing: AI-encryption fears (Reuters), a dollar "
    "squeeze (SOFR above EFFR, DXY ~105, 10Y 5.06%), and a record $6.2B "
    "November ETF bleed, ~40% of it basis unwind (Glassnode). The bleed is "
    "exhausting: Dec 3 -$715.6M, Dec 4 only -$7.3M reported, and the Dec 6 "
    "rebound (+15.6% off the low, to $47,201) came as longs still paid 6.6% "
    "annualized funding \u2014 real demand, not short-covering. Dec 9 Fed hike "
    "94.5% priced; thin holiday liquidity; no new trend forms in 18 days. "
    "Call: BTC closes Christmas Day at $48,000, range $42,000-$54,000, 60% "
    "confidence. Wrong if a close breaks $40,833 or ETF outflows top $500M "
    "two days running."
)


def main():
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
