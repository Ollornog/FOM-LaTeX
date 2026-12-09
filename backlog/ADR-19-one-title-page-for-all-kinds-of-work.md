---
type: Decision
title: One title page for all kinds of work
status: erledigt
id: ADR-19
tags: [title-page, group, scope]
created: '2026-12-09'
---
# ADR-19 — One title page for all kinds of work

Partly supersedes [ADR-18](ADR-18-title-page-layouts-and-group-papers.md): its option `titlepage`,
the exam and header layouts and the keys `address` and `email` are gone; `\addauthor`, the
declaration of a group, `\subtitle`, `\supervisor[<label>]` and "every empty field drops its line"
stay.

**Context:** 0.4.0 had three title page layouts (`titlepage=guide|exam|header`) and a fourth, the
left-aligned seminar page of LF Anhang 3. The PO (2026-12-09): the title page of the bachelor thesis
for everything, only the text adapted to seminar papers and group papers, up to six persons, and a
word scope with the tolerance the guides name or one set by the user; "im Rahmen ist ok, nah am
Rahmen Achtung, drüber oder drunter Fehler".

Guide check (both guides read in the original, 2026-12-09):
- LF 1.2 (10) a (p. 4): "Folgender Mindest- und Höchstumfang ist vorgesehen: a. Seminararbeiten/
  Assignments: In Abhängigkeit von der jeweiligen Modulbeschreibung z. B. 4.000 Worte." LF p. 5:
  "Der genaue Umfang der Arbeit sollte mit dem jeweiligen Erstgutachter abgesprochen werden", the
  numbers refer to the text without figures, tables, formulas, appendix and lists. **No tolerance.**
- ITM: no scope in words or pages. ITM 7.1: "Vielfach definieren Prüfende individuell Vorgaben,
  etwa zum Umfang der Ausarbeitung […] Weichen diese Vorgaben vom Leitfaden ab, dann genießen sie
  Vorrang und sind verbindlich." **No tolerance.**
- ITM 5.1, footnote 11: "Auf die Angabe von Adresse oder Kontaktdaten sollte verzichtet werden."
- Exposé: ±15 % around about 1,500 words from the module "Exposé" ([ADR-11](ADR-11-expose.md)).

**Options:**
- title page: keep the layouts and change the default · one layout, the thesis page, with the text
  per type;
- several authors: one line each, "Name, Matrikelnummer 100001" · two columns, the name and below it
  the student ID (an odd last one centred);
- fitting six authors: smaller gaps for any group · gaps that shrink only when the page is full;
- scope: an upper limit (`\wordlimit`) next to the target (`\wordtarget`) · one command for a range;
- tolerance default: a usual value such as 10 % · what the guides say, i.e. none.

**Choice:**
- **One title page** (`\fom@maintitle`), the thesis page of LF Anhang 4 / ITM Anhang I, for
  `type=seminar|bachelor|master`. The exposé keeps its own page of ADR-11, unchanged. Text per type:
  - `\module{…}` prints "im Modul" and the module (14 pt) in the form of the degree block, after it;
    a thesis without `\module` is unchanged;
  - table: "Erstgutachter/-in", with `type=seminar` "Betreuer/-in" (`\supervisor[<label>]`
    overrides); new rows `\semester` (before the date) and, with `\wordsontitle`, "Anzahl Wörter
    3.912 (Vorgabe 4.000)" (after the date): the target without tolerance, the numbers with the
    thousands separator of the language (German ".", English ",", LF writes "4.000 Worte");
  - every empty field drops its line, the rows of the table included. The rows are passed as
    arguments in braces (`\fom@tabrow`): an `&` in the text a false `\if` skips inside a cell (the
    word count row after the date) ends the cell and stops the build ("Incomplete \iffalse", seen
    in the first draft); in braces it is never seen.
- **Six authors, two columns.** Both forms were rendered with six authors, logo, programme, module,
  title, subtitle and the full table. One line each needed twice the shrinking of the gaps, and the
  last name touched the table; two columns (45 % of the text width each, the name and below it
  "Matrikelnummer 100001", 6 pt between the rows) make a block of three rows, symmetric about the
  centre, and the page keeps most of its gaps. Up to six persons (`\fom@maxauthors`); a seventh
  stops with "7 authors, at most 6 fit on the title page". The declaration of a group keeps one
  signature line per person; six fit on its page.
- **Gaps that shrink.** The fixed gaps of the thesis page (2 cm, 1.2 cm, 1.5 cm) may shrink to a
  quarter (`minus`), and 1 cm (at least 0.5 cm) stands above the table. Shrinking to half was not
  enough: the fullest page below measured 815 pt of material with 115 pt of shrink for a page of
  674 pt; with a quarter it needs about 85 % of the shrink. TeX shrinks only when the page would
  overflow; with room the `\vfill` takes the rest and nothing moves. So a thesis keeps its page byte
  for byte, and the fullest page (six authors, study centre, a title of two lines, subtitle, degree
  and module, two examiners, semester, date, words) still fits.
- **Removed (breaking, 0.5.0):** the option `titlepage` (exam and header layouts), the seminar page
  of LF Anhang 3, the keys `address` and `email` of `\addauthor` (ITM footnote 11, no room). Each
  stops with an error that says what to do instead, so that an old document does not silently get
  another page; the KOMA option `titlepage` is not passed through.
- **Scope: one command, a range.** `\wordtarget[tolerance=<percent>, margin=<percent>]{<words>}`
  for any type; `\wordlimit` of the first draft of this change was never released and is gone.
  `scripts/check-thesis.sh`: range = target ± tolerance (whole words, rounded down, as for the
  exposé before); ✅ inside, ⚠️ closer than `margin` percent of the target to an edge, ❌ below or
  above (exit code 1). The message names the words, the target, the range and the distance to the
  edge. The build warns above the range only (every draft is below it).
  - **tolerance: default 0**, because neither guide names one (LF: agree with the first examiner;
    ITM 7.1: the examiner's rules come first). The script then adds a hint to enter the tolerance of
    the module description. A usual value such as 10 % would be a rule the guides do not make.
    `type=expose`: 15, the ±15 % of ADR-11 through the same mechanism (the report of the exposé
    names the same range 1275–1725 as before).
  - **margin: default 2 %** of the target, 80 words at 4,000, about a third of a page: enough to
    react before handing in, small enough that a paper in the middle of a usual range of ±10 % is
    not flagged. The template counts while typesetting (headings, captions, footnotes not counted)
    and may differ from Word's count by a few words per page; the zone covers such a difference at
    the edges. An estimate, not a measurement; `margin=` changes it.

**Consequences:**
- Byte comparison against 0.4.0 by hand (`SOURCE_DATE_EPOCH`, the same folder, latexmk): thesis,
  master thesis, thesis with confidentiality clause, second examiner and declaration, thesis with
  `\wordtarget`, exposé, in nine option sets (default; `guide=itm, citestyle=chicago-short`;
  `language=english`; `unofficial`; `font=arial`; `font=calibri`; `font=sourcesans`;
  `citestyle=harvard, guide=itm, language=english`; `citestyle=ieee`): 45 of 45 PDFs identical.
  The suite keeps one of these comparisons: the thesis with and without `\wordtarget`.
- Seminar papers change on purpose (the thesis page instead of LF Anhang 3), so do group theses of
  0.4.0 (two columns instead of one line per person).
- The examples `seminar.tex`, `group.tex` and `expose.tex` are placeholders far below their targets:
  `scripts/check-thesis.sh` reports ❌ for their scope, like the thesis example for its pages.
- Tests: the order of the lines of seminar and group page, two columns symmetric, the odd fifth
  centred, the fullest page on one page with 0.5 cm above the table, empty fields including the
  table, the seventh author and the removed option and key as errors, the word count with its
  target and thousands separator (German and English), the build warning above the range, and every
  zone of the check (below, above, inside, near the lower and the upper edge, the default margin)
  also with BusyBox tools.
