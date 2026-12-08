---
id: T-25
type: Task
title: "Figure and table captions 1.5 bp closer to the text than in Word"
status: offen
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
