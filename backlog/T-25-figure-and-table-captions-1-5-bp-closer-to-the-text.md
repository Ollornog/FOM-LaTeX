---
id: T-25
type: Task
title: "Figure and table captions 1.5 bp closer to the text than in Word"
status: erledigt
milestone: M-3
points: 1
sprint: S1
created: '2026-12-08'
---
# T-25 — Figure and table captions 1.5 bp closer to the text than in Word

Found in T-17: Word puts a caption 32.7 bp below the text line before it (LF p. 15, style
"Beschriftung" with 12 pt before); figure and table captions of the template are 31.2 bp below it on
a page without stretch, formula captions are corrected to 32.7 bp. Measure in a fixture, align
`\intextsep` or the caption skip, test it, update ADR-9 and the README claim "below 0.5 mm"
(1.5 bp = 0.53 mm).

**Done 2026-12-08:** measured in a fixture (`tests/fixtures/floats.tex`): 31.2 bp after a text line
without descenders, 33.6 bp after one with a "g" or "p": TeX puts the float box `\lineskip` below the
descenders of the line before it. A kern before the float (`\fom@abovecaption`) takes the depth of
that line out and adds what is missing, so the caption is 32.7 bp below with and without
descenders; the same macro replaces the 7.5 bp of T-17 before a formula. `guide=general`: figures
and tables; `guide=itm`: tables (figure captions below). Like the space before a heading it is
dropped at the top of a page. ADR-9 updated; the README claim "below 0.5 mm" holds again (the
largest remaining difference is the last footnote line, 1.4 bp = 0.49 mm).
