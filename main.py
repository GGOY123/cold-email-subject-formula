#!/usr/bin/env python3
"""Write the cold-email subject formula entry to /output/entry.txt."""

import os
import sys

# The slots work because a named peer supplies proof, the metric and number
# make the gain concrete and checkable, the timeframe bounds it, and the
# closing question offers the method instead of pitching the sender.
ENTRY = (
    "Formula: [Peer company] cut [metric] by [number] in [time] — want their playbook?\n"
    "Example: Notion cut onboarding drop-off by 18% in 30 days — want their playbook?"
)


def main() -> int:
    if not 1 <= len(ENTRY) <= 280:
        print(f"entry length {len(ENTRY)} outside 1-280 characters", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
