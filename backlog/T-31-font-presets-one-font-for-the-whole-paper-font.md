---
type: Task
title: 'Font presets: one font for the whole paper (font=times|arial|calibri|sourcesans)'
status: erledigt
id: T-31
milestone: M-4
points: 8
created: '2026-12-09'
---
# T-31 — Font presets: one font for the whole paper (font=times|arial|calibri|sourcesans)

Asked for in real use (2026-12-09): the author wants to write in another font than Times New Roman. LF 1.2 (2a) and ITM 5.2.2 allow any font used throughout, with the size adapted so that a page holds about as much text as Times New Roman 12 pt (LF: Arial 11.5 pt, ITM: Arial 11 pt, about 37 lines of 60 characters, 2,200 characters a page; footnotes 10 pt Times or 9.5 pt Arial). Class option font=<preset>, default times unchanged; each preset one table entry (font, metric-compatible substitute in TeX Live, text and footnote size, Word line height from the font metrics, formula font). Done when: four presets build, each test shows the font embedded and no second text font, lines and characters per page are measured against Times New Roman 12 pt, a missing font ends the build with a clear message, ADR-17 and the docs describe it.

**Done 2026-12-09 (0.3.5):** option `font=times|arial|calibri|sourcesans` (ADR-17). Arial 11.5 pt (`guide=itm`: 11 pt) and 9.5 pt footnotes as the guides say; Calibri 12 pt and Source Sans 3 11.5 pt, footnotes 10 pt, measured with `tests/fixtures/density.tex` against Times New Roman 12 pt. Line heights from the font metrics as in Word, all distances derived from them; the default sets a paper exactly as 0.3.4 (PDF identical). Tests in tests/test_template.py (fonts in pdffonts, line pitch, first baseline, caption distance, lines and characters per page, missing font); documented in README, CHEATSHEET, AGENTS.md and the installation guides.
