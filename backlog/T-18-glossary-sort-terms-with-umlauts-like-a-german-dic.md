---
id: T-18
type: Task
title: "Glossary: sort terms with umlauts like a German dictionary"
status: erledigt
milestone: M-3
points: 2
sprint: S1
created: '2026-12-08'
---
# T-18 — Glossary: sort terms with umlauts like a German dictionary

acro sorts glossary terms by character code, so "Ä…" comes after "Z…". Give `\addglossaryterm` a sort key derived from the term (Ä → Ae …) or document a `sort=` argument; test with an umlaut at the start. Follow-up of T-4 (ADR-8).

**Done (2026-12-08):** `\addglossaryterm` derives the sort key from the term: umlauts replaced by
their base letter (DIN 5007-1, variant 1), the term itself appended, so that "Arger" comes before
"Ärger"; acro's case folding turns ß into ss. A key in brackets still wins. Test: fixture with a
pair per umlaut (upper and lower case), ß, a tie and an own key.
