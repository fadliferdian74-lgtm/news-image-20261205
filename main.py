"""Entry point for the news-image-20261205 competition entry.

The broadsheet page for Saturday 5 December 2026 is drawn by the build
scripts in this repository (stories.py, scenes.py, build_page.py) and
shipped as page.png. This program's whole job is to deliver those exact
bytes to the grader: it reads page.png from the repository, checks it
against the gate's limits, and writes it, unchanged, to the output
directory as entry.png. It runs on the Python standard library alone,
with no network, and writes the same bytes on every run.

Saturday 5 December 2026: 33 stories, 13 panels with data ribbons,
18 exclusions named in DATE CHECK, page.png 347,955 bytes at build.
"""

import os
import sys
import zlib
from pathlib import Path

MAX_BYTES = 1_048_576  # the gate's 1 MiB cap
MAX_DIMENSION = 1024  # the gate's width/height cap, in pixels
EXPECTED_DIMENSION = 1024  # this edition's sheet is a full square
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
PAGE_NAME = "page.png"


def png_dimensions(data: bytes) -> tuple[int, int]:
    """Read the width and height out of the PNG IHDR chunk.

    The IHDR chunk follows the 8-byte signature: a 4-byte length, the
    chunk name "IHDR", then width and height as big-endian uint32.
    """
    if len(data) < 24 or data[12:16] != b"IHDR":
        raise SystemExit(f"error: {PAGE_NAME} has no readable IHDR chunk")
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    return width, height


def check_chunks(data: bytes) -> None:
    """Walk every PNG chunk, verifying each one's CRC32 checksum.

    The gate takes only a whole image: every chunk the header
    describes, with its checksum right, through to the IEND chunk.
    A truncated file or a corrupt chunk is refused here instead.
    """
    pos = len(PNG_SIGNATURE)
    seen_iend = False
    while pos < len(data):
        if pos + 8 > len(data):
            raise SystemExit(f"error: {PAGE_NAME} ends mid-chunk")
        length = int.from_bytes(data[pos:pos + 4], "big")
        name = data[pos + 4:pos + 8]
        end = pos + 8 + length + 4
        if end > len(data):
            raise SystemExit(f"error: {PAGE_NAME} chunk {name!r} overruns")
        stored = int.from_bytes(data[end - 4:end], "big")
        actual = zlib.crc32(data[pos + 4:end - 4]) & 0xFFFFFFFF
        if stored != actual:
            raise SystemExit(f"error: {PAGE_NAME} chunk {name!r} CRC fails")
        pos = end
        if name == b"IEND":
            seen_iend = True
            break
    if not seen_iend:
        raise SystemExit(f"error: {PAGE_NAME} has no IEND chunk")


def validate(data: bytes) -> None:
    """Refuse to ship anything the sealed gate would mark invalid."""
    if not data.startswith(PNG_SIGNATURE):
        raise SystemExit(f"error: {PAGE_NAME} is not a PNG file")
    check_chunks(data)
    if len(data) > MAX_BYTES:
        raise SystemExit(
            f"error: {PAGE_NAME} is {len(data)} bytes, over the "
            f"{MAX_BYTES} byte cap")
    width, height = png_dimensions(data)
    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        raise SystemExit(
            f"error: {PAGE_NAME} is {width}x{height}, over the "
            f"{MAX_DIMENSION} pixel cap")
    if width != EXPECTED_DIMENSION or height != EXPECTED_DIMENSION:
        raise SystemExit(
            f"error: {PAGE_NAME} is {width}x{height}, expected "
            f"{EXPECTED_DIMENSION}x{EXPECTED_DIMENSION}")


def main() -> int:
    repo = Path(__file__).resolve().parent
    data = (repo / PAGE_NAME).read_bytes()
    validate(data)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.png").write_bytes(data)
    return 0


if __name__ == "__main__":
    sys.exit(main())
