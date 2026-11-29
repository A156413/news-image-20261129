#!/usr/bin/env python3
"""Ship the committed 29 November 2026 news image.

Pure standard library. The entry image is drawn locally at build time and
committed as entry.png; this program only copies it to the output
directory, verifies its PNG header declares 1024x1024, and makes it
world-readable. It draws nothing at runtime (no Pillow in the grader).
"""
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    with open(SRC, "rb") as fh:
        head = fh.read(33)
    if len(head) < 33 or head[:8] != b"\x89PNG\r\n\x1a\n":
        sys.exit("entry.png is not a PNG file")
    if head[12:16] != b"IHDR":
        sys.exit("entry.png has no IHDR chunk")
    width, height = struct.unpack(">II", head[16:24])
    if (width, height) != (1024, 1024):
        sys.exit("entry.png is %dx%d, expected 1024x1024" % (width, height))
    shutil.copyfile(SRC, dst)
    os.chmod(dst, 0o644)
    print("wrote %s (%dx%d)" % (dst, width, height))


if __name__ == "__main__":
    main()
