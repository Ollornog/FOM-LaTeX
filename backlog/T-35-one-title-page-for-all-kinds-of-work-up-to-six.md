---
type: Task
title: One title page for all kinds of work, up to six authors, word target as a range
status: erledigt
id: T-35
milestone: M-4
points: 13
created: '2026-12-09'
---
# T-35 — One title page for all kinds of work, up to six authors, word target as a range

Seminar papers, term papers and group papers get the title page of a thesis (LF Anhang 4, ITM Anhang I) with only the text adapted: the module where a thesis names its degree, Betreuer/-in in the table, semester and word count. Up to six authors fit on the page; a seventh is an error. The option titlepage=guide|exam|header and the keys address and email of addauthor are removed (breaking, 0.5.0). wordtarget[tolerance=, margin=]{n} is a range n plus or minus tolerance: check-thesis.sh shows ok inside, a warning near an edge, an error below or above. Done when: one title page for seminar and group, six authors on one page, seven an error, the range in check-thesis.sh with all three zones, theses and exposé byte-identical to 0.4.0, ADR-19, docs, release 0.5.0.
