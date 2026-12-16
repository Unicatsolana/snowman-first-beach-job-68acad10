#!/usr/bin/env python3
"""Write the snowman beach-job entry image to the output directory.

The picture ships next to this file as entry.png: a snowman ice cream
seller on a scorching beach, proudly serving his own carrot nose in a
waffle cone while he melts into a puddle.
"""

import shutil
import struct
import sys
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576  # 1 MiB gate


def main(argv):
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    out_dir = Path(argv[1]) if len(argv) > 1 else Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)

    data = source.read_bytes()
    if not data.startswith(PNG_SIGNATURE):
        raise SystemExit("entry.png is not a PNG file")
    if len(data) > MAX_BYTES:
        raise SystemExit(f"entry.png is {len(data)} bytes, over the 1 MiB gate")
    # IHDR is the first chunk: width and height sit at bytes 16..24.
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (1024, 1024):
        raise SystemExit(f"entry.png is {width}x{height}, gate wants 1024x1024")

    target = out_dir / "entry.png"
    shutil.copyfile(source, target)
    print(f"wrote {target} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
