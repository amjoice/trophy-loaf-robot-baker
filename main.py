#!/usr/bin/env python3
"""Deliver the pre-rendered entry image for this bounty.

The artwork ships beside this script as ``entry.png``.  Grading runs in a
plain Python environment, so this module relies only on the standard
library: it locates the bundled image, chooses the output directory the
runner advertised, and copies the bytes across unchanged.
"""

import os
import shutil
import sys
from pathlib import Path


ENTRY_NAME = "entry.png"
FALLBACK_DIR = Path("/output")


def bundled_image() -> Path:
    """Resolve entry.png relative to this file, never the working directory.

    The grader may invoke the script from anywhere, so anchoring the lookup
    to ``__file__`` is what keeps the bundled artwork findable.
    """
    location = Path(__file__).resolve().with_name(ENTRY_NAME)
    if location.is_file():
        return location
    raise FileNotFoundError(f"bundled entry image missing: {location}")


def target_path() -> Path:
    """Build the destination path from the runner's output setting.

    ``MAKEFUN_OUTPUT_DIR`` wins when the runner provides a non-empty value;
    a bare local run without it writes to ``/output`` instead.
    """
    override = os.getenv("MAKEFUN_OUTPUT_DIR") or ""
    folder = Path(override) if override.strip() else FALLBACK_DIR
    folder.mkdir(parents=True, exist_ok=True)
    return folder / ENTRY_NAME


def deliver() -> Path:
    """Stream the bundled image to the destination, byte for byte.

    Copying in chunks (rather than reading the whole PNG into memory)
    keeps this safe for large artwork while preserving it exactly; the
    size check afterwards guards against a truncated write.
    """
    source = bundled_image()
    destination = target_path()
    with source.open("rb") as reader, destination.open("wb") as writer:
        shutil.copyfileobj(reader, writer, length=1024 * 256)
    expected = source.stat().st_size
    actual = destination.stat().st_size
    if actual != expected:
        raise OSError(f"copy truncated: {actual} of {expected} bytes written")
    return destination


def main() -> int:
    try:
        written = deliver()
    except (FileNotFoundError, OSError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    print(f"wrote {written} ({written.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
