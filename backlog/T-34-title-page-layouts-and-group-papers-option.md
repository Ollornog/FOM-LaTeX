---
type: Task
title: 'Title page layouts and group papers: option titlepage, several authors'
status: erledigt
id: T-34
milestone: M-4
points: 13
created: '2026-12-09'
---
# T-34 — Title page layouts and group papers: option titlepage, several authors

Seminar papers, term papers, group papers, self-reflections and transfer tasks need other title pages than LF Anhang 3 and 4. Option titlepage=guide|exam|header: guide (default) keeps the title pages of the guides byte-identical; exam is the centred layout of an examination in a module, for every type; header prints no title page, only a two-line head (module; semester and supervisor) above the text. Several authors with addauthor (name, student ID, optional address and e-mail): two columns on the exam title page with the odd last one centred, one below the other on the guide title pages, all in the PDF metadata, one signature line each and a plural declaration. A subtitle line, an empty degree drops its line, a free label for the supervisor line; every empty field drops its line. Done when: fixtures for exam with five authors and for header, tests of order, two columns, empty fields and signature lines, mutations, default byte-identical to 0.3.7, ADR-18, docs, release 0.4.0.

**Done 2026-12-09 (0.4.0):** option `titlepage`, `\addauthor`, `\subtitle`, `\supervisor[<label>]`,
empty fields drop their lines, the declaration and the confidentiality clause of a group with a
signature line per person ([ADR-18](ADR-18-title-page-layouts-and-group-papers.md)). Neither guide
mentions group papers; the plural of the declaration is derived from the wording of the guides.
Example `group.tex` with `group/` (five authors, a fourth example PDF), fixture
`tests/fixtures/header.tex`; 39 checks in `titlepage_checks` of tests/test_template.py. Byte
comparison by hand against 0.3.7 (`SOURCE_DATE_EPOCH`, the same folder): 20 PDFs of thesis, seminar
and exposé in six option sets identical. Mutations (each restored by edit), each turned checks red:
two columns collapsed (5), odd last author not centred (2), empty degree printed (1), group
declaration in the singular (3), name missing on the signature lines (2), head counted as text (1),
PDF metadata with the first author only (2), default `titlepage=exam` (5), label alignment lost (1,
after sharpening the check, which first stayed green), first `\addauthor` not the first person (7),
head not printed (5), empty date printed (1).
