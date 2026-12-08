---
id: ADR-13
type: Decision
title: Court decisions and laws optionally in the bibliography (legalsources=bibliography)
status: erledigt
tags: [citations]
created: 2026-12-08
---

**Context:** ADR-7 puts court decisions into a Rechtsprechungsverzeichnis and laws into the
Quellenverzeichnis (LF 2.7). Some supervisors want them in the bibliography instead (T-14).

**Options:** move them per entry with `keywords = {literature}` (possible today, but not for court
decisions, which always went to their register) · a class option for the whole paper.

**Choice:** `legalsources=separate` (default, ADR-7) or `legalsources=bibliography`. With
`bibliography` the types `jurisdiction`, `legislation` and `legal` are literature: they appear in
the Literaturverzeichnis in their LF 2.7 format, sorted with the other entries by court (court
decisions, via `sortkey` from `institution`) or title (laws). Standards, patents, interviews,
archives and the other sources stay in the Quellenverzeichnis; `keywords = {source}` still moves
an entry there. The citation in the text does not change.

**Consequences:** IEEE and `guide=itm` have one list anyway; the option changes nothing there.
