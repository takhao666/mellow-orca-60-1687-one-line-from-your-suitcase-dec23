#!/usr/bin/env python3
"""Suitcase one-liner entry.

Told from the luggage's point of view: three airports of loyal
service repaid with sand, a damp swimsuit, and a charger for a phone
that no longer exists. The line below is the whole entry; this file
only has to deliver it, unchanged, to the output directory.
"""

import os
import sys

SUITCASE_GRIEVANCE = (
    "I carried you through three airports and all I got was sand in "
    "my zipper, one wet swimsuit, and a charger for a phone you "
    "don't own."
)


def first_writable(paths):
    """Walk the candidate folders and return the first usable one."""
    for raw in paths:
        if raw is None or str(raw).strip() == "":
            continue
        folder = os.path.abspath(str(raw))
        try:
            os.makedirs(folder, exist_ok=True)
        except OSError as err:
            print(f"skip {folder}: {err}", file=sys.stderr)
            continue
        if os.path.isdir(folder) and os.access(folder, os.W_OK):
            return folder
    return None


def run():
    chosen = first_writable(
        [os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output", "./output"]
    )
    if chosen is None:
        print("no writable output directory available", file=sys.stderr)
        return 1
    # Inventory check: all three grievances must survive any edit,
    # in the order the suitcase lists them.
    grievances = ("sand in my zipper", "one wet swimsuit", "charger")
    positions = [SUITCASE_GRIEVANCE.find(item) for item in grievances]
    if -1 in positions or positions != sorted(positions):
        print("grievance list is incomplete or reordered", file=sys.stderr)
        return 1
    if SUITCASE_GRIEVANCE.count(",") != 2:
        print("expected exactly two commas in the list", file=sys.stderr)
        return 1
    entry_path = os.path.join(chosen, "entry.txt")
    temporary = entry_path + ".part"
    with open(temporary, "w", encoding="utf-8", newline="\n") as stream:
        stream.write(SUITCASE_GRIEVANCE + "\n")
    os.replace(temporary, entry_path)
    size = os.path.getsize(entry_path)
    expected = len((SUITCASE_GRIEVANCE + "\n").encode("utf-8"))
    if size != expected:
        print(f"size mismatch: {size} != {expected}", file=sys.stderr)
        return 1
    print(f"{entry_path} ({size} bytes, grievances intact)")
    return 0


if __name__ == "__main__":
    sys.exit(run())
