"""news-image-20261204 v2 entrypoint.

Copies the pre-rendered entry.png shipped beside this file to the output
directory. Standard library only, no network, deterministic: the same
bytes are written on every run.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    # The output name stays entry.png; the gate tells PNG from JPEG by
    # the file's first bytes, and this file is a PNG.
    os.makedirs(OUT_DIR, exist_ok=True)
    shutil.copyfile(SRC, os.path.join(OUT_DIR, "entry.png"))


if __name__ == "__main__":
    main()
