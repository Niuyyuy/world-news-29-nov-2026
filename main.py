#!/usr/bin/env python3
"""Ship the reviewed front page for 29 November 2026.

Takes the entry.png that draw.py produced and copies it into the
folder the grader hands over through MAKEFUN_OUTPUT_DIR, defaulting
to /output. Before copying, the image is walked chunk by chunk to
confirm it is a genuine 1024x1024 PNG under 1 MiB with sound CRCs;
after copying, the two files are compared by SHA-256 so a partial
write can never pass silently. `main.py --verify` repeats the same
checks on a published copy without touching it.

Standard library only. No network, no clock, deterministic.
"""
import hashlib
import os
import shutil
import struct
import sys
import zlib

BASE = os.path.dirname(os.path.abspath(__file__))
REVIEWED = os.path.join(BASE, "entry.png")
LIMIT = 1048576
SIDE = 1024
MAGIC = b"\x89PNG\r\n\x1a\n"


def sha256_file(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for block in iter(lambda: handle.read(65536), b""):
            digest.update(block)
    return digest.hexdigest()


def check_png_bytes(path):
    """Walk a PNG's chunks, checking CRCs, and return its size."""
    with open(path, "rb") as handle:
        blob = handle.read()
    if len(blob) < 8 or blob[:8] != MAGIC:
        raise SystemExit("not a PNG file: %s" % path)
    if len(blob) > LIMIT:
        raise SystemExit("entry.png over 1 MiB: %d bytes" % len(blob))
    pos, width, height, saw_end = 8, None, None, False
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
            saw_end = True
            break
    if not saw_end:
        raise SystemExit("PNG has no IEND chunk")
    if width != SIDE or height != SIDE:
        raise SystemExit("entry.png is %sx%s, want 1024x1024"
                         % (width, height))
    return width, height


def publish_entry():
    check_png_bytes(REVIEWED)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(REVIEWED, target)
    want = sha256_file(REVIEWED)
    got = sha256_file(target)
    if want != got:
        raise SystemExit("published copy hash mismatch: %s != %s"
                         % (got, want))
    print("published %s (%d bytes, sha256 %s)"
          % (target, os.path.getsize(target), got))


def verify_entry():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    target = os.path.join(out_dir, "entry.png")
    if not os.path.exists(target):
        raise SystemExit("no published copy at %s" % target)
    check_png_bytes(target)
    want = sha256_file(REVIEWED)
    got = sha256_file(target)
    if want != got:
        raise SystemExit("published copy differs from reviewed image")
    print("verified %s (%d bytes, sha256 %s)"
          % (target, os.path.getsize(target), got))


def entry_point(argv):
    if argv and argv[0] == "--verify":
        verify_entry()
        return 0
    if argv:
        print("usage: main.py [--verify]", file=sys.stderr)
        return 2
    publish_entry()
    return 0


if __name__ == "__main__":
    sys.exit(entry_point(sys.argv[1:]))
