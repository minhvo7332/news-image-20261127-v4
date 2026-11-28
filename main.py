#!/usr/bin/env python3
"""Publish the front page for Friday 27 November 2026.

The image is rendered ahead of time by draw_frontpage.py and shipped in
this repository as entry.png. This program only places that file where the
grader expects it, after checking it is a whole PNG inside the size cap.
It never touches the network and writes the same bytes on every run.
"""
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
SIZE_CAP = 1_048_576


def fail(message):
    print(f"entry: {message}", file=sys.stderr)
    raise SystemExit(1)


def main():
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    data = SOURCE.read_bytes()
    if not data.startswith(PNG_MAGIC):
        fail("entry.png is not a PNG file")
    if len(data) > SIZE_CAP:
        fail(f"entry.png is {len(data)} bytes, over the 1 MiB cap")
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.png"
    target.write_bytes(data)
    os.chmod(target, 0o644)
    print(f"wrote {target} ({len(data)} bytes)")


if __name__ == "__main__":
    main()
