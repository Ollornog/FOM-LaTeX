---
type: Bug
title: latexmk without arguments fails after deleting the unused seminar.tex or expose.tex
status: erledigt
id: B-1
milestone: M-4
created: '2026-12-08'
---
# B-1 — latexmk without arguments fails after deleting the unused seminar.tex or expose.tex

Found while starting a real thesis from the 0.3.0 ZIP (2026-12-08). A student who writes only the thesis deletes seminar.tex, seminar/, expose.tex and expose/. latexmkrc lists all three in @default_files, so a plain `latexmk` (and editors that call it without a file) stops with "Could not find file 'seminar.tex'" and a non-zero exit code, although thesis.pdf was built. AGENTS.md forbids changing latexmkrc. Expected: `latexmk` builds whichever of the three files exist (e.g. @default_files = grep { -e } (...)). Actual: error exit after deleting the unused examples.
