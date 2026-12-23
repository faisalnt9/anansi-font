# Anansi

Anansi is a display serif in two weights, Regular (400) and Medium (500). It has fine hairlines, tall capitals
and close spacing, with its own Q, R, G, K and k.

Scripts: Latin, with Greek and Cyrillic inherited from the base. Latin was fitted and checked; the widths and
spacing of Greek and Cyrillic were not.

## About

Anansi is a modified version of [Source Serif 4](https://github.com/adobe-fonts/source-serif) by Frank Grießhammer
for Adobe, released under the SIL Open Font License 1.1. Its proportions, widths and spacing were refitted for
display use, and Q, R, G, K and k were redrawn. Every other outline comes from Source Serif 4. `FONTLOG.txt` lists
every change.

## Files

- `fonts/ttf/`: desktop fonts.
- `fonts/webfonts/`: WOFF2 files, with `fonts/fonts.css`.
- `sources/`: the UFO sources, one per weight, and `build.sh`.

## Building

```sh
python3 -m venv venv
. venv/bin/activate
pip install -r requirements.txt
sh sources/build.sh
```

`sources/set_info.py` sets the copyright and version in both sources; run it before building when either changes.

## License

This Font Software is licensed under the SIL Open Font License, Version 1.1. See `OFL.txt`, also available with
a FAQ at https://openfontlicense.org. Source Serif 4 reserves the font name "Source", which no modified version may
use.
