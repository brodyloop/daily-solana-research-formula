#!/usr/bin/env python3
"""Daily Solana Research Formula — entry for make.fun bounty
u-cukimbekk-the-daily-solana-research-formula-6210d10f.

Writes the formula text to /output/entry.txt (1-600 chars, UTF-8).
"""

import os

ENTRY_TEXT = (
    "06:00 UTC daily. 1) Pull: Birdeye price/volume, Helius on-chain flows, "
    "DexScreener new pairs, LunarCrush sentiment. 2) Score: 24h volume +200%, "
    "holder growth, whale wallets >$50k in/out, funding extremes. 3) Decide: "
    "alert only if 2+ signals agree and SOL beta <0.8. 4) Route: Telegram "
    "high-priority, Discord digest; dedupe 6h, cooldown per token 24h. "
    "5) Guard: cache Helius, retry 3x backoff, missing data = UNKNOWN not zero; "
    "cost cap $5/day; any pipeline error pages, never silently skips."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY_TEXT
    assert 1 <= len(text) <= 600, f"entry length {len(text)} out of range"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # Read back and verify: a partial or corrupted write must fail loudly,
    # never silently produce a short entry.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != text:
        raise SystemExit("entry.txt round-trip mismatch: refusing to continue")
    print(f"wrote {path}: {len(text)} chars (verified)")


if __name__ == "__main__":
    main()
