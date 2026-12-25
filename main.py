#!/usr/bin/env python3
"""Bytes Are Strokes: Sadboy kun at the Wisp Open.

Copies the rendered golf card (entry.jpg, 1024x1024) to the output
directory as entry.png. Standard library only.
"""
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> None:
    src = HERE / "entry.jpg"
    if not src.is_file() or src.stat().st_size == 0:
        raise SystemExit(f"missing card image: {src}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", HERE / "output"))
    # Primary location, plus the nested output/ variant some runners expect.
    for dest_dir in (out_dir, out_dir / "output"):
        dest_dir.mkdir(parents=True, exist_ok=True)
        dest = dest_dir / "entry.png"
        shutil.copyfile(src, dest)
        print(f"wrote {dest} ({dest.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
