# Anansi

Anansi is a typeface for stories worth passing on, free and open source.

It is a flared display face for titles, covers and posters. Its strokes widen gently at the ends instead of carrying
serifs, its curves finish in straight, angled cuts, and its hairlines stay fine. It comes in three weights.

It is named after the spider of Akan folklore, the keeper of all stories.

<br>

![Anansi in Light, Regular and Medium](documentation/readme-row1.jpg)
![Anansi: letters, figures, OpenType features, Greek and Cyrillic](documentation/readme-row2.jpg)

See Anansi set large, in text and on covers in the [type specimen](documentation/Anansi-Specimen.pdf) (PDF, 18 pages).

## Download

Get `Anansi-1.401.zip` from the [latest release](https://github.com/faisalnt9/anansi-font/releases/latest):

| Folder | Contents |
|---|---|
| `fonts/ttf` | Desktop fonts: Light, Regular and Medium |
| `fonts/webfonts` | The same fonts as WOFF2 |
| `anansi.css` | `@font-face` rules for all three weights |

## Web

Copy `anansi.css` and `fonts/webfonts` into your site, keeping the folders as they are:

```html
<link rel="stylesheet" href="anansi.css">
```

```css
h1 {
  font-family: "Anansi", Georgia, serif;
  font-weight: 400; /* 300 Light, 400 Regular, 500 Medium */
}
```

Anansi is spaced for large sizes. For headlines, letter-spacing between 0 and -0.04em works well.

## OpenType features

| Feature | Effect |
|---|---|
| `smcp`, `c2sc` | Small capitals, from lowercase and from capitals |
| `onum`, `lnum` | Old-style and lining figures |
| `tnum`, `pnum` | Tabular and proportional figures |
| `zero` | Slashed zero |
| `frac` | Fractions: 3/4 → ¾ |
| `sups`, `subs`, `sinf`, `numr`, `dnom` | Superscript, subscript, scientific inferiors, numerator, denominator |
| `ordn` | Ordinal letters |
| `case` | Figures and punctuation adjusted for capitals |
| `liga` | Ligatures: fi, fl, ff, ffi, ffl, fj, ft and others |
| `ss01` | Bulgarian Cyrillic forms |
| `ss02` | Serbian and Macedonian б |
| `locl` | Language forms, applied automatically from the text's language |

## Languages

913 encoded characters and 1,463 glyphs: Latin, Greek and Cyrillic. Some letters are missing for a few minority
Cyrillic languages, such as Udmurt and Mari, and for some African languages written in Latin, such as Hausa and Fulah.

## Build

Python 3.9 or newer:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python build.py
```

This writes `fonts/`, `fonts/SHA256SUMS` and `Anansi-1.401.zip`. Dependencies are pinned and `release.json` holds the
version and a fixed date, so the same sources give the same files.

## Sources

`sources/` has one UFO per weight, with quadratic outlines and the OpenType code in `features.fea`. The weights are
drawn separately and their points don't all match, so there is no variable font yet.

## Contributing

Found a problem, or missing a character? Please [open an issue](https://github.com/faisalnt9/anansi-font/issues) with a
screenshot and the text you typed.

## License

[SIL Open Font License 1.1](OFL.txt): free to use, modify and redistribute, including commercially. The fonts can't be
sold by themselves.

## Credit

Anansi is designed by [Faisal Abdullateef Yusuf](https://faisalyusuf.com) at [Miinona Design Studio](https://miinona.com).

It began from [Source Serif 4](https://github.com/adobe-fonts/source-serif) by Frank Grießhammer, released by Adobe under
the SIL Open Font License. About two thirds of its glyphs have since been redrawn or rebuilt, and its widths, spacing and
kerning were changed for display use. `FONTLOG.txt` lists the changes.
