"""Bitcoin Price Call entry.

Writes a single deterministic BTC/USD price forecast for 21:00 WIB
5 December 2026, plus a short rationale, to /output/entry.txt.

The forecast is a fixed constant: no network access, no clock, no
randomness, so every run produces byte-identical output.

Price anchor (verified live via CoinGecko, 4 Dec 2026 10:27 WIB):
BTC $52,367, down 11.66% in 24h; pre-crash level about $59,500.
The $54,200 target is a partial rebound (+3.5% from the anchor),
capped below the pre-crash level, with $51,000 as invalidation.
"""

import os
import stat

FORECAST = (
    "Bitcoin will trade at $54,200 at 21:00 WIB 5 Dec 2026. "
    "After an 11.7% one-day crash to $52,367, panic selling is "
    "exhausted and dip buyers step in, but the downtrend caps the "
    "bounce below the pre-crash $59,500. Invalid if $51,000 breaks: "
    "then $48,000 follows."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(FORECAST)
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
