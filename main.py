#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest Call Wins.

One call: SOL's closing price on 6 December 2026, the market driver
behind it, and the invalidation level that proves the call wrong.

Built 2026-12-05 ~18:15 Bangkok. Live SOL at build time: $56.76,
-15.25% in 24h (CoinGecko). The day's low flushed leverage at $51.74;
spot has reclaimed $56.58 while shorts pay negative funding, so the
bounce squeezes toward the 38.2% retrace of the $71.53 -> $51.74 drop:
$51.74 + 0.382 x $19.79 = $59.30.
"""

CALL = (
    "SOL closes Dec 6 at $59.30: shorts pay -0.01%/8h funding while "
    "spot reclaims $56.58, squeezing to the 38.2% retrace of "
    "$71.53->$51.74. Wrong below $54.50."
)

PRICE = 59.30
INVALIDATION = 54.50

# Tie-break is bytes (smaller wins), so the entry is pure ASCII:
# len(CALL.encode()) must equal len(CALL).
ENTRY_BYTES = len(CALL.encode("utf-8"))


def main() -> None:
    assert CALL.isascii(), "entry must stay ASCII for the byte tie-break"
    assert ENTRY_BYTES == len(CALL)
    print(CALL)


if __name__ == "__main__":
    main()
