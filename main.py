#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late.

Writes a single deadpan excuse (1-200 chars, one line) to
/output/entry.txt for the make.fun one-liner bounty.

Candidates considered while drafting:
  - traffic / alarm clock excuses (too generic, rejected)
  - a Roomba that ate a shoe and apologized in Morse code
  - a goldfish filing a noise complaint against the alarm clock
  - a neighbour's parrot that learned the doorbell
  - a houseplant that wants to talk about boundaries
The winner needs a specific mundane detail, an absurd escalation,
and a flat delivery -- the shorter the better. On reflection the
houseplant wins: everyone has ignored one for months, so it
asking for a serious talk lands instantly, no setup needed.
"""

import os
import sys

# Second draft: swap the parrot for the houseplant. A precise
# time (7:58, two minutes before leaving) makes it feel true.
setup = "My houseplant said 'we need to talk' at 7:58;"
middle = " it was about boundaries,"
ending = " and honestly, it had a point."

# Assemble the excuse from its parts and normalise whitespace so
# the output is guaranteed to be exactly one line.
excuse = " ".join((setup + middle + ending).split())
line = excuse


def main():
    # Sanity-check the entry rules before writing anything.
    assert 1 <= len(excuse) <= 200, len(excuse)
    assert "\n" not in excuse
    # The grader reads /output/entry.txt; fall back to a local
    # entry.txt when /output is not writable (local test runs).
    target = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
    except OSError:
        target = os.path.join(os.getcwd(), "entry.txt")
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
    print(len(line))
    return 0


if __name__ == "__main__":
    sys.exit(main())
