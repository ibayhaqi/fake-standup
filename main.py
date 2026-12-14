#!/usr/bin/env python3
"""Write the fake standup update to /output/entry.txt (or argv[1] / ENTRY_OUTPUT)."""
import os
import sys

# Final maturation 2026-12-14 (candidate K, 155 chars; 156 with the
# trailing newline the gate counts, under the 160 cap): against the
# visible top rivals -- lufiaq's strong wit ("top half of line 214's
# semicolon... Q3 fast-follow") and ariaeren's ("load-bearing
# semicolon... 45-minute postmortem") -- K keeps the concrete money
# flow (checkout revenue held hostage, then freed), adds its own wit
# twist ("put it on call": the semicolon itself takes the pager), and
# keeps the full standup beat ("full-day", "no blockers, release is
# green", plus a working semicolon joining the sentence). That named
# stake + consequence is what the generic weakest visible entries
# (ming5687 / gift91608-star) lack. See docs/kandidat.md.
ENTRY = (
    "Yesterday I led full-day remediation of checkout's missing "
    "semicolon, freed the revenue it held hostage, and put it on "
    "call; no blockers, release is green."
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
