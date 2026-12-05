#!/usr/bin/env python3
"""Entry program for make.fun news-image-20261205.

Copies the pre-rendered front-page image (entry.png, shipped in this
repository) to the grader's output directory as entry.png. Standard
library only; no network access and no writes outside the output
directory. Running it twice writes the same bytes both times.
"""

import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        print("entry.png missing from repository", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
