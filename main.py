"""Entry program for news-image-20261203.

Copies the pre-rendered poster entry.png from this repository to the
output directory. Standard library only; no network, no randomness.
Deterministic: the same input bytes always produce the same output.
"""

import os
import struct
import sys

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1048576
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024


def check_png(data):
    """Validate magic bytes, size, and the IHDR width/height (stdlib only)."""
    if data[:8] != PNG_MAGIC:
        return "entry.png is not a PNG"
    if len(data) > MAX_BYTES:
        return "entry.png exceeds 1 MiB"
    if len(data) < 33 or data[12:16] != b"IHDR":
        return "entry.png has no IHDR chunk"
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        return "entry.png is %dx%d, expected 1024x1024" % (width, height)
    return None


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    with open(src, "rb") as fh:
        data = fh.read()
    error = check_png(data)
    if error is not None:
        sys.stderr.write(error + "\n")
        return 1
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    with open(dst, "wb") as fh:
        fh.write(data)
    # Verify the copy is byte-identical to the source before reporting success.
    with open(dst, "rb") as fh:
        written = fh.read()
    if written != data:
        sys.stderr.write("written entry.png does not match the source\n")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
