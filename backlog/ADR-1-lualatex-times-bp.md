---
id: ADR-1
type: Decision
title: LuaLaTeX with Times New Roman or Tinos, measures in PostScript points
status: erledigt
tags: [layout]
created: 2026-12-08
---

**Context:** The guide and the Word template use Times New Roman 12 pt; Times New Roman is not
free and not part of TeX Live. Word points are PostScript points (TeX `bp`), not TeX points.

**Options:** pdfLaTeX with a Times clone (different metrics) · LuaLaTeX with Times New Roman if
installed, otherwise Tinos.

**Choice:** LuaLaTeX and fontspec; Times New Roman if installed, otherwise Tinos (same metrics, so
lines break as in Word). All sizes from the Word template are set in `bp`: 12 bp font, 20.7 bp
line pitch. LuaLaTeX also counts words while typesetting.

**Consequences:** pdfLaTeX is not supported; on Overleaf the compiler must be LuaLaTeX (latexmkrc
runs LuaLaTeX even when pdfLaTeX is selected).
