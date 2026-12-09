---
type: Bug
title: "Bibliography: URL, date and access date break at any point of the line"
status: erledigt
id: B-11
milestone: M-4
points: 2
created: '2026-12-09'
---
# B-11 — Bibliography: URL, date and access date break at any point of the line

Found in real use (2026-12-09, by the author of a thesis): the URL of an Internet source starts
wherever the title ends, and the line may break between "(2026)" and "[Zugriff 2026-12-08]" or inside
the access date. Expected (ADR-15): the URL begins a line of its own within the entry, the hanging
indent stays; "(Datum) [Zugriff JJJJ-MM-TT]" and "(keine Datumsangabe) [Zugriff …]" are never split
and go to the next line as a whole if they do not fit behind the end of the URL.

**Done 2026-12-09 (0.3.3):** `fom-cite-common.def`: the field format `url` begins with a line break,
date and access date are boxes joined by a non-breaking space. tests/test_template.py: 24 Internet
sources whose URL ends at every position of a line; every URL starts a line, every "(2024-12) [Zugriff
2026-12-08]" stands on one line.
