"""Run all three aggregate-data checks with Python 3.10+. Offline by default."""

import argparse
import hashlib
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def run(script, *args):
    subprocess.run(
        [sys.executable, "-I", "-B", "-X", "utf8", str(ROOT / script), *args], cwd=ROOT, check=True
    )


def figures(path):
    # Compare the embedded files. The numerical rows were transcribed separately.
    hashes = {
        "image1.png": "0ffb25de35c125a8efe5d9fc67a04de19aba2c6c5b0f5e09a7fea05d947d5edd",
        "image2.png": "7b0500aa2c1fe5fa468bb4e7602203cde217689cb60eb793b94218a3a99b9f18",
        "image3.png": "c7dfbec45110ef3d823c8be8ef046045a0b3616e7e4e8a5e3029612d1ffcf1b4",
        "image4.png": "6308c76c54fbb348a73b4af388b2a3fd7d18bb1b4734c1f23daf745f55163c31",
        "image5.jpeg": "db400b2cbcebcbc17a74017e3a03c8e3520f1d794053fbce6451669571d75a87",
        "image6.png": "62f71f5980e6a794a1156b3365f3300ef0d8cf06445e67c7fddfa756909ac810",
    }
    with zipfile.ZipFile(path) as z:
        for name, expected in hashes.items():
            info = z.getinfo("word/media/" + name)
            if info.file_size > 8_000_000 or hashlib.sha256(z.read(info)).hexdigest() != expected:
                raise ValueError(
                    f"{name} differs from the reviewed copy. Please compare the two versions."
                )
    print("Wiley      S1a, S1b and S2–S5 image hashes match.")


if __name__ == "__main__":
    if sys.version_info < (3, 10) or not __debug__:
        raise SystemExit("Use Python 3.10 or newer with assertions enabled.")
    parser = argparse.ArgumentParser(description=__doc__)
    options = parser.add_mutually_exclusive_group()
    options.add_argument(
        "--fetch", action="store_true", help="Check four original XML records online"
    )
    options.add_argument("--xml", type=Path, help="Check local PMC<number>.xml or .xml.gz files")
    parser.add_argument(
        "--supplement", type=Path, help="Check the figures in the first Wiley supplement"
    )
    args = parser.parse_args()
    if args.fetch:
        run("surgery/extract.py")
    if args.xml:
        run("surgery/extract.py", "--from-dir", str(args.xml.resolve()))
    if args.supplement:
        figures(args.supplement)
    for folder in ("surgery", "cancer-review", "statins"):
        run(folder + "/check.py")
    if not (args.fetch or args.xml):
        print(
            "Used the included CSVs. Add --fetch to compare the surgical tables with the published XML."
        )
    print(
        "All requested checks passed. Check the transcribed review data against the original figures by eye."
    )
