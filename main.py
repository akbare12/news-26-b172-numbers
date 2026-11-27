#!/usr/bin/env python3
"""Entry point for the b172 numbers entry (news-image-20261126).

The image itself is rendered at build time by gen.py (Pillow) and committed
as entry.png next to this file. The grader runs with the standard library
only, so this program uses nothing but os and shutil: it copies entry.png
into the output directory the grader provides and verifies the copy.

The destination is os.path.join(os.environ.get('MAKEFUN_OUTPUT_DIR',
'out'), 'entry.png') -- never next to this file, because the grader may run
from a read-only copy of the repository.
"""
import hashlib
import os
import shutil
import sys

# The rendered image lives next to this program in the repository.
HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")

# The grader sets MAKEFUN_OUTPUT_DIR; fall back to a local out/ dir.
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
DEST = os.path.join(OUTPUT_DIR, "entry.png")

# One mebibyte, the competition's hard cap on the entry file.
MAX_BYTES = 1048576


def sha256_of(path):
    """Return the hex SHA-256 digest of the file at path.

    The digest is computed in 64 KiB chunks so even a large entry never
    needs to be held whole in memory.
    """
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    if not os.path.isfile(SOURCE):
        print("entry.png missing next to main.py: %s" % SOURCE,
              file=sys.stderr)
        return 1
    size = os.path.getsize(SOURCE)
    if size > MAX_BYTES:
        print("entry.png is %d bytes, over the 1 MiB cap" % size,
              file=sys.stderr)
        return 1
    if size == 0:
        print("entry.png is empty", file=sys.stderr)
        return 1
    # PNG magic bytes: the gate tells PNG apart from JPEG by first bytes.
    with open(SOURCE, "rb") as handle:
        magic = handle.read(8)
    if magic != b"\x89PNG\r\n\x1a\n":
        print("entry.png does not start with PNG magic bytes",
              file=sys.stderr)
        return 1
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, DEST)
    if sha256_of(DEST) != sha256_of(SOURCE):
        print("copy mismatch: destination digest differs", file=sys.stderr)
        return 1
    print("wrote %s (%d bytes, sha256=%s)"
          % (DEST, os.path.getsize(DEST), sha256_of(DEST)))
    print("entry ready: one image, Thursday 26 November 2026, 50 stories")
    return 0


if __name__ == "__main__":
    sys.exit(main())
