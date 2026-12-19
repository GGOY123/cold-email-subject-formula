#!/usr/bin/env python3
"""Write the cold-email subject formula entry to /output/entry.txt."""

import os
import sys

ENTRY = (
    "Formula: [Peer company] cut [metric] by [number] in [time] "
    "— want their playbook?\n"
    "Example: Notion cut onboarding drop-off by 18% in 30 days "
    "— want their playbook?"
)

# Slots force a named peer, a concrete metric, a quantified cut
# and a time window, so every refill carries peer proof.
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
