#!/usr/bin/env python3
"""Who, Me? I Was Only Whistling.

A golden retriever sits primly in the wreckage of an exploded sofa
cushion, whistling innocently with musical notes floating away, wide
"who, me?" eyes darting sideways, a fluff beard on its chin and the
cushion's own button stuck right on its nose. It never touched the
cushion. Nothing happened here. The cushion exploded itself.

Stdlib-only: decodes the embedded picture and writes one 1024x1024
PNG to $MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png),
byte-identical on every run.
"""
import base64
import os
import struct
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from whistling_retriever_picture import PICTURE_PNG_BASE64


def check_picture(png: bytes) -> None:
    """Gate: whole PNG, exactly 1024x1024, at most 1 MiB."""
    assert png[:8] == b"\x89PNG\r\n\x1a\n", "not a PNG"
    width, height = struct.unpack(">II", png[16:24])
    assert (width, height) == (1024, 1024), (width, height)
    assert len(png) <= 1_048_576, len(png)


def main() -> None:
    png = base64.b64decode(PICTURE_PNG_BASE64)
    check_picture(png)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.png").write_bytes(png)


if __name__ == "__main__":
    main()
