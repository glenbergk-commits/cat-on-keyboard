#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Delivery runner for "Deny Everything: The Cat on the Keyboard".

Two programs live in this repository.  artwork.py is the painter:
it draws the tabby, the keyboard and the incriminating screen full
of gibberish out of fixed Pillow geometry, and its output never
changes between runs.  This file has the duller job.  The grading
sandbox ships only the Python standard library, with no Pillow in
it, so the entry program carries the finished picture along and
puts it where the grader expects to find it:

    $MAKEFUN_OUTPUT_DIR/entry.png   if the variable is set,
    /output/entry.png               otherwise.

The copy is checked by size before success is reported; a truncated
delivery raises instead of slipping through quietly.
"""

import os
import sys

NAME = "entry.png"
BLOCK = 32 * 1024


def here_picture():
    """Path of the picture stored beside this program."""
    return os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        NAME)


def target_picture():
    """Path the grader reads the picture from."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(folder, NAME)


def copy_checked(src, dst):
    folder = os.path.dirname(dst)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(src, "rb") as fin, open(dst, "wb") as fout:
        while True:
            chunk = fin.read(BLOCK)
            if not chunk:
                break
            fout.write(chunk)
    if os.path.getsize(src) != os.path.getsize(dst):
        raise IOError("copy ended up the wrong size: " + dst)


def main():
    copy_checked(here_picture(), target_picture())
    print("delivered", target_picture())
    return 0


if __name__ == "__main__":
    sys.exit(main())
