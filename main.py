#!/usr/bin/env python3
"""Aica Loaf Robot — make.fun entry.

Copies the bundled entry.png (1024x1024 PNG, max 1 MiB) to
/output/entry.png, falling back to ./output/entry.png.
Standard library only; byte-identical on every run.
"""
import os
import shutil
import sys

MAX_BYTES = 1024 * 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def source_path():
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")


def validate(path):
    size = os.path.getsize(path)
    if size == 0 or size > MAX_BYTES:
        raise ValueError("entry.png must be 1..%d bytes, got %d" % (MAX_BYTES, size))
    with open(path, "rb") as fh:
        if fh.read(len(PNG_SIGNATURE)) != PNG_SIGNATURE:
            raise ValueError("entry.png is not a PNG")
    return size


def output_path():
    for base in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(base, exist_ok=True)
            probe = os.path.join(base, ".probe")
            with open(probe, "w", encoding="utf-8") as fh:
                fh.write("ok")
            os.remove(probe)
            return os.path.join(base, "entry.png")
        except OSError:
            continue
    raise OSError("no writable output directory")


def main():
    src = source_path()
    validate(src)
    dst = output_path()
    shutil.copyfile(src, dst)
    print(dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
