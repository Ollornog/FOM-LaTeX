---
id: ADR-17
type: Decision
title: "Font presets: one font for the whole paper, its size measured against Times New Roman 12 pt"
status: erledigt
tags: [layout, fonts]
created: 2026-12-09
---

**Context:** up to 0.3.4 the class set Times New Roman 12 pt (Tinos if missing), and every size and
distance was a fixed number for Times (ADR-1, ADR-9). The author of a thesis wants another font
(M-4, T-31). Guide check (2026-12-09, both guides read in the original):

- LF 1.2 (2a): "Zeilenabstand im Text: 1,5-zeilig, Schriftgrad 12 pt (Times New Roman). Da viele
  verschiedene Schrifttypen existieren, ist die Wahl des Schriftgrads der diversen Schrifttypen an
  diese Vorgabe anzupassen (z. B. Arial in 11,5 pt)." LF 1.2 (2c): footnotes "10 pt (Times New
  Roman) oder 9,5 pt (Arial)". The footnotes on headings and captions ask to keep "die gewählte
  Schriftart, -farbe und -größe aus dem Text". So LF allows another font, too.
- ITM 5.2.2: "Für den Text der Arbeit muss eine Schriftart gewählt werden, die durchgängig
  verwendet wird", 12 pt Times New Roman, another font "anzupassen (z. B. Arial in 11 pt), sodass
  immer ungefähr 37 Zeilen mit je ungefähr 60 Zeichen bzw. 2.200 Zeichen pro Seite erreicht
  werden"; footnotes 10 pt Times New Roman or 9.5 pt Arial.

The two guides name different sizes for Arial: 11.5 pt (LF) and 11 pt (ITM).

**Options:** a free `\setmainfont` in the document (the sizes and distances would stay those of
Times) · presets, each one entry of a table, every size and distance computed from it.

**Choice:** class option `font=times|arial|calibri|sourcesans`, default `times`. Each preset is one
entry of `\fom@fontpreset` in the class: the font, a free substitute of TeX Live with the same widths
(used if the font is not installed), its TeX Live package, the text size per guide, the footnote
size, Word's vertical metrics and the formula font.

- **One font throughout** (ITM 5.2.2): every text of the paper, the title page included, in the
  preset's font; the formula font matches it (TeX Gyre Termes Math for Times; Fira Math, the
  sans-serif OpenType math font of TeX Live, for the three sans-serif fonts). Source code keeps its
  fixed-width font (ITM 5.9.2).
- **Line heights as Word sets them:** a single line is (usWinAscent + usWinDescent + the part of
  the hhea line gap beyond them) / units per em x size, 1.5 lines 1.5 times that (Times New Roman and
  Arial 1.1499, Calibri 1.2207, Source Sans 3 1.326). Every distance of 0.3.4 that came from 13.8 or
  20.7 bp follows: the space below a heading before a single-spaced list (1.5 - 1 lines), the title
  page grid (1.5 lines + 6 pt), the gap at a new initial letter in the bibliography (1.5 lines +
  12 pt), the formula spacing (two single lines + 6 pt), the caption 1.5 lines + 12 pt below the
  text line (the kern of T-25 changes with the 1.5 lines and the strut of the caption line). The
  space around a figure or table placed here stays that of 12 pt: the guides give it in pt.
- **First baseline:** the 11.34 bp of Word with Times New Roman 12 pt (ADR-9), scaled by the size and
  by ascent and line gap of the font. No Word document in another font was measured.
- **Sizes that follow the text:** headings, captions, source lines, lists, bibliography, page
  number, title page lines in 12 pt. The title page's larger lines (14 and 16 pt, LF Anhang 4) keep
  their size; neither guide gives them for another font.
- **Times stays as it was:** a paper with `font=times` or without the option is set exactly as with
  0.3.4 (the PDF byte for byte, measured for the three examples with `guide=general` and `itm`).
  For this the Times entry keeps the line spread of 0.3.4 (1.4374; computed it would be 1.4375),
  and the presence of a substitute is looked up as a file, so that no extra font is loaded.
- **A missing font:** if neither the font nor its substitute is found, the build ends with an error
  that names the TeX Live package (`tinos`, `arimo`, `carlito`, `sourcesans`, `firamath`).

**Sizes.** Arial: the guides' own values, 11.5 pt with `guide=general` (LF 1.2 (2a)) and 11 pt with
`guide=itm` (ITM 5.2.2), footnotes 9.5 pt. Calibri and Source Sans 3: measured with
`tests/fixtures/density.tex` (running German text, eight full pages): the size in steps of 0.5 pt
with the smallest sum of the deviations in characters a line and characters a page from Times New
Roman 12 pt; the footnote size with the characters a line nearest to Times New Roman 10 pt.

| Font, size | Lines a page | Characters a line | Characters a page | Footnote line |
|---|---|---|---|---|
| Times New Roman 12 / 10 pt (reference) | 30.6 | 85.6 | 2,344 | 102.6 |
| Arial 11.5 / 9.5 pt (LF) | 31.6 | 82.2 (−4 %) | 2,422 (+3 %) | 98.0 (−4 %) |
| Arial 11 / 9.5 pt (ITM) | 33.0 | 85.2 (0 %) | 2,525 (+8 %) | 98.0 (−4 %) |
| Calibri 11.5 pt | 29.6 | 89.4 (+4 %) | 2,502 (+7 %) | |
| **Calibri 12 / 10 pt** | 28.6 | 85.6 (0 %) | 2,183 (−7 %) | 102.1 (0 %) |
| Source Sans 3 11 pt | 28.9 | 91.9 (+7 %) | 2,442 (+4 %) | |
| **Source Sans 3 11.5 / 10 pt** | 27.2 | 87.6 (+2 %) | 2,188 (−7 %) | 101.0 (−2 %) |
| Source Sans 3 12 pt | 26.7 | 84.2 (−2 %) | 2,049 (−13 %) | |

The same rule gives 11.5 pt for Arial, the value of LF. Calibri and Source Sans 3 have taller lines
in Word than Times (the factors above), so at the same width a page holds fewer lines.

Source Sans 3 at 12 pt also did not build the example thesis: latexmk stopped at its limit of
LuaLaTeX runs. The cause was the class, not the size (B-12, fixed in 0.3.6: biber ran twice, and the
headings of the lists after the text moved the contents onto a second page one run late). The
choice of 11.5 pt rests on the measurement above alone.

**The 37 lines of 60 characters** of ITM 5.2.2 are not reached by any font on the page both guides
prescribe (margins 4 / 2 / 4 / 2 cm, 1.5 lines, 6 pt after a paragraph): Times New Roman 12 pt
gives about 31 lines of about 85 characters. The product, about 2,200 characters a page, fits:
2,344 for Times New Roman. The test checks every preset against Times New Roman 12 pt (characters
a line and a page within 10 %, footnote lines within 6 %) and against the 2,200 characters (within
20 %; Arial 11 pt, the example of ITM, is 15 % above).

**Consequences:** another font is a new table entry, its key in the option's list, its packages in
`.github/tl_packages` and `docs/local-install.md`, and a line in `FONT_PRESETS` of
`tests/test_template.py`. The measurement in `tests/test_template.py` repeats the comparison on
every run. The Calibri and Source Sans 3 sizes are the template's reading of "anzupassen"; a
supervisor may ask for another.
