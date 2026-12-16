#!/usr/bin/env python3
"""Loaf Achieved entry: the flour-dusted robot and its lopsided first sourdough.

The scene is painted by hand as vector art in art/scene.svg and rendered once
to art/entry.png. Running this program loads that PNG, confirms it is a
1024 by 1024 PNG, and saves it as entry.png in $MAKEFUN_OUTPUT_DIR (or
/output). It uses only the standard library and gives the same bytes each run.
"""
import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROBOT_LOAF_PNG = os.path.join(HERE, "art", "entry.png")
SIGNATURE = b"\x89PNG\r\n\x1a\n"
SIDE_PX = 1024
ONE_MIB = 1024 * 1024
IEND_CHUNK = b"\x00\x00\x00\x00IEND\xaeB`\x82"  # zero length + type + CRC


def load_robot_loaf(path):
    """Load the rendered robot-and-loaf picture as bytes."""
    with open(path, "rb") as picture_file:
        return picture_file.read()


def picture_size(data):
    """Width and height from the IHDR chunk that opens every PNG."""
    if data[:8] != SIGNATURE:
        raise ValueError("the robot picture is not a PNG")
    if data[12:16] != b"IHDR":
        raise ValueError("the robot picture is missing its IHDR header")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def save_entry(data, folder):
    """Write the picture to folder/entry.png and return the path."""
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.png")
    with open(target, "wb") as out_file:
        out_file.write(data)
    return target


def validate_robot_loaf(data):
    """Apply the scorer's gate: a whole 1024x1024 PNG of at most 1 MiB."""
    width, height = picture_size(data)
    if width != SIDE_PX or height != SIDE_PX:
        raise ValueError("the robot picture is %dx%d, not 1024x1024" % (width, height))
    if len(data) > ONE_MIB:
        raise ValueError("the robot picture is %d bytes; the limit is %d (1 MiB)"
                         % (len(data), ONE_MIB))
    if data[-12:] != IEND_CHUNK:
        raise ValueError("the robot picture looks truncated: it does not end in IEND")


def main():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        data = load_robot_loaf(ROBOT_LOAF_PNG)
        validate_robot_loaf(data)
    except (OSError, ValueError) as err:
        print("Loaf Achieved entry not written: %s" % err, file=sys.stderr)
        return 1
    target = save_entry(data, folder)
    print("robot and loaf saved to %s (%d bytes)" % (target, len(data)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
