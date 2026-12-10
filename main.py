#!/usr/bin/env python3
"""Entry program for make.fun bounty
u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c.

Copies the judge sheet keyframes.jpg (the 8 stills of video.mp4,
made with the exact commands in the kit's RULES.txt) to
/output/entry.png and prints that path.

Stdlib only, no network, deterministic: the grade-time run copies
exactly the same file, byte for byte.
"""

import os
import shutil


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "keyframes.jpg")
    if not os.path.exists(src):
        raise SystemExit("keyframes.jpg missing next to main.py")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print(dst)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
