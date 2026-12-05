#!/usr/bin/env python3
"""One Emoji for the Market Today — make.fun entry.

Research (6 December 2026, ~01:00 WIB, sources: TradingView, CoinDesk,
Coinpedia, CryptoTimes, Finnhub):

  * Bitcoin crashed below $45,000, briefly touching $41,949, down about
    11.5% on the day and roughly 18% on the week — its lowest since
    August 2024. 5-day return about -24%.
  * Ethereum broke under $1,400 (intraday low near $1,313), its lowest
    since January 2023; XRP fell about 12% to ~$0.74.
  * About $4.17 billion in crypto positions were liquidated in 24 hours
    ($3.62B longs), US spot Bitcoin ETFs saw $715.6M of outflows on 4 Dec.
  * The Crypto Fear & Greed Index printed 2/100 on 5 Dec — its lowest
    reading on record. Extreme fear.
  * Triggers: a US government (NSA/CISA) warning to move faster to
    post-quantum cryptography, weak US jobs data, an AI-stock selloff,
    and a scare from 50 BTC moving out of wallets dormant since 2009.

In market slang, a day like this has exactly one name: a bloodbath.
The program below encodes that researched read as a regime table and
writes the single emoji for the bloodbath regime to /output/entry.txt:
one emoji, no words, no other characters.
"""

import os
import sys

# Regime table: (regime, emoji). The pick is the bloodbath row, chosen
# from the researched 6 December 2026 market snapshot above.
REGIMES = {
    "bloodbath": "\U0001fa78",   # drop of blood — the market bled out
    "melt_up": "\U0001f680",
    "flat": "\U0001f610",
    "panic": "\U0001f631",
    "dead": "\U0001faa6",
}

# The market today, 6 December 2026: a bloodbath (see module docstring).
TODAYS_REGIME = "bloodbath"


def pick_emoji() -> str:
    """Return the single emoji for today's market regime."""
    return REGIMES[TODAYS_REGIME]


def validate(emoji: str) -> None:
    """The entry must be exactly one emoji: one code point, no words,
    no whitespace, no newline. Fail loudly rather than submit junk."""
    if len(emoji) != 1:
        raise ValueError("entry must be exactly one emoji")
    if emoji.isspace() or emoji.isalnum():
        raise ValueError("entry must be an emoji, not text")


def main() -> int:
    emoji = pick_emoji()
    validate(emoji)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Exactly one emoji, no words, no newline, no other characters.
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(emoji)
    return 0


if __name__ == "__main__":
    sys.exit(main())
