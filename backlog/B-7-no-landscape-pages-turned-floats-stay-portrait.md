---
type: Bug
title: "No landscape pages: turned floats stay portrait in the PDF, pdflscape puts the page number at the side"
status: erledigt
id: B-7
milestone: M-4
points: 5
created: '2026-12-09'
---
# B-7 — No landscape pages: turned floats stay portrait in the PDF, pdflscape puts the page number at the side

Found in real use (2026-12-09): the template had no way to set a wide figure or table. A float with
`\rotatebox{90}` stays a portrait page in the PDF (the reader turns the phone); `pdflscape`'s
`landscape` shows the page in landscape but forces a page break, which can leave a nearly empty page
before it, and the page number stays in the portrait header, turned at the right edge of the page as
read. Expected: an environment of the class that sets a figure or table on a page of its own, shown in
landscape (/Rotate 90), top at the binding in print, the text running on before it, caption and
source as usual (lists, `scripts/check-thesis.sh`), and the page number upright at the top centre of
the page as read, as on every other page (LF 1.2 (10), ITM 5.1; the guides say nothing about
landscape pages).

**Done 2026-12-09 (0.3.2):** `landscapefigure` and `landscapetable` in `fom-latex.cls`: a `p` float
whose content (`\linewidth` = text height) is turned counter-clockwise; the header detects the float
on the page being shipped out, adds /Rotate 90 for that page and sets the page number turned with the
content, 2 cm + 11.34 bp from the binding edge, centred over the text. `scripts/check-thesis.sh`
checks them as figures and tables. tests/test_template.py: fixture `tests/fixtures/landscape.tex`
(rotation of exactly these pages, text before and after on one page, page number position and
orientation, captions in the lists); the fault fixture has a landscape table without source.
CHEATSHEET (en/de), README, AGENTS.md.
