---
id: T-27
type: Task
title: "guide=itm: a separate list of laws, as ITM 6.3 allows"
status: erledigt
milestone: M-3
points: 2
sprint: S1
created: '2026-12-08'
---
# T-27 — guide=itm: a separate list of laws, as ITM 6.3 allows

Found in T-22: ITM 6.3 asks for one list of sources "im Allgemeinen", but names a separate list of
laws for legal papers; a real ITM paper has one. With `guide=itm` the template always prints one list
(ADR-13). Let an explicit `legalsources=separate` give the separate lists under ITM while the default
stays one list; test both, update ADR-13.

**Done 2026-12-08 (ADR-13):** `guide=itm, legalsources=separate` prints the one list without court
decisions and laws, then a Rechtsprechungsverzeichnis and a Gesetzesverzeichnis; the default under
ITM stays one list. Tests of the order in the contents and of what stays in the one list.
