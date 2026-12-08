---
id: T-18
type: Task
title: "Glossary: sort terms with umlauts like a German dictionary"
status: offen
milestone: M-3
points: 2
sprint: S1
created: '2026-12-08'
---
# T-18 — Glossary: sort terms with umlauts like a German dictionary

acro sorts glossary terms by character code, so "Ä…" comes after "Z…". Give `\addglossaryterm` a sort key derived from the term (Ä → Ae …) or document a `sort=` argument; test with an umlaut at the start. Follow-up of T-4 (ADR-8).
