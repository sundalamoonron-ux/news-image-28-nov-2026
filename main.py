"""Copy the bundled news image to the grader output directory.

The image (entry.png, in this repository) sums up the world news of
Saturday 28 November 2026 as a newspaper front page: Afghanistan,
Ukraine, Taiwan, Australia, Kenya and Saudi Arabia.

Deterministic: the same bytes are written on every run, no network.
"""
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"


def main() -> None:
    if not SRC.is_file():
        raise FileNotFoundError(f"bundled image missing: {SRC}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC, out_dir / "entry.png")


if __name__ == "__main__":
    main()
