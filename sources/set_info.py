"""Set the copyright and version in both UFO sources (run before build.sh when either changes).

The first copyright line is the Google Fonts form; the Source Serif 4 notices that came with the base follow it
verbatim, as the OFL requires.
"""
import sys
import ufoLib2

GF = "Copyright 2026 The Sumire Project Authors (https://github.com/faisalnt9/sumire)"
BASE = [
    "Copyright 2014 The Source Serif 4 Project Authors (https://github.com/adobe-fonts/source-serif)",
    "© 2014 - 2021 Adobe Systems Incorporated (http://www.adobe.com/), with Reserved Font Name ‘Source’.",
]
MAJOR, MINOR = 1, 201

for path in sys.argv[1:]:
    f = ufoLib2.Font.open(path)
    i = f.info
    copyright = "\n".join([GF] + BASE)
    version = f"Version {MAJOR}.{MINOR:03d}"
    unique = f"{MAJOR}.{MINOR:03d};{i.openTypeOS2VendorID or 'NONE'};{i.postscriptFontName}"
    i.copyright = copyright
    i.versionMajor, i.versionMinor = MAJOR, MINOR
    i.openTypeNameVersion = version
    i.openTypeNameUniqueID = unique
    i.openTypeNameManufacturer = "Miinona Design Studio"
    i.openTypeNameDesigner = "Faisal Abdullateef Yusuf; Frank Grießhammer (Source Serif 4)"
    by_id = {0: copyright, 3: unique, 5: version, 8: i.openTypeNameManufacturer, 9: i.openTypeNameDesigner}
    for r in i.openTypeNameRecords or []:
        if r.nameID in by_id:
            r.string = by_id[r.nameID]
    f.save()
    print(f"{path}: {version}, copyright set")
