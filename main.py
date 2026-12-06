#!/usr/bin/env python3
"""Call the Bitcoin number - make.fun entry.

Writes one Bitcoin price call to entry.txt inside the output
directory: a definite price for 00:00 UTC on 8 December 2026 plus
one sentence of reasoning. Stdlib only, deterministic, no network.
"""

import os

# Why $44,800: Bitcoin fell from $59,700 (3 Dec) to a $40,833 low
# (5 Dec), then snapped back about 8.5% to $44,323. A bounce that
# stalls just under the $45,000 round number, capped by thin weekend
# liquidity and heavy ETF outflows, coils a little above where it
# stands now instead of breaking out or giving the gain back.
ENTRY = (
    "$44,800 at 00:00 UTC on 8 December 2026: the $40,833 flush "
    "exhausted sellers, and the bounce stalls just under $45,000 "
    "as thin weekend liquidity and $535.7M of ETF outflows cap "
    "each rally."
)


def main():
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    path = os.path.join(outdir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
