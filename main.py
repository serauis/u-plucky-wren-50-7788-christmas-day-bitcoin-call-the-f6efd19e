"""Christmas Day 2026 Bitcoin call: Santa gets a margin call.

Writes one plain-English outlook (headline $43,000, range $38,000-$49,000,
confidence 55%) to /output/entry.txt. Figures are the coordinator-verified
7 Dec 2026 market data recorded in CANDIDATES.md.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

ENTRY = (
    "Santa gets a margin call. BTC is $46,600 on 7 Dec 2026, up 7.8% in 24h "
    "after a $40,788 low on 5-6 Dec, but down 37.8% in a month and 46.9% YTD. "
    "The bounce is short covering: Binance perp open interest fell ~117,600 to "
    "~112,100 BTC as price rose. Real flow is still out: US spot ETFs lost "
    "$535.7M on 4 Dec and $1.799B over 30 Nov-4 Dec (Farside), despite +$49.5B "
    "since launch. Standard Chartered cut its year-end target to $60,000; the "
    "mid-December Fed decision can tighten liquidity further. Call: $43,000 on "
    "Christmas Day, range $38,000-$49,000, confidence 55%. Assumes outflows "
    "continue, no dovish Fed surprise. Wrong if ETFs post three straight "
    "inflow days or BTC closes above $52,853."
)


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
