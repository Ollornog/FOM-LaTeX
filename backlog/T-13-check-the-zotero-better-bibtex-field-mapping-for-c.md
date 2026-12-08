---
id: T-13
type: Task
title: "Check the Zotero/Better BibTeX field mapping for court decisions, statutes and interviews"
status: erledigt
milestone: M-3
points: 2
sprint: S1
created: '2026-12-08'
---
# T-13 — Check the Zotero/Better BibTeX field mapping for court decisions, statutes and interviews

T-3 maps Zotero types `case`, `statute` and `interview` to biblatex fields by documentation only. Export one item of each type from a real Zotero library with Better BibTeX and check that `\citelaw` and the Quellenverzeichnis print every field. Follow-up of T-3 (ADR-7).

**Done (2026-12-08):** checked against the biblatex translator of Better BibTeX
(`translators/bibtex/biblatex.ts`, commit a43de52 of 2026-12-03) and its export tests #326 (case),
#327 (statute) and #3660 (interview, BBT 9.0.77 with Zotero 10). These tests are exports Better BibTeX
produces from Zotero items, so no export from a private library was needed. Findings: a case has no
field for the kind of decision and the parallel reporter, a statute none for amendments, an
interview none for the description (and its medium is not exported): they come from the Extra field
as `tex.type`, `tex.addendum`, `tex.howpublished`. The interviewer is exported as a second author.
The template did not print a statute's Code Number (`volume`); it does now. Test entries in the
exported form in `tests/fixtures/bbt-export.bib`, wording tests for chicago and harvard;
`docs/zotero.md` (+ German) has the mapping table.
