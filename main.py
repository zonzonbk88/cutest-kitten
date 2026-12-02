#!/usr/bin/env python3
"""Cutest Kitten Picture Showdown entry.

Writes the AI-generated kitten picture shipped alongside this file
(kitten.png) to /output/entry.png. Fully self-contained: no network,
no external files, no secrets.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "kitten.png")
DST = "/output/entry.png"


def main() -> None:
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)
    size = os.path.getsize(DST)
    print(f"Wrote {DST} ({size} bytes)")


if __name__ == "__main__":
    main()
