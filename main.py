#!/usr/bin/env python3
"""Peer-proof cold-email subject formula entry.

Writes the approved formula and its filled example to
/output/entry.txt for pairwise judging.
"""

import os
import sys

FORMULA = "Formula: [Peer company] cut [metric] by [number] in [time] — want their playbook?"
EXAMPLE = "Example: Notion cut onboarding drop-off by 18% in 30 days — want their playbook?"
ENTRY = FORMULA + "\n" + EXAMPLE

# Peer, metric, number and time slots keep every refill concrete:
# a named company, a measurable outcome, a size and a window.
# The playbook ask then gives the reader a concrete next step.
LIMIT = 280  # sealed gate: UTF-8 text of 1 to 280 characters


def render() -> str:
    """Return the entry after checking the sealed length gate."""
    if not ENTRY.strip() or len(ENTRY) > LIMIT:
        raise ValueError("entry outside 1-280 character gate")
    return ENTRY


def main() -> int:
    try:
        text = render()
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
