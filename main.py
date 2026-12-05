#!/usr/bin/env python3
"""make.fun entry program (stdlib only).

Copies the pre-rendered front-page image entry.png to the output
directory the harness provides. Deterministic: the same bytes are
written on every run.
"""

import os
import shutil
from pathlib import Path


def main():
    here = Path(__file__).resolve().parent
    src = here / "entry.png"
    if not src.is_file():
        src = here / "entry" / "entry.png"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, out_dir / "entry.png")


if __name__ == "__main__":
    main()
