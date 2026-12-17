"""Trophy Loaf: Proud Little Baker.

Writes the pre-rendered 1024x1024 entry picture to /output/entry.png.
Standard library only: the grading sandbox is plain python:3.13-slim.
"""

import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    if not os.path.isfile(source):
        print(f"missing entry image: {source}", file=sys.stderr)
        return 1

    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
    except OSError:
        # Local runs without a writable /output fall back beside the script.
        output_dir = os.path.join(here, "output")
        os.makedirs(output_dir, exist_ok=True)

    destination = os.path.join(output_dir, "entry.png")
    shutil.copyfile(source, destination)
    print(f"wrote {destination} ({os.path.getsize(destination)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
