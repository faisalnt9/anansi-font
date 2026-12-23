"""Set the copyright and version in both UFO sources (run before build.sh when either changes).

The first copyright line is the Google Fonts form; the Source Serif 4 notices that came with the base follow it
verbatim, as the OFL requires.
"""
import sys
import ufoLib2

GF = "Copyright 2026 The Anansi Project Authors (https://github.com/faisalnt9/anansi-font)"
BASE = [
    "Copyright 2014 The Source Serif 4 Project Authors (https://github.com/adobe-fonts/source-serif)",
    "© 2014 - 2021 Adobe Systems Incorporated (http://www.adobe.com/), with Reserved Font Name ‘Source’.",
]
MAJOR, MINOR = 1, 202
# Google Fonts wants the same Windows ascent/descent across a family: the larger of the two weights.
WIN_ASCENT, WIN_DESCENT = 1132, 364
# Archaic Greek lowercase letters inherited from the base without their capitals; Google Fonts rejects unpaired
# case forms, so they are left unencoded (the glyphs stay in the font).
UNPAIRED = {0x03D7, 0x03D9, 0x03DB, 0x03DD, 0x03E1}

for path in sys.argv[1:]:
    f = ufoLib2.Font.open(path)
    i = f.info
    copyright = " ".join([GF + "."] + BASE)        # one line: Google Fonts rejects line breaks in names
    version = f"Version {MAJOR}.{MINOR:03d}"
    unique = f"{MAJOR}.{MINOR:03d};{i.openTypeOS2VendorID or 'NONE'};{i.postscriptFontName}"
    i.copyright = copyright
    i.versionMajor, i.versionMinor = MAJOR, MINOR
    i.openTypeNameVersion = version
    i.openTypeNameUniqueID = unique
    i.openTypeNameManufacturer = "Miinona Design Studio"
    i.openTypeNameDesigner = "Faisal Abdullateef Yusuf; Frank Grießhammer"   # the base name belongs only in the copyright line
    i.openTypeOS2WinAscent, i.openTypeOS2WinDescent = WIN_ASCENT, WIN_DESCENT
    ribbi = i.styleName in ("Regular", "Italic", "Bold", "Bold Italic")
    if ribbi:   # typographic family/subfamily names only on non-RIBBI styles
        i.openTypeNamePreferredFamilyName = None
        i.openTypeNamePreferredSubfamilyName = None
    by_id = {0: copyright, 3: unique, 5: version, 8: i.openTypeNameManufacturer, 9: i.openTypeNameDesigner}
    i.openTypeNameRecords = [r for r in (i.openTypeNameRecords or []) if not (ribbi and r.nameID in (16, 17))]
    for r in i.openTypeNameRecords:
        if r.nameID in by_id:
            r.string = by_id[r.nameID]
    for g in f:
        if set(g.unicodes) & UNPAIRED:
            g.unicodes = [u for u in g.unicodes if u not in UNPAIRED]
    f.save()
    print(f"{path}: {version}, copyright set")
