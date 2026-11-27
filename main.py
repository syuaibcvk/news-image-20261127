#!/usr/bin/env python3
"""Copy the bundled newspaper image to the make.fun output location."""

from __future__ import annotations

import os
import shutil
from pathlib import Path


def output_path() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured) / "entry.png"
    default = Path("/output")
    if default.exists() or os.access("/", os.W_OK):
        return default / "entry.png"
    return Path.cwd() / "entry.png"


def main() -> None:
    source = Path(__file__).resolve().with_name("entry.png")
    destination = output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, destination)


if __name__ == "__main__":
    main()
