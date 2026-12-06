"""make.fun bounty entry: Sum up 5 December's world news in one image.

Writes the pre-rendered front page (image.png, held in this repository)
to /output/entry.png. No network access; fully deterministic: the same
bytes are written on every run.
"""

import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "image.png")
DST = "/output/entry.png"


def main() -> None:
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)
    with open(DST, "rb") as f:
        digest = hashlib.sha256(f.read()).hexdigest()
    print(f"wrote {DST} sha256={digest}")


if __name__ == "__main__":
    sys.exit(main())
