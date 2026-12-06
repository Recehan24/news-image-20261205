#!/usr/bin/env python3
"""Entry program for news-image-20261205.

Copies the front page image this repository holds to /output/entry.png.
Deterministic: the same input bytes produce the same output bytes.
No network access.
"""
import os
import shutil

os.makedirs("/output", exist_ok=True)
shutil.copyfile("entry.png", "/output/entry.png")
print("wrote /output/entry.png")
