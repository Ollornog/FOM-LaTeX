---
type: Bug
title: 'Installation guide names no package for diagrams: TikZ/pgf missing in the minimal TeX Live install'
status: erledigt
id: B-4
milestone: M-4
points: 1
created: '2026-12-09'
---
# B-4 — Installation guide names no package for diagrams: TikZ/pgf missing in the minimal TeX Live install

Found in real use (2026-12-09): docs/local-install.md (and i18n/local-install.de.md) installs scheme-basic plus the list of .github/tl_packages; that list has no pgf, so a student who draws a figure with TikZ or pgfplots gets 'File tikz.sty not found'. Expected: the guide names a diagram tool (pgf, pgfplots, optionally the TikZ libraries) as an optional extra for the minimal install and in the troubleshooting table, with the MiKTeX and Linux package names checked against the indexes as in T-21. Actual: no diagram package and no hint.
