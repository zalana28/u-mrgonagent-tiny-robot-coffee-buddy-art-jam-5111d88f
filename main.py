"""Tiny Robot Coffee Buddy Art Jam - entry program.

Copies the committed artwork assets/robot-coffee.png byte-for-byte to
<output>/entry.png. Deterministic: no clock, no randomness, no network,
and no other writes. The source is checked to be a whole PNG (magic
bytes) before copying, so a corrupt asset fails loudly here instead of
silently producing an invalid entry in the grader.
"""

import os
import shutil
import sys

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "assets", "robot-coffee.png")
    with open(source, "rb") as handle:
        magic = handle.read(len(PNG_MAGIC))
    if magic != PNG_MAGIC:
        print("error: assets/robot-coffee.png is not a PNG", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    destination = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, destination)
    print("wrote %s (%d bytes)" % (destination, os.path.getsize(destination)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
