"""Run all three aggregate-data checks with Python 3.10+. Offline by default."""
import argparse
import hashlib
from pathlib import Path
import subprocess
import sys
import zipfile

ROOT = Path(__file__).resolve().parent


def run(script, *args):
    subprocess.run([sys.executable, "-I", "-B", "-X", "utf8", str(ROOT/script), *args],
                   cwd=ROOT, check=True)


def figures(path):
    # Compare the actual media within the published supplement. The rows in
    # plots.csv and categories.csv are manual transcriptions, not OCR output.
    hashes = {
        "image3.png": "c7dfbec45110ef3d823c8be8ef046045a0b3616e7e4e8a5e3029612d1ffcf1b4",
        "image4.png": "6308c76c54fbb348a73b4af388b2a3fd7d18bb1b4734c1f23daf745f55163c31",
        "image5.jpeg": "db400b2cbcebcbc17a74017e3a03c8e3520f1d794053fbce6451669571d75a87",
        "image6.png": "62f71f5980e6a794a1156b3365f3300ef0d8cf06445e67c7fddfa756909ac810",
    }
    with zipfile.ZipFile(path) as z:
        for name, expected in hashes.items():
            info = z.getinfo("word/media/" + name)
            if info.file_size > 8_000_000 or hashlib.sha256(z.read(info)).hexdigest() != expected:
                raise ValueError(f"{name} differs from the reviewed copy. Please compare the two versions.")
    print("Wiley      S2–S5 image hashes match. Compare the printed rows to the CSVs manually.")


if __name__ == "__main__":
    if sys.version_info < (3,10) or not __debug__:
        raise SystemExit("Use Python 3.10 or newer with assertions enabled.")
    parser = argparse.ArgumentParser(description=__doc__)
    options = parser.add_mutually_exclusive_group()
    options.add_argument("--fetch", action="store_true", help="Check four original XML records online")
    options.add_argument("--xml", type=Path, help="Check local PMC<number>.xml or .xml.gz files")
    parser.add_argument("--supplement", type=Path, help="Check the figures in the first Wiley supplement")
    args = parser.parse_args()
    if args.fetch:
        run("surgery/extract.py")
    if args.xml:
        run("surgery/extract.py", "--from-dir", str(args.xml.resolve()))
    if args.supplement:
        figures(args.supplement)
    for folder in ("surgery", "cancer-review", "statins"):
        run(folder+"/check.py")
    print("All requested checks passed. These checks can verify published aggregates only.")
