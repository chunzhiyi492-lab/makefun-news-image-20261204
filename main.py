#!/usr/bin/env python3
"""Entry point for the make.fun news-image entry.

Copies the pre-rendered front page (entry.png, produced by draw.py)
into the output directory make.fun grades. Standard library only.
"""

import os
import shutil
from pathlib import Path


def main():
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, out_dir / "entry.png")


if __name__ == "__main__":
    main()
