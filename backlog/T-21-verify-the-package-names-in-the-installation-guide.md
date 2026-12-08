---
id: T-21
type: Task
title: "Verify the package names in the installation guide"
status: erledigt
milestone: M-3
points: 1
sprint: S1
created: '2026-12-08'
---
# T-21 — Verify the package names in the installation guide

T-8 lists distribution packages that were not checked: Ubuntu 24.04, `texlive-biblatex` on Fedora 43, `latexmk` in `texlive-collection-binextra`, `biblatex-ext`/`biblatex-ieee` in Debian's `texlive-bibtex-extra`. Check each against the distribution's package index and correct the table.

**Done 2026-12-08:** checked against https://packages.debian.org (trixie, file search), Launchpad
(Ubuntu noble), https://packages.fedoraproject.org and https://archlinux.org/packages. Corrected:
Debian needs `fonts-texgyre-math` for TeX Gyre Termes Math (not in `texlive-fonts-recommended`);
Fedora 43 ships TeX Live 2023, too old, so the row is Fedora 44 (TeX Live 2026); `latexmk` on Fedora
is a package of its own (pulled in by `texlive-collection-binextra`, now named explicitly).
Confirmed: `biblatex`, `biblatex-ext` and `biblatex-ieee` in Debian's `texlive-bibtex-extra` and
Arch's `texlive-bibtexextra`. Not checked: a build with the distribution packages alone; on Arch
`latexmk` and Tinos only through "Provides".
