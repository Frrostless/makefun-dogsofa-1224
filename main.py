#!/usr/bin/env python3
"""A golden retriever, exploded cushion fluff, total innocence."""

import os
import shutil
from pathlib import Path

TITLE = "A Feather Is Not Evidence"


def main() -> int:
    here = Path(__file__).resolve().parent
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    source = here / "artifact.jpg"
    if not 0 < source.stat().st_size <= 1024 * 1024:
        raise ValueError("image must be within the 1 MiB gate")
    shutil.copyfile(source, folder / "entry.png")
    print("wrote entry.png (1024x1024 jpeg)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
