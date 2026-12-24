"""Entry for make.fun's "Proud Cat, Obvious Crime Scene: Wordless Picture Contest".

The picture is a wordless illustration of a smug house cat sitting beside an
overturned flowerpot and spilled soil, pretending nothing happened. This
program copies the illustration to /output/entry.png for the judge to see.
"""

import os
import shutil
from pathlib import Path

IMAGE_NAME = "cat.png"


def main() -> None:
    here = Path(__file__).resolve().parent
    src = here / IMAGE_NAME
    if not src.is_file():
        raise FileNotFoundError(f"missing illustration: {src}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, out_dir / "entry.png")


if __name__ == "__main__":
    main()
