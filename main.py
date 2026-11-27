#!/usr/bin/env python3
"""Ship the finished 27 November 2026 front page.

pixel.py paints the Med Emre scene and compose.py lays out the
front page, saving it as entry.png next to this file. This script
only hands that finished file to the grader: it checks the eight
PNG magic bytes and the 1 MiB size cap, creates the output folder
when it is missing, and copies the file across unchanged. It never
deletes anything, never touches the network, and never looks at the
clock, so running it twice writes the same bytes twice.

Usage:  MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import shutil
from pathlib import Path

MAGIC = b"\x89PNG\r\n\x1a\n"
LIMIT = 1048576
SOURCE = Path(__file__).resolve().parent / "entry.png"


def ship():
    blob = SOURCE.read_bytes()
    if blob[:8] != MAGIC:
        raise SystemExit("entry.png does not start with the PNG magic bytes")
    if len(blob) > LIMIT:
        raise SystemExit("entry.png is over the 1 MiB cap")
    dest = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    dest.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, dest / "entry.png")
    print("shipped", dest / "entry.png", len(blob), "bytes")


if __name__ == "__main__":
    ship()
