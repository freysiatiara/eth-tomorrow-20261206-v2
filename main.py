#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins — v2 entry program.

Writes one short forecast (1 to 600 characters) to /output/entry.txt:
a price call for tomorrow, the thesis behind it, and a checkable
invalidation level.

Deterministic: the same bytes on every run. Python standard library only.
"""

import os

_CALL = (
    "ETH rejects $1,420\u2013$1,430 tomorrow and slides back toward $1,312. "
    "Sunday\u2019s bounce from $1,243 to $1,410 ran on thin books with no new "
    "buyers \u2014 ETH ETF outflows continued ($155M on Dec 3, ~$70M since) "
    "and a Fed hike is 92% priced for Wednesday, so Monday\u2019s real flow "
    "meets the Dec 5 high of $1,429 and sells it. The $1,420\u2013$1,430 band "
    "is where the crash started, not where it ends. "
)

_INVALIDATION = (
    "Invalid if ETH closes a day above $1,430: that would mean buyers, "
    "not sellers, own the tape."
)

ENTRY = _CALL + _INVALIDATION


def main():
    os.makedirs("/output", exist_ok=True)
    out = "/output/entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
