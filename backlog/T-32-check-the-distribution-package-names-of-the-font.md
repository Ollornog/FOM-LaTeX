---
type: Task
title: Check the distribution package names of the font presets against the official package indexes
status: erledigt
id: T-32
milestone: M-4
points: 3
created: '2026-12-09'
---
# T-32 — Check the distribution package names of the font presets against the official package indexes

The package names for Arimo, Carlito, Source Sans 3 and Fira Math in docs/local-install.md (and the German translation) came from a summary of a search page; Fedora and Arch are marked as not checked. Check each name against the package indexes of Debian (https://packages.debian.org/trixie/), Fedora (https://packages.fedoraproject.org/, Fedora 44) and Arch (https://archlinux.org/packages/), including the file list (the font file the class looks for), and install them in the official container images (debian:trixie, fedora:44, archlinux) to confirm fc-list/kpsewhich find the files. Done when: the table names only checked packages, the not-checked notes remain only where no package exists, with the reason.

**Done 2026-12-09 (0.3.6):** every font file the class looks for (Tinos-Regular.ttf,
Arimo-Regular.ttf, Carlito-Regular.ttf, SourceSans3-Regular.otf, FiraMath-Regular.otf,
texgyretermes-math.otf) found in the file lists of the package indexes and with
`kpsewhich`/`dpkg -S`/`rpm -qf`/`pacman -Qo` after installing the commands of the guide in
`debian:trixie`, `fedora:44` and `archlinux`; a one-page document builds there with each of the four
presets. Debian: names were right. Fedora 44: `texlive-arimo`, `texlive-carlito`,
`texlive-sourcesans`, `texlive-firamath` were missing in the command. Arch: `texlive-fontsextra`
leaves out Source Sans 3; `adobe-source-sans-fonts` added (a system font, found by luaotfload). No
"not checked" note left for the fonts.
