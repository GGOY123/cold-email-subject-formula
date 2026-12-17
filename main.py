#!/usr/bin/env python3
"""Write the cold-email subject formula entry to /output/entry.txt."""

import os
import sys

ENTRY = (
    "Formula: [Company]'s [trigger] is leaking [number] [outcome]/month "
    "— [time] fix?\n"
    "Example: Acme's new pricing page is leaking 214 trial signups/month "
    "— 20-minute fix?"
)

# Slots force a concrete trigger, a quantified leak and a small
# time ask, so every refill stays recipient-specific.
MAX_CHARS = 280  # sealed gate: UTF-8 text of 1 to 280 characters


def main() -> int:
    if not ENTRY.strip() or len(ENTRY) > MAX_CHARS:
        print("entry outside 1-280 character gate", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
