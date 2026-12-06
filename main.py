#!/usr/bin/env python3
"""Last Slice, One Line — make.fun entry.

Writes one line, in the voice of the last slice of pizza left in the
box that nobody took, to /output/entry.txt.

The line: five brothers taken, Dave comes back — not for the slice,
but for the coupon inside the lid. One scene, one human acting at the
second beat, and the slice loses its last hope at the final beat
(passed over for a paper coupon). Deterministic: the same text on
every run, no network, no model calls.
"""

import os

ENTRY = (
    "All five of my brothers left in Dave's hands — he came back "
    "for the box, not me, just the coupon inside the lid."
)


def main() -> None:
    # The gate accepts 1-140 characters; fail loudly instead of
    # shipping an invalid entry. One line only: no newline inside.
    assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
