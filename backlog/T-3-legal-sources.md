---
id: T-3
type: Task
title: List of court decisions and other sources (Rechtsprechungs- und Quellenverzeichnis)
status: erledigt
milestone: M-2
points: 3
tags: [citations]
created: 2026-12-08
---

LF 2.7: court decisions in a separate register, other sources (standards, interviews, laws) in a
"Quellenverzeichnis". Map them to biblatex types (`jurisdiction`, `legislation`, `standard`,
`misc`) and print separate lists after the bibliography.

**Done (2026-12-08):** ADR-7. Rechtsprechungsverzeichnis and Quellenverzeichnis after the
bibliography (chicago, harvard); `\citelaw` for laws in the text; drivers for `jurisdiction` and
`legislation` in `fom-cite-legal.def`, used by all three styles; IEEE and `guide=itm` keep one list.
Wording tests against the LF 2.7 examples.
