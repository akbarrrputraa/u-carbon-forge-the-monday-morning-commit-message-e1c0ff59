#!/usr/bin/env python3
"""The Monday Morning Commit Message — make.fun entry.

Writes a single original, funny one-line git commit message to
/output/entry.txt: why production broke on Monday morning.

The line is fixed text, so the program is fully deterministic:
two runs produce byte-identical output, and it always exits 0.
Standard library only; no network, no secrets, no input.
"""

import os

# The line: a Friday deploy that passed every test except the one
# where anyone actually uses the thing — the classic Monday-morning
# ambush, in commit-message voice. Short, plausible, and the reversal
# lands in the last clause, where a commit message puts the blame.
LINE = "fix: production broke on Monday morning because Friday's deploy passed every test except the one where users use it"

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    """Write the commit message to /output/entry.txt and echo it."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
