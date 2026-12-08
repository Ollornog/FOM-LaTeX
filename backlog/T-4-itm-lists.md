---
id: T-4
type: Task
title: "ITM: glossary, list of algorithms and of source code"
status: erledigt
milestone: M-2
points: 3
tags: [itm]
created: 2026-12-08
---

ITM 2.1 and 5.1 name a glossary, a list of algorithms and a list of source code listings. Add them
as optional parts with `guide=itm` (glossaries or acro, listings).

**Done (2026-12-08):** ADR-8. Module `fom-lists.def`: `\addglossaryterm` (acro) and the glossary
last in the back matter; environment `algorithm` ("Algorithmus 1: …", pseudocode style with line
numbers) and `lstlisting` with caption ("Quelltext 1: …") from `listings`; their lists after the
list of tables. The example shows them with `guide=itm`.
