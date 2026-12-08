---
id: T-17
type: Task
title: "Measure the space before formula captions against Word"
status: erledigt
milestone: M-3
points: 1
sprint: S1
created: '2026-12-08'
---
# T-17 — Measure the space before formula captions against Word

The space before a formula caption (about 25.6 bp) is not measured against the Word template. Measure it like the other distances in ADR-9 and correct it if needed. Follow-up of T-2.

**Done (2026-12-08):** measured in the guide's Word PDF: text line to formula caption 32.7 bp
baseline to baseline (LF p. 15); the template had 25.2 bp. `formula` adds 7.5 bp before the block,
outside the float box, so that the space vanishes at the top of a page. Figures and tables are
1.5 bp short of Word as well (31.2 bp): T-25. Result in ADR-9.
