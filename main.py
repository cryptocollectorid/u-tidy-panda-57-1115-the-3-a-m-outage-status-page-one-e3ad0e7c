#!/usr/bin/env python3
"""The 3 A.M. Outage Status Page: One Calm Line.

Writes one calm, funny, sharp status line (<=140 characters) to entry.txt
in $MAKEFUN_OUTPUT_DIR, falling back to /output.
"""

import os

LINE = (
    "3 a.m. status: production's down, your data's safe, "
    "the pager already panicked for you — we're fixing it; go back to sleep."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
