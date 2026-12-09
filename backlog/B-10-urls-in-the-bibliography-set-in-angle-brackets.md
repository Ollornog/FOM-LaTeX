---
type: Bug
title: "URLs in the bibliography set in angle brackets: '<https://…>'"
status: erledigt
id: B-10
milestone: M-4
points: 1
created: '2026-12-09'
---
# B-10 — URLs in the bibliography set in angle brackets: '<https://…>'

Found in real use (2026-12-09, by the author of a thesis): Internet sources read
"<https://…> (2015-09-30) [Zugriff 2021-03-17]". The "<URL>" in the guide's pattern (LF 2.6) is a
placeholder like "Verfasser" or "Titel"; the angle brackets do not belong in the entry. Expected:
"https://… (2015-09-30) [Zugriff 2021-03-17]", everything else unchanged (order, date of the page,
"(keine Datumsangabe)", access date in brackets, URL in the font of the text, break rules of B-6, the
whole address as link). Affects chicago, chicago-short and harvard and the source types without a
publisher that keep their URL (T-24). `onlinestyle=url` (T-10) set the URL without brackets already;
IEEE uses its own format from biblatex-ieee and does not load the shared macro.

**Done 2026-12-09 (0.3.3):** `fom-cite-common.def`: the field format `url` sets the address without
"<" and ">". tests/test_template.py: the Internet sources, the interview (T-24), the English variant
and the long URL of B-6 expect the address without brackets; a new check finds no "<" before and no
">" after a URL in the bibliography. Zotero guide and README (en/de) updated.
