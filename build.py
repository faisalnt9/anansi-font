#!/usr/bin/env python3
"""Build Anansi from its UFO sources: TTF, WOFF2, checksums and the download zip.

    python3 -m venv .venv
    .venv/bin/python -m pip install -r requirements.txt
    .venv/bin/python build.py

release.json holds the version and the fixed build date, so the same sources always give the same files.
"""
import hashlib
import json
import os
import subprocess
import sys
import time
import zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent
RELEASE = json.loads((ROOT / "release.json").read_text(encoding="utf-8"))
FAMILY, VERSION, EPOCH = RELEASE["family"], RELEASE["version"], int(RELEASE["sourceDateEpoch"])
os.environ["SOURCE_DATE_EPOCH"] = str(EPOCH)

import ufoLib2  # noqa: E402  (after SOURCE_DATE_EPOCH is set)
from fontTools.ttLib import TTFont  # noqa: E402

WEIGHTS = ("Light", "Regular", "Medium")
TTF, WEB = ROOT / "fonts/ttf", ROOT / "fonts/webfonts"


def stamp(path):
    """Write the version from release.json into a source, if it differs."""
    font = ufoLib2.Font.open(path)
    info = font.info
    major, minor = (int(n) for n in VERSION.split("."))
    version = f"Version {VERSION}"
    unique = f"{VERSION};{info.openTypeOS2VendorID or 'NONE'};{info.postscriptFontName}"
    if (info.versionMajor, info.versionMinor, info.openTypeNameVersion, info.openTypeNameUniqueID) == (major, minor, version, unique):
        return
    info.versionMajor, info.versionMinor = major, minor
    info.openTypeNameVersion, info.openTypeNameUniqueID = version, unique
    for record in info.openTypeNameRecords or []:
        if record.nameID in (3, 5):
            record.string = unique if record.nameID == 3 else version
    font.save()
    print(f"{path.name}: set to {VERSION}")


def compile_weight(weight):
    """UFO -> TTF -> WOFF2. Outlines are already quadratic and overlap-free, so they are kept exactly as drawn.
    Nested components are flattened because some renderers and Google Fonts reject them."""
    ttf = TTF / f"{FAMILY}-{weight}.ttf"
    run = subprocess.run(
        [sys.executable, "-m", "fontmake", "-u", str(ROOT / f"sources/{FAMILY}-{weight}.ufo"), "-o", "ttf",
         "--keep-overlaps", "--flatten-components", "--output-path", str(ttf)],
        cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    if run.returncode:
        raise SystemExit(f"{weight} did not build:\n{run.stdout[-3000:]}")
    font = TTFont(ttf, recalcTimestamp=False)
    built = font["name"].getDebugName(5)
    if built != f"Version {VERSION}":
        raise SystemExit(f"{ttf.name} says {built!r}, release.json says {VERSION}")
    # fontmake marks glyphs as overlapping when overlaps are kept. These outlines have none, so clear the marks.
    glyf = font["glyf"]
    for name in font.getGlyphOrder():
        glyph = glyf[name]
        if glyph.isComposite():
            for part in glyph.components:
                part.flags &= ~0x0400
        elif glyph.numberOfContours > 0:
            glyph.flags[0] &= ~0x40
    font.save(ttf)
    font.flavor = "woff2"
    font.save(WEB / f"{FAMILY}-{weight}.woff2")
    return weight


def main():
    for folder in (TTF, WEB):
        folder.mkdir(parents=True, exist_ok=True)
        for old in folder.glob(f"{FAMILY}-*"):
            old.unlink()
    for weight in WEIGHTS:
        stamp(ROOT / f"sources/{FAMILY}-{weight}.ufo")
    with ThreadPoolExecutor(len(WEIGHTS)) as pool:
        for weight in pool.map(compile_weight, WEIGHTS):
            print("built", weight)

    fonts = sorted(TTF.glob("*.ttf")) + sorted(WEB.glob("*.woff2"))
    sums = ROOT / "fonts/SHA256SUMS"
    sums.write_text("".join(f"{hashlib.sha256(f.read_bytes()).hexdigest()}  {f.relative_to(ROOT / 'fonts').as_posix()}\n"
                            for f in fonts), encoding="utf-8")

    archive = ROOT / f"{FAMILY}-{VERSION}.zip"
    date = time.gmtime(EPOCH)[:6]
    with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as z:
        for f in fonts + [sums, ROOT / "anansi.css", ROOT / "OFL.txt", ROOT / "FONTLOG.txt"]:
            entry = zipfile.ZipInfo(f"{FAMILY}-{VERSION}/{f.relative_to(ROOT).as_posix()}", date)
            entry.compress_type = zipfile.ZIP_DEFLATED
            entry.external_attr = 0o644 << 16
            z.writestr(entry, f.read_bytes())
    print("wrote", archive.name)


if __name__ == "__main__":
    main()
