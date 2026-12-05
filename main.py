"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes a single bold, checkable prediction about Bitcoin and AI in
2027 to /output/entry.txt (at most 180 characters, per the gate).

The line: a named, falsifiable event (the first Bitcoin miner earning
more from renting AI compute than from mining Bitcoin), a dated price
anchor (Bitcoin closing 2027 above $100,000), and today's live level
($44,351 on 5 Dec 2026, CoinGecko) as the rebound's starting point.
"""

import os


def main():
    line = (
        "In 2027, the first Bitcoin miner earns more in one quarter "
        "renting AI compute than mining Bitcoin, as BTC rebounds "
        "from $44,351 to close the year above $100,000."
    )

    assert 1 <= len(line) <= 180, f"entry is {len(line)} chars, must be 1-180"
    assert line == line.strip(), "entry must not have leading/trailing whitespace"
    assert "\n" not in line, "entry must be a single line"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
