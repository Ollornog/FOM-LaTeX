---
id: ADR-5
type: Decision
title: The FOM logo is part of the repository, marked "LaTeX-Vorlage, inoffiziell"
status: erledigt
tags: [legal]
created: 2026-12-08
---

**Context:** The title page models (LF Anhang 4, ITM Anhang I) show the FOM logo. The logo is a
trademark of FOM Hochschule. The imprint and the press pages of FOM name no conditions for the logo
(checked 2026-12-08).

**Options:** no logo, a placeholder only · the logo with a mark that the template is unofficial.

**Choice (PO 2026-12-08):** the logo (vector file from the andygrunwald template) in `assets/`,
with "LaTeX-Vorlage" and "inoffiziell" below it on the title page and in the repository logo;
`NOTICE.md` says that the logo is not under the MIT License. `\logo{}` removes it.

**Consequences:** if FOM objects, the logo is removed and `\logo{}` becomes the default.

**Amended 2026-12-09 (B-3):** the mark appeared on every title page, also in the papers students hand
in. Since 0.3.1 it is the class option `unofficial`, off by default; the release build passes it for
the example PDFs (`latexmk -usepretex=…`), the start files never set it. The repository logo
(`docs/logo.png`) keeps its mark.
