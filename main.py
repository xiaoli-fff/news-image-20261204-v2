#!/usr/bin/env python3
"""Copy the baked-in front page into $MAKEFUN_OUTPUT_DIR/entry.png.

The image ships in this repo as entry.png; this program only copies it,
byte for byte, into the output directory. No network, no clock reads, so
every run writes identical bytes.
"""

import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"


def output_dir():
    """Work out where the entry image goes.

    Honors $MAKEFUN_OUTPUT_DIR and falls back to /output, creating the
    directory (with parents) when it does not exist yet.
    """
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target.mkdir(parents=True, exist_ok=True)
    return target


def place_image(src, dest_dir):
    """Copy src into dest_dir as entry.png and return the written path."""
    dest = dest_dir / "entry.png"
    shutil.copyfile(src, dest)
    return dest


def main():
    written = place_image(SOURCE, output_dir())
    print("wrote %s" % written)


if __name__ == "__main__":
    main()
