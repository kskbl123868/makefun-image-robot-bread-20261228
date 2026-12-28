#!/usr/bin/env python3
"""Copy the shipped entry image to /output/entry.png."""
import shutil
from pathlib import Path

def main() -> None:
    src = Path(__file__).resolve().with_name("entry.png")
    if not src.is_file():
        raise SystemExit(f"missing shipped image: {src}")
    if src.stat().st_size > 1024 * 1024:
        raise SystemExit("entry.png exceeds the 1 MiB gate")
    dst = Path("/output/entry.png")
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, dst)
    print(f"wrote {dst} ({dst.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
