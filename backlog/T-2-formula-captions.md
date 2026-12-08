---
id: T-2
type: Task
title: Formula captions "Formel 1:" with source and the list of formulas and symbols
status: erledigt
milestone: M-2
points: 3
tags: [layout]
created: 2026-12-08
---

LF 2.5: formulas set off with two-line spacing, indented 1 cm, numbered; symbols explained in a
"Formel- und Symbolverzeichnis". Today: indent and numbering only. Settle what "2facher
Zeilenabstand" means for the space above and below, add a caption with source and the list.

**Done (2026-12-08):** module `fom-formulas.def`: environment `formula` with the caption "Formel 1:
Title" above and the source below, lines numbered "(1)", "(1a)", "(1b)"; spacing per ADR-6;
`\addsymbol` and the "Formel- und Symbolverzeichnis" after the list of abbreviations;
`scripts/check-thesis.sh` asks for a source line below every captioned formula.
