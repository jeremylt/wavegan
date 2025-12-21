#!/usr/bin/env python3
"""Rename files by replacing spaces with underscores and removing some punctuation.

Usage:
  ./rename_spaces.py /path/to/dir

By default this only renames *files directly inside* the directory (non-recursive).
If a rename would overwrite an existing path, the file is skipped.
"""

from __future__ import annotations

import sys
from pathlib import Path


def main(argv: list[str]) -> int:
    if len(argv) > 2 or (len(argv) == 2 and argv[1] in {"-h", "--help"}):
        print(__doc__.strip())
        return 0 if len(argv) == 2 else 2

    directory = Path(argv[1]) if len(argv) == 2 else Path.cwd()

    if not directory.exists():
        print(f"Error: directory does not exist: {directory}", file=sys.stderr)
        return 2
    if not directory.is_dir():
        print(f"Error: not a directory: {directory}", file=sys.stderr)
        return 2

    renamed = 0
    skipped = 0

    for path in directory.iterdir():
        if not path.is_file():
            continue

        new_name = (
            path.name.replace(" ", "_")
            .replace("'", "")
            .replace("(", "")
            .replace(")", "")
            .replace(",", "")
        )
        if new_name == path.name:
            continue

        new_path = path.with_name(new_name)
        if new_path.exists():
            print(f"SKIP (would collide): {path.name} -> {new_name}")
            skipped += 1
            continue

        path.rename(new_path)
        print(f"OK: {path.name} -> {new_name}")
        renamed += 1

    print(f"Done. Renamed {renamed} file(s). Skipped {skipped} due to collisions.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
