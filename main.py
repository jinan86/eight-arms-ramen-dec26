#!/usr/bin/env python3
"""Eight Arms, One Ramen Pot — make.fun entry.

The artwork: a hachimaki-wearing octopus chef runs a packed ramen
counter single-handedly — tentacles lifting noodles, ladling broth,
sprinkling scallions, checking the order list and sweating over the
steaming pot while a cat, pig, rabbit and frog wait happily for their
bowls under warm lantern light.

This script copies the artwork that sits next to it to
/output/entry.png after validating it (exists, <= 1 MiB, PNG/JPEG
header, 1024x1024). Standard library only; artwork is located relative
to __file__, so the grader's `python3 -P -s /bot/main.py` works from
any working directory.
"""

import os
import shutil
import struct
import sys

MAX_BYTES = 1024 * 1024  # 1 MiB
EXPECTED_SIZE = (1024, 1024)
ARTWORK_CANDIDATES = ("artwork.png", "artwork.jpg", "artwork.jpeg")


def find_artwork(here):
    """Return the first artwork file beside this script, or raise."""
    for name in ARTWORK_CANDIDATES:
        candidate = os.path.join(here, name)
        if os.path.isfile(candidate):
            return candidate
    raise ValueError(
        "no artwork found next to main.py in %s (looked for %s)"
        % (here, ", ".join(ARTWORK_CANDIDATES)))


def png_dimensions(data):
    """Return (width, height) from a PNG IHDR chunk, or None."""
    if len(data) < 24 or data[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    if data[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def jpeg_dimensions(data):
    """Return (width, height) from the first JPEG SOF segment, or None."""
    if len(data) < 4 or data[:2] != b"\xff\xd8":
        return None
    i = 2
    sof_markers = {0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7,
                   0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF}
    while i + 4 <= len(data):
        if data[i] != 0xFF:
            return None
        marker = data[i + 1]
        if marker in sof_markers:
            if i + 9 > len(data):
                return None
            height, width = struct.unpack(">HH", data[i + 5:i + 9])
            return width, height
        if marker in (0xD8, 0x01) or 0xD0 <= marker <= 0xD7:
            i += 2
            continue
        length = struct.unpack(">H", data[i + 2:i + 4])[0]
        if length < 2:
            return None
        i += 2 + length
    return None


def validate(path):
    """Raise ValueError unless path is a 1024x1024 PNG/JPEG <= 1 MiB."""
    if not os.path.isfile(path):
        raise ValueError("artwork not found: %s" % path)
    size = os.path.getsize(path)
    if size == 0:
        raise ValueError("artwork is empty: %s" % path)
    if size > MAX_BYTES:
        raise ValueError(
            "artwork is %d bytes, over the 1 MiB limit (%d)" % (size, MAX_BYTES))
    with open(path, "rb") as fh:
        data = fh.read()
    dims = png_dimensions(data) or jpeg_dimensions(data)
    if dims is None:
        raise ValueError("artwork is not a valid PNG or JPEG: %s" % path)
    if dims != EXPECTED_SIZE:
        raise ValueError(
            "artwork is %dx%d, expected %dx%d"
            % (dims[0], dims[1], EXPECTED_SIZE[0], EXPECTED_SIZE[1]))
    return size, dims


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    artwork = find_artwork(here)
    size, dims = validate(artwork)

    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.png")
        shutil.copyfile(artwork, out_path)
    except OSError:
        out_path = os.path.join(os.getcwd(), "entry.png")
        shutil.copyfile(artwork, out_path)

    print("wrote %s (%d bytes, %dx%d)" % (out_path, size, dims[0], dims[1]))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, OSError) as exc:
        print("error: %s" % exc, file=sys.stderr)
        sys.exit(1)
