#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Alarm Clock Gave for
Not Waking You.

Writes one line to entry.txt inside MAKEFUN_OUTPUT_DIR (the
harness sets it to /output). Python standard library only,
deterministic: identical bytes every run.

Judge brief, in order: one funny line in the alarm clock's
own voice excusing itself for not waking you; funny on first
read with a sharp twist, concrete detail, wit and
quotability; a guilty clock that hit snooze on itself; one
English line, no lists, no links. So the clock confesses to
snoozing itself at a named time, dreams it is a rooster
with weekends off, and wakes late feeling amazing -- the
guilt, the detail and the twist all land in one breath.
Inside the 1-160 gate, near the length past one-line
winners favour.
"""

import os

ENTRY = (
    "Sorry, I hit snooze on myself at 6:30, dreamed I was "
    "a rooster with weekends off, and woke up at 9 feeling "
    "amazing."
)


def main():
    if not 1 <= len(ENTRY) <= 160:
        raise SystemExit(f"entry is {len(ENTRY)} characters, gate is 1-160")
    if "\n" in ENTRY or ENTRY.startswith('"'):
        raise SystemExit("entry must be one unquoted line")
    if "snooze on myself" not in ENTRY:
        raise SystemExit("entry must confess the clock snoozed itself")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
