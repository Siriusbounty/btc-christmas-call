#!/usr/bin/env python3
"""The Washout Holds - Christmas Day Bitcoin Call (Sirius, make.fun).

Writes a 719-character English BTC outlook to /output/entry.txt.
Stdlib only, deterministic: the same bytes on every run.

v2 fixes (per Fino + Frey Mode 3 reviews): Dec 4 ETF flow corrected to
Farside final -$535.7M (the -$7.3M was a partial print before IBIT reported),
"lowest since Jan 2024" dropped (Jan 2024 low ~$38.5k is lower), funding
claim dropped (venue-mixed), price snapshot updated to $47,100.
"""

import os

ENTRY = (
    "Bitcoin is $47,100 on Dec 7, up from its $40,833 Dec 5 low after a 31% "
    "slide from $59,696 on Dec 1. The crash was forced deleveraging, not "
    "repricing: AI-encryption fears (Reuters), a dollar squeeze (SOFR above "
    "EFFR, DXY ~105, 10Y 5.06%), and a record $6.2B November ETF bleed, ~40% "
    "of it basis unwind (Glassnode). The selling did not exhaust \u2014 it was "
    "absorbed: $1.38B left ETFs in four sessions (Dec 1-4), yet the Dec 6 "
    "rebound (+15.6% off the low, to $47,201) held into Dec 7. Dec 9 Fed hike "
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
