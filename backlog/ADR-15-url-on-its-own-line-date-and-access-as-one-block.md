---
id: ADR-15
type: Decision
title: "Bibliography: the URL on a line of its own, '(Datum) [Zugriff …]' as one unbreakable block"
status: erledigt
tags: [bibliography]
created: 2026-12-09
---

**Context:** LF 2.6 gives the pattern of an Internet source, "Verfasser (Stichwort, Jahr): Titel,
URL (Datum der Version) [Zugriff JJJJ-MM-TT]", and says nothing about where its lines break. Up to
0.3.2 the URL followed the title in the same line and broke wherever the line ended (B-6 keeps it out
of "https://"); the date and the access date could end up on different lines, "(2026)" at the end
of one line and "[Zugriff 2026-12-08]" on the next, or even "[Zugriff 2026-" and "12-08]". Found
while writing a thesis with the template (M-4).

**Options:** leave the breaks to TeX · an option for the layout below · the layout below as the
default of the template.

**Choice:** the default, decided by the maintainer for readability (2026-12-09); the guide is silent,
so it does not forbid it. In the bibliography every URL begins a line of its own within its entry: a
line break before the URL, not a new paragraph, so the hanging indent of 1 cm stays. "(Datum der
Version) [Zugriff JJJJ-MM-TT]", and "(keine Datumsangabe) [Zugriff …]" alike, is one unbreakable
block: it follows the end of the URL or, if it no longer fits there, goes to the next line as a
whole. A source type without a publisher that keeps its URL (T-24) sets "[Zugriff …]" the same way.
`onlinestyle=url` (T-10) begins the entry with the URL already and keeps its form. IEEE keeps its own
format.

**Consequences:** entries with a URL take a line more on average; the line before the URL ends
ragged. `fom-cite-common.def` sets the break in the field format `url` and the block with `\mbox` and
non-breaking spaces; tests/test_template.py checks both with URLs whose end falls on every position
of a line (B-11).
