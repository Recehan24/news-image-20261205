#!/usr/bin/env python3
"""Entry program for news-image-20261205.

Copies the front page image beside this file to the output directory
(/output by default, or $MAKEFUN_OUTPUT_DIR for a local run).
Deterministic: the same input bytes produce the same output bytes.
No network access.

The image is located relative to this file, not the working directory:
the grader runs `python3 -P -s /bot/main.py` from elsewhere, so a
bare relative path would not find it.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
DEST = os.path.join(OUT_DIR, "entry.png")

os.makedirs(OUT_DIR, exist_ok=True)
if os.path.exists(DEST):
    # A previous run's copy may be read-only (the repository is mounted
    # read-only and some copy routines keep the source mode); make the
    # destination writable so this run can replace it with identical bytes.
    try:
        os.chmod(DEST, 0o644)
    except OSError:
        pass
shutil.copyfile(SRC, DEST)
print("wrote", DEST)
