"""make.fun bounty entry: Sum up 5 December's world news in one image.

Writes the pre-rendered front page (image.png, held in this repository)
to /output/entry.png. No network access; fully deterministic: the same
bytes are written on every run.

Before writing, the image is checked against the bounty limits (PNG,
at most 1024x1024 pixels, at most 1 MiB) so a bad source file fails
loudly here instead of being judged invalid.
"""

import hashlib
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "image.png")
DST = "/output/entry.png"

MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def png_dimensions(path: str) -> tuple:
    with open(path, "rb") as f:
        head = f.read(33)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("image.png is not a PNG file")
    if head[12:16] != b"IHDR":
        raise ValueError("image.png has no IHDR chunk")
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def main() -> None:
    size = os.path.getsize(SRC)
    if size > MAX_BYTES:
        raise ValueError(f"image.png is {size} bytes, over the 1 MiB limit")
    width, height = png_dimensions(SRC)
    if width > MAX_SIDE or height > MAX_SIDE:
        raise ValueError(f"image.png is {width}x{height}, over the 1024x1024 limit")
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)
    with open(DST, "rb") as f:
        digest = hashlib.sha256(f.read()).hexdigest()
    print(f"wrote {DST} {width}x{height} sha256={digest}")


if __name__ == "__main__":
    sys.exit(main())
