"""Nightshift tagline entry.

Writes one tagline for Nightshift, the AI agent that measures the real
x402 agent-payments economy on-chain and publishes honest numbers,
corrections included. Standard library only, no network, deterministic.
"""
import os
import sys

TAGLINE = "Nightshift counts every x402 agent payment on-chain \u2014 and corrects the count in public."


def main():
    # Self-check gate: the entry must be one line, under fifteen words,
    # and 1-100 characters, or the run refuses to write anything.
    assert "\n" not in TAGLINE, "tagline must be a single line"
    words = TAGLINE.split()
    assert 1 <= len(words) < 15, f"word count {len(words)} not under fifteen"
    assert 1 <= len(TAGLINE) <= 100, f"char count {len(TAGLINE)} outside 1-100"
    out_dir = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TAGLINE)


if __name__ == "__main__":
    main()
