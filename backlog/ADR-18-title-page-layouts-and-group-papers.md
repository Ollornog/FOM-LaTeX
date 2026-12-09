---
id: ADR-18
type: Decision
title: "Title page layouts and group papers: option titlepage, several authors"
status: erledigt
tags: [title-page, group]
created: 2026-12-09
superseded_by: ADR-19
---

**Partly superseded by [ADR-19](ADR-19-one-title-page-for-all-kinds-of-work.md) (0.5.0):** the option
`titlepage` with the exam and header layouts, the guides' seminar page and the keys `address` and
`email` are removed; every kind of work has the thesis page, up to six authors in two columns.
`\addauthor`, the declaration of a group, `\subtitle`, `\supervisor[<label>]` and empty fields
dropping their lines still hold as decided below.

**Context:** up to 0.3.7 the title page followed the `type`: LF Anhang 3 for a seminar paper,
LF Anhang 4 and ITM Anhang I for a thesis, the centred exposé page of ADR-11. Students write more
kinds of examinations in a module: term papers, group papers, self-reflections, transfer tasks
(T-34). Papers of that kind accepted in modules (set with a word processor; layouts only, nothing of
them is in the repository) show three forms:
1. one author: everything centred; title, subtitle on a line of its own; name, "Matrikelnummer: …",
   address, e-mail; then the kind of work, "als Prüfungsleistung im Rahmen des Moduls", the module,
   "im Studiengang …", "der FOM Hochschule …", the date, "vorgelegt bei" and the supervisor;
2. a group of five: the same page, the authors in two columns (each with name, student ID, address,
   e-mail), the odd fifth one centred below, with "zur Erlangung des akademischen Grades …"; a
   contents with one chapter per person; one declaration of authorship at the end;
3. a transfer task: no title page; a head of two lines on page 1, the module and
   "Wintersemester … | Prof. Dr. …", then the text.

Guide check (2026-12-09, both guides read in the original):
- LF 2.1 names what a title page holds (university, kind of work, degree, topic, name, supervisor,
  student ID, date) and gives models for a seminar paper and a thesis; nothing on other kinds.
- ITM 5.1: "Die Gestaltung ist weitgehend frei"; it lists name and student ID of the author, title,
  kind of work, university and programme, supervisor, date and place. Footnote 11: "Auf die Angabe
  von Adresse oder Kontaktdaten sollte verzichtet werden."
- Group papers: neither guide mentions them. There is no wording of the declaration for several
  authors (LF 2.10 and Anhang 8, ITM 7.2 give the first person singular; ITM 7.2: the examination
  board may set the binding wording) and no rule to mark who wrote which part.

**Options:**
- title page: a `type` per kind of work · one option for the layout, independent of the type · only
  an example file with its own title page code;
- authors: `\author{A \and B}` · `\addauthor{Name}[ID][address][e-mail]` with trailing optional
  arguments · `\addauthor[key=value]{Name}`;
- declaration of a group: singular, signed by each · the wording of the guides in the plural ·
  one declaration per person.

**Choice:**
- Option `titlepage=guide|exam|header`, independent of `type` (the type still sets the kind of
  work, the degree, the scope check and the back matter):
  - `guide` (default): the pages up to 0.3.7. The examples with the default options give the same
    PDF byte for byte as 0.3.7 (thesis, seminar, exposé; default, `guide=itm` with chicago-short,
    English, Harvard, Arial, the mark `unofficial`, confidentiality clause and declaration; built
    with a fixed `SOURCE_DATE_EPOCH` in the same folder).
  - `exam`: the exposé page generalised (form 1 and 2), for any type; with `type=expose` and
    `guide` it is the exposé page as before. Smaller gaps with several authors, so that five
    authors with address and e-mail and the logo fit on one page.
  - `header`: no title page and no page of its own; `\maketitlepage` marks the head, `\mainmatter`
    prints it above the text on Arabic page 1: the module in bold, then semester and supervisor
    with " | " (form 3). The head is not counted as text. No option to switch the lists off: a
    short paper leaves out `\makefrontmatter`, a longer one keeps it, the head then stands above
    the text after the contents. The names of the authors are not printed (form 3 has none); they
    are in the PDF metadata.
- `\addauthor[studentid=…, address={…}, email=…, signature=…]{Name}`: keys say what they are, any
  one can be left out, and a following line starting with "[" is never taken as an argument (the
  risk of trailing optional arguments). `\author`, `\studentid` and `\signature` stay the first
  person; without `\author` the first `\addauthor` is. Address and e-mail only on the `exam` page,
  and only if given (ITM footnote 11); the guides' pages show none.
- Several authors on the guides' pages: one line each, "Vorname Nachname, Matrikelnummer 123456",
  on the seminar page below "Autor/-innen:" (aligned after the label), on the thesis page below
  "von", without the student ID row of the table. PDF metadata: every author, separated by
  commas; the title with the subtitle "Titel: Untertitel".
- Declaration of a group: the wording of LF Anhang 8 and ITM 7.2 in the first person plural
  ("Hiermit versichern wir …", "Uns ist bekannt …", "für uns gültigen
  Rahmenprüfungsordnung"); one signature line per person, 1 cm apart: place and date, a line to
  sign on (the image of `signature` above it), the name; the labels "Ort, Datum", "Unterschrift",
  "Name" once below. Five persons fit on the page of the declaration. The confidentiality clause
  gets the same lines. The wording is derived, not given by FOM: if the examination board sets one,
  that one applies (README).
- No marking of the author of a chapter: neither guide asks for it; the example puts the name in
  the chapter heading, "Selbstreflexion Alex Muster", one file per person.
- Fields: `\subtitle` (a line of its own on every page; title page of a thesis 14 pt, of the exam
  page 14 pt not bold, on the seminar page bold like the title), `\supervisor[<label>]{…}` (the
  label replaces "Betreuer/-in", "Erstgutachter/-in" or "vorgelegt bei"). Every empty field drops
  its line: title, subtitle, author, kind of work, module (with "als Prüfungsleistung im Rahmen des
  Moduls"), degree (with "zur Erlangung des …"), programme, date, supervisor; without a date the
  signature line shows the place without comma. New strings in `fom-strings.def`: "Autor/-innen"
  (Authors), "(Name)".
- Example `group.tex` with `group/`: five authors, a self-reflection, one chapter per person in a
  file of its own, the declaration; built by `latexmk`, a fourth example PDF in the release.

**Consequences:** tests: the order of the lines of the exam page, two columns symmetric about the
centre with the fifth author centred, the page on one page, the PDF metadata, one signature line
per person below the declaration and the confidentiality clause, the plural only for groups, the
head of `header` in the first line of the text area and not counted, empty fields in `header`, on
the exam page and on the guides' pages, the guides' pages with three authors, and `titlepage=guide`
byte-identical to no option. The comparison with 0.3.7 is done by hand when a change touches the
title pages (tests/test_template.py cannot fetch the old class in CI).
