#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write a one-line tsukemen ramen recipe entry.

The entry takes a tsukemen angle: a spoon-coating gyokai broth served
apart from thick noodles that are boiled, ice-shocked, and dipped
rather than soaked, with lemon balancing the richness.

Output goes to ``$OUTPUT_DIR/entry.txt`` (default ``/output``) as the
entry text plus a single trailing newline, with mode 0644.
Stdlib only; no network, no randomness — byte-identical every run.
"""

import os
from pathlib import Path

ENTRY = (
    "Gyokai tsukemen: thick noodles boiled 8 minutes, ice-shocked, "
    "dipped—never soaked—in spoon-coating broth served apart, "
    "finished with a squeeze of lemon to cut the richness."
)
OUTPUT_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_MODE = 0o644


def write_entry(output_dir: Path) -> Path:
    """Write ENTRY plus a newline into output_dir and return the path."""
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / OUTPUT_FILENAME
    target.write_text(ENTRY + "\n", encoding="utf-8")
    target.chmod(OUTPUT_MODE)
    return target


def main() -> None:
    write_entry(Path(os.environ.get("OUTPUT_DIR", DEFAULT_OUTPUT_DIR)))


if __name__ == "__main__":
    main()
