---
id: ADR-3
type: Decision
title: The keyword ("Stichwort") comes from the field shorttitle
status: erledigt
tags: [citations, zotero]
created: 2026-12-08
---

**Context:** The FOM footnote style needs a keyword of one or two words per source. The
andygrunwald template reads it from `usera`, a field Zotero cannot fill.

**Options:** `usera` · `keywords` · `shorttitle`.

**Choice:** `shorttitle`; Zotero has the field "Kurztitel" (*Short Title*) and Better BibTeX exports
it as `shorttitle`. `usera` is mapped to `shorttitle` for bibliographies made for the andygrunwald
template.

**Consequences:** without a short title the full title is printed; `scripts/check-thesis.sh` reports
every such source.
