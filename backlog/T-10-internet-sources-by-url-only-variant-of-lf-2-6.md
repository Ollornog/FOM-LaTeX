---
type: Task
title: Internet sources by URL only (variant of LF 2.6)
status: erledigt
id: T-10
milestone: M-3
points: 2
created: '2026-12-08'
sprint: S1
---
# T-10 — Internet sources by URL only (variant of LF 2.6)

LF 2.6 allows Internet sources to be listed by their URL and access date only, as a variant of the full entry (and the Muster Seminararbeit does so). Offer it as an option, e.g. onlinestyle=url, with the footnote 'Vgl. URL, Zugriff am ...'; the full entry stays the default. Follow-up of T-6 (ADR-9).

**Done (2026-12-08):** `onlinestyle=url` (default `full`). Wording of LF 2.6 (footnote example and
footnote 96) and LF Anhang 12: "Vgl. URL, Zugriff am TT.MM.JJJJ." in the footnote, "URL, Zugriff am
TT.MM.JJJJ" without full stop under "Internetquellen". The guide's list is ordered by the address
without scheme, so the list sorts by the URL without "https://" and "www.". Harvard cites the same
in brackets; `ibid` still gives "Ebd."; English "accessed" with the ISO date of the full entry. IEEE
keeps its own format (no guide basis for the variant there) and warns. An entry without URL keeps
the full form. Wording tests for chicago, chicago-short, harvard (English) and IEEE.
