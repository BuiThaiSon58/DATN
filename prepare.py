"""Materialize the submission in a new directory, without modifying the originals."""
import argparse
import hashlib
import json
import shutil
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "File_data"

def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()

def main():
    parser = argparse.ArgumentParser()
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--demo", action="store_true", help="Core chatbot and RQ files only")
    modes.add_argument("--research", action="store_true", help="Core, reviewer and research evidence")
    modes.add_argument("--full", action="store_true", help="Also unpack all SG-STR benchmark datasets")
    parser.add_argument("--out", type=Path, default=ROOT / "Run")
    args = parser.parse_args()
    dest = args.out.resolve()
    if dest.exists() or any(dest.is_relative_to(ROOT / k) for k in ("Source_code", "File_data")):
        parser.error("Choose a NEW output directory outside Source_code and File_data.")
    records = json.loads((DATA / "files.json").read_text(encoding="utf-8"))
    groups = [name for name in records if args.full or name.startswith("01_") or (args.research and name.startswith("05_"))]
    sums = (ROOT / "SHA256SUMS.txt").read_text(encoding="utf-8").splitlines()
    for row in sums:
        h, rel = row.split("  ", 1)
        f = ROOT / rel
        if args.demo and f.name == "SGSTR_REVIEWER_ARTIFACT.zip":
            continue
        if f.stem in records and f.stem not in groups:
            continue
        if digest(f) != h:
            raise ValueError("Checksum mismatch: " + rel)
    shutil.copytree(ROOT / "Source_code", dest)
    for name in groups:
        print("Extracting", name, flush=True)
        with zipfile.ZipFile(DATA / (name + ".zip")) as archive:
            if set(archive.namelist()) != set(records[name]):
                raise ValueError(name)
            for rel, expected in records[name].items():
                f = (dest / rel).resolve()
                if not f.is_relative_to(dest) or f.exists():
                    raise ValueError(rel)
                f.parent.mkdir(parents=True, exist_ok=True)
                with archive.open(rel) as src, f.open("xb") as out:
                    shutil.copyfileobj(src, out, length=1024*1024)
                if digest(f) != expected:
                    raise ValueError(rel)
    if args.demo:
        print("Ready:", dest)
        return
    with zipfile.ZipFile(DATA / "SGSTR_REVIEWER_ARTIFACT.zip") as kit:
        kit.extractall(dest / "reviewer")
    print("Ready:", dest)

if __name__ == "__main__":
    main()
