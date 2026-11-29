#!/usr/bin/env python3
"""Ship the 29 November 2026 news poster to the grading output folder.

The poster itself is rendered ahead of time (see draw_poster.py) and
committed to this repository as entry.png. The grading sandbox has no
Pillow, so this shipper does no drawing at all: it only moves the
committed image into place, using the Python standard library.

Before it reports success it guarantees four things:
  * the bundled file really is a PNG (magic bytes plus an IHDR chunk),
  * the picture is 1024 by 1024, as the competition requires,
  * the copy lands in MAKEFUN_OUTPUT_DIR (or /output when that variable
    is unset or blank) with mode 0644, so the collector can read it,
  * the copy holds exactly the same bytes as the bundled file.
"""

import os
import struct
import sys

IMAGE_NAME = "entry.png"
EXPECTED_SIZE = (1024, 1024)
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
READABLE = 0o644

# Bytes 12..15 of a PNG must spell IHDR; the width and height follow as
# two big-endian unsigned 32-bit integers at offsets 16 and 20.
IHDR_TAG = b"IHDR"
HEADER_LEN = 33


def bundled_image():
    """Absolute path of the entry.png committed next to this script."""
    folder = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(folder, IMAGE_NAME)


def target_folder():
    """Where the finished image goes: env var first, /output otherwise."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if not chosen.strip():
        return "/output"
    return chosen


def fail(message):
    """Print the problem to stderr and stop with a non-zero exit."""
    print("main.py: " + message, file=sys.stderr)
    raise SystemExit(1)


def check_png(path):
    """Read the bundled header and return (width, height), or stop."""
    with open(path, "rb") as handle:
        header = handle.read(HEADER_LEN)
    if len(header) < HEADER_LEN:
        fail("%s is too short to be a PNG file" % IMAGE_NAME)
    if header[:8] != PNG_MAGIC:
        fail("%s does not start with the PNG signature" % IMAGE_NAME)
    if header[12:16] != IHDR_TAG:
        fail("%s has no IHDR chunk" % IMAGE_NAME)
    width, height = struct.unpack(">II", header[16:24])
    if (width, height) != EXPECTED_SIZE:
        fail("%s is %dx%d, expected %dx%d"
             % (IMAGE_NAME, width, height,
                EXPECTED_SIZE[0], EXPECTED_SIZE[1]))
    return width, height


def ship(source, destination):
    """Copy the image byte for byte and make the copy world-readable."""
    with open(source, "rb") as handle:
        payload = handle.read()
    with open(destination, "wb") as handle:
        handle.write(payload)
    os.chmod(destination, READABLE)
    mode = os.stat(destination).st_mode & 0o777
    if mode != READABLE:
        fail("bad mode on %s: %o, expected %o"
             % (destination, mode, READABLE))
    copied = os.path.getsize(destination)
    if copied != len(payload):
        fail("short copy: wrote %d of %d bytes" % (copied, len(payload)))
    return len(payload)


def main():
    source = bundled_image()
    width, height = check_png(source)
    folder = target_folder()
    os.makedirs(folder, exist_ok=True)
    destination = os.path.join(folder, IMAGE_NAME)
    total = ship(source, destination)
    print("wrote %s (%dx%d, %d bytes)" % (destination, width, height, total))


if __name__ == "__main__":
    main()
