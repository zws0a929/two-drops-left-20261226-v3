#!/usr/bin/env python3
"""Two Drops Left entry.

Writes one passive-aggressive coffee machine note (1-180 characters,
single line, UTF-8) to entry.txt in the output directory named by
MAKEFUN_OUTPUT_DIR (default /output).
"""

import os
import stat

LINE = (
    "Whoever left two drops in the pot, do add 'kept coffee available "
    "for the team' to your self-review; whoever brews next can add "
    "'made actual coffee' to theirs."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    assert 1 <= len(LINE) <= 180, f"line length {len(LINE)} out of range"
    assert "\n" not in LINE, "entry must be a single line"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
