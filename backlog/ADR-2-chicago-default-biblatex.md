---
id: ADR-2
type: Decision
title: Chicago in footnotes as default, biblatex settings from andygrunwald/FOM-LaTeX-Template
status: erledigt
tags: [citations]
created: 2026-12-08
---

**Context:** LF 3.2 describes the "Chicago style" (footnotes) and Harvard; ITM 6.2 also allows
IEEE. The andygrunwald template (MIT) implements the FOM footnote style with biblatex and follows
the guide of 2024.

**Options:** write the style from scratch · adapt the andygrunwald settings · biblatex-chicago.

**Choice (PO 2026-12-08):** Chicago in footnotes is the default, Harvard and IEEE by option. The
andygrunwald settings are adapted (origin in `NOTICE.md`); biblatex-chicago follows the Chicago
Manual of Style, not the FOM variant.

**Consequences:** the same commands (`\citecf`, `\citeq`, `\citesee`) in every style, so a paper can
switch styles without editing the text, except the position of the citation relative to the full
stop.
