#!/usr/bin/env python3
"""Write the fake standup update to /output/entry.txt (or argv[1] / ENTRY_OUTPUT)."""
import os
import sys

# Final after maturation (147 chars; 148 with the trailing newline the
# gate counts, under the 160 cap): "full-day" answers the brief's day
# spent on one semicolon, the sentence itself now contains a working
# semicolon (the missing one, restored), and "no blockers, release is
# green" is authentic standup cadence. Concrete stake kept from draft
# 1: checkout deploys frozen, an incident closed. See docs/kandidat.md
# for the beat-by-beat critique and the backup candidate.
ENTRY = (
    "Yesterday I led full-day remediation of one missing semicolon, "
    "unblocking checkout deploys and closing the incident; no "
    "blockers, release is green."
)


def main() -> None:
    output = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(output)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
