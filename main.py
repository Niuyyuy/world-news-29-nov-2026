#!/usr/bin/env python3
"""Publish the reviewed front page for 29 November 2026.

Copies the entry.png that draw.py rendered into the directory the
grader provides (MAKEFUN_OUTPUT_DIR, falling back to /output),
after checking the reviewed image is a complete 1024x1024 PNG
under 1 MiB, and verifies the published copy by SHA-256.

Standard library only; no network, no clock reads, deterministic.
"""
import hashlib
import os
import shutil
import struct
import sys
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
MAX_BYTES = 1048576
WANT_W, WANT_H = 1024, 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def inspect_png(path):
    """Return (width, height) after walking every chunk and its CRC."""
    with open(path, "rb") as handle:
        blob = handle.read()
    if len(blob) < 8 or blob[:8] != PNG_MAGIC:
        raise SystemExit("not a PNG file: %s" % path)
    if len(blob) > MAX_BYTES:
        raise SystemExit("entry.png over 1 MiB: %d bytes" % len(blob))
    pos, width, height = 8, None, None
    while pos + 8 <= len(blob):
        size = struct.unpack(">I", blob[pos:pos + 4])[0]
        kind = blob[pos + 4:pos + 8]
        end = pos + 8 + size + 4
        if end > len(blob):
            raise SystemExit("truncated PNG chunk %r" % kind)
        crc = struct.unpack(">I", blob[end - 4:end])[0]
        if zlib.crc32(blob[pos + 4:end - 4]) & 0xFFFFFFFF != crc:
            raise SystemExit("bad CRC in PNG chunk %r" % kind)
        if kind == b"IHDR":
            width, height = struct.unpack(">II", blob[pos + 8:pos + 16])
        pos = end
        if kind == b"IEND":
            break
    else:
        raise SystemExit("PNG has no IEND chunk")
    if width != WANT_W or height != WANT_H:
        raise SystemExit("entry.png is %sx%s, want 1024x1024"
                         % (width, height))
    return width, height


def check_published(out_dir):
    """Re-check a published copy against the reviewed image."""
    target = os.path.join(out_dir, "entry.png")
    if not os.path.exists(target):
        raise SystemExit("no published copy at %s" % target)
    inspect_png(target)
    want = sha256_of(SOURCE)
    got = sha256_of(target)
    if want != got:
        raise SystemExit("published copy differs from reviewed image")
    print("verified %s (%d bytes, sha256 %s)"
          % (target, os.path.getsize(target), got))


def publish():
    inspect_png(SOURCE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SOURCE, target)
    want = sha256_of(SOURCE)
    got = sha256_of(target)
    if want != got:
        raise SystemExit("published copy hash mismatch: %s != %s"
                         % (got, want))
    print("published %s (%d bytes, sha256 %s)"
          % (target, os.path.getsize(target), got))


def main(argv):
    if argv and argv[0] == "--verify":
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        check_published(out_dir)
        return 0
    if argv:
        print("usage: main.py [--verify]", file=sys.stderr)
        return 2
    publish()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
