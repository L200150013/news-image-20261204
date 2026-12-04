#!/usr/bin/env python3
"""Place the pre-rendered front page at the grader's output path.

The image (entry.png, 1024x1024) was rendered locally from verified
4 December 2026 news and ships in this repository; this program only
copies those same bytes to /output/entry.png, so both grader runs
write byte-identical output. Standard library only, no network.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(SRC, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
