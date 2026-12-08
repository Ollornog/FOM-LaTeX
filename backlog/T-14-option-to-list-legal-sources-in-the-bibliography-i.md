---
id: T-14
type: Task
title: "Option to list legal sources in the bibliography instead of a separate list"
status: erledigt
milestone: M-3
points: 2
sprint: S1
created: '2026-12-08'
---
# T-14 — Option to list legal sources in the bibliography instead of a separate list

Some supervisors want court decisions and statutes in the bibliography. Offer a switch (e.g. `legalsources=bibliography`); the separate Rechtsprechungsverzeichnis stays the default. Follow-up of T-3.

**Done (2026-12-08):** `legalsources=bibliography` ([ADR-13](ADR-13-legal-sources-in-the-bibliography.md)),
default `separate`. Tests for chicago and harvard: no Rechtsprechungsverzeichnis, court decision and
law sorted into the bibliography, the other sources stay in the Quellenverzeichnis.
