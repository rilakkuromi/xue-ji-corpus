#!/usr/bin/env python3
"""Render an original DjVu physical page, or a verified mapped leaf, without resizing."""
import argparse
import json
import shutil
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory


def run(*args):
    return subprocess.check_output(args)


def render(source, page, output, crop=None):
    if page < 1 or page > int(run("djvused", str(source), "-e", "n")):
        raise ValueError(f"Physical page out of range: {page}")
    output.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory() as tmp:
        tiff = Path(tmp) / "page.tif"
        run("ddjvu", "-format=tiff", f"-page={page}", str(source), str(tiff))
        if shutil.which("sips"):
            args = ["sips", "-s", "format", "png"]
            if crop:
                x, y, width, height = crop
                args += ["--cropToHeightWidth", str(height), str(width),
                         "--cropOffset", str(y), str(x)]
            run(*args, str(tiff), "--out", str(output))
        else:
            from PIL import Image
            with Image.open(tiff) as scan:
                if crop:
                    x, y, width, height = crop
                    scan = scan.crop((x, y, x + width, y + height))
                scan.save(output, format="PNG")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--crop", type=int, nargs=4, metavar=("X", "Y", "WIDTH", "HEIGHT"))
    selection = parser.add_mutually_exclusive_group(required=True)
    selection.add_argument("--physical", nargs=2, metavar=("CADAL_ID", "PAGE"))
    selection.add_argument("--leaf", nargs=2, metavar=("COLLECTION_VOLUME", "LEAF"))
    args = parser.parse_args()
    if args.physical:
        source_id, page = args.physical
    else:
        vol, leaf = args.leaf
        with (args.root / "kanripo_page_mapping.jsonl").open() as source:
            rows = [json.loads(line) for line in source]
        matches = [row for row in rows if row["collection_volume"] == int(vol)
                   and row["leaf"] == leaf and row["status"] == "visually_verified"]
        if len(matches) != 1:
            parser.error("No unique visually verified mapping. Supply a physical page to inspect.")
        source_id, page = matches[0]["source_id"], matches[0]["djvu_page_1"]
    render(args.root / "originals" / f"{source_id}.djvu", int(page), args.output, args.crop)


if __name__ == "__main__":
    main()
