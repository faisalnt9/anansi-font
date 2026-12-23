#!/bin/sh
# Build Anansi from the UFO sources into fonts/. Run from the repository root:
#   python3 -m venv venv && . venv/bin/activate && pip install -r requirements.txt && sh sources/build.sh
#
# --keep-overlaps: the outlines are already overlap-free and quadratic; removing overlaps again would only
# rewrite start points. --flatten-components: Google Fonts rejects components that are themselves composites. Kerning, marks and all other OpenType layout come from each UFO's features.fea.
set -e
rm -rf fonts/ttf fonts/webfonts
fontmake -u sources/Anansi-Regular.ufo sources/Anansi-Medium.ufo -o ttf --keep-overlaps --flatten-components --output-dir fonts/ttf
mkdir -p fonts/webfonts
for f in fonts/ttf/*.ttf; do
  python3 -c "import sys; from fontTools.ttLib import TTFont; f=TTFont(sys.argv[1]); f.flavor='woff2'; f.save(sys.argv[2])" \
    "$f" "fonts/webfonts/$(basename "${f%.ttf}").woff2"
done
echo "built: $(ls fonts/ttf fonts/webfonts | tr '\n' ' ')"
