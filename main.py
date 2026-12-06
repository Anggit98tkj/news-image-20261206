#!/usr/bin/env python3
"""news-image-20261206 entry: write the front page image to /output/entry.png.

The image is drawn at build time by draw_entry.py and shipped in this
repository as entry.png. This program only copies it, using the standard
library, so it runs with no network and writes the same bytes every run.
"""

import os
import shutil
import struct
import sys

MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def png_size(path):
    """Read width and height from the PNG IHDR chunk (stdlib only)."""
    with open(path, "rb") as fh:
        head = fh.read(33)
    if head[:8] != b"\x89PNG\r\n\x1a\n" or head[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")

    size = os.path.getsize(src)
    if size > MAX_BYTES:
        print(f"entry.png is {size} bytes, over the 1 MiB limit", file=sys.stderr)
        return 1
    dims = png_size(src)
    if dims is None:
        print("entry.png is not a PNG", file=sys.stderr)
        return 1
    if dims[0] > MAX_SIDE or dims[1] > MAX_SIDE:
        print(f"entry.png is {dims[0]}x{dims[1]}, over the 1024x1024 limit",
              file=sys.stderr)
        return 1

    shutil.copyfile(src, dst)
    print(f"wrote {dst} ({dims[0]}x{dims[1]}, {size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
