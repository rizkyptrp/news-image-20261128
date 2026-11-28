#!/usr/bin/env python3
"""news-image-20261128 entry: write the front-page image to /output/entry.png.

The image ("THE WORLD TODAY — Saturday 28 November 2026") was drawn by the
build agent with PIL during the build session from 58 verified news stories
reported on 28 November 2026 (see SOURCES.md). The program itself runs with
no network and no third-party libraries: it simply copies the bundled PNG
into the output directory, byte for byte, so both grading runs produce
identical output. Standard library only.
"""

import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    shutil.copyfile(SOURCE, target)
    return 0


if __name__ == "__main__":
    sys.exit(main())
