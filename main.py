"""Entry program: Sum up 27 November 2026 world news in one image.

entry.png beside this file is the deliverable. The program checks
that it really is a 1024x1024 PNG of a sane size, copies it to
/output/entry.png and prints its sha256 so a reader can confirm the
bytes. Standard library only; no network, no randomness, and two
runs write identical bytes.
"""
import hashlib
import os
import struct
import sys

WANT = (1024, 1024)
SIG = b"\x89PNG\r\n\x1a\n"


def read_size(path):
    with open(path, "rb") as fh:
        blob = fh.read()
    if not blob.startswith(SIG):
        raise ValueError(path + ": missing PNG signature")
    if blob[12:16] != b"IHDR":
        raise ValueError(path + ": IHDR is not the first chunk")
    if not blob.endswith(b"IEND\xaeB`\x82"):
        raise ValueError(path + ": no IEND chunk at the end, file is cut")
    width, height, depth, colour = struct.unpack(">IIBB", blob[16:26])
    if depth != 8 or colour not in (2, 6):
        raise ValueError(path + ": want 8-bit RGB or RGBA, got depth %d "
                         "colour type %d" % (depth, colour))
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    size = read_size(src)
    if size != WANT:
        raise ValueError("entry.png is %sx%s, want %sx%s"
                         % (size + WANT))
    with open(src, "rb") as fh:
        data = fh.read()
    if not 100000 < len(data) <= 1048576:
        raise ValueError("entry.png size out of range: %d bytes" % len(data))
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.png", "wb") as fh:
        fh.write(data)
    sys.stdout.write("entry.png %dx%d %d bytes sha256=%s\n"
                     % (size[0], size[1], len(data),
                        hashlib.sha256(data).hexdigest()))


if __name__ == "__main__":
    main()
