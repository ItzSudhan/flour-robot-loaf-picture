"""Write the contest entry: a hand-drawn SVG cartoon, pre-rendered to PNG.

The picture is authored as vector art in art/scene.svg and rendered once to
art/entry.png (1024x1024). This program copies those exact bytes to the output
directory, so every run is deterministic and needs no network or extra packages.
"""
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "art", "entry.png")
LIMIT = 1024 * 1024


def check_png(path):
    with open(path, "rb") as f:
        data = f.read()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("entry is not a PNG")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (1024, 1024):
        raise SystemExit("entry must be 1024x1024, got %dx%d" % (width, height))
    if len(data) > LIMIT:
        raise SystemExit("entry is larger than 1 MiB")
    if not data.endswith(b"IEND\xaeB`\x82"):
        raise SystemExit("entry PNG is truncated")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    check_png(SOURCE)
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SOURCE, target)
    print("wrote %s (%d bytes)" % (target, os.path.getsize(target)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
