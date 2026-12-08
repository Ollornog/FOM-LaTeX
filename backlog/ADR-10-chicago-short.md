---
id: ADR-10
type: Decision
title: Short footnote citation without keyword as citestyle=chicago-short (ITM 6.2.1)
status: erledigt
tags: [citations, itm]
created: 2026-12-08
---

**Context:** The general guide's footnote style names a keyword ("Theisen, M. R., Wissenschaftliches
Arbeiten, 2021, S. 153", LF 3.2). The guide of the faculties IT Management and Engineering cites in
the footnote "unter Angabe des Autors, des Erscheinungsjahrs und der Seite der Fundstelle" (ITM
6.2.1), leaves the exact form open as long as it is uniform (ITM 6.2.3) and shortens groups of more
than three authors ("Carraro et al."). Exposés under the ITM guide use the short form "vgl.
Mayer/Schulz, 2019, S. 9–10" with a bibliography "Mayer, D., Schulz, E. (2019): Titel, Ort: Verlag".

**Options:** an option on top of `citestyle=chicago` · a fourth value of `citestyle` · leave it to
the users.

**Choice:** a value of its own, `citestyle=chicago-short` (module `fom-cite-chicago-short.def`):
"Vgl. Mayer/Schulz, 2019, S. 9–10." with family names separated by a slash, up to three names,
from four "et al."; the bibliography without the keyword as in the Harvard style. The commands are
the same as in every style. `chicago` stays the default, because it is the form of the general
guide. Footnotes start with a capital letter (LF 3.2), so "Vgl." instead of the exposé's "vgl.".

**Consequences:** `scripts/check-thesis.sh` asks for a keyword only with `chicago`. Under ITM the
footnote mark stands before the full stop when the citation refers to the sentence (ITM 6.2); the
author places it, the template does not move punctuation.
