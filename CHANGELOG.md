# Changelog

All notable changes are listed here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), versions follow
[Semantic Versioning](https://semver.org/).

## [Unreleased]

## [0.6.0] - 2027-01-01

### Added

- Option `appendixbreak`: every appendix part (`\addappendix`) starts on a new page; the default is unchanged, the
  parts run on (T-29). Both guides (LF 2.8, ITM 5.1) only ask that the parts are named separately, so the break stays
  optional.
- One appendix part as a PDF of its own: `latexmk -jobname=anhang-II -usepretex='\def\fomappendixonly{II}'
  thesis.tex` (or the number, `{2}`). Title page, lists, text and bibliography are dropped, there is no second main
  file (T-29). The pages count from 1, not as in the whole paper: the PDF is uploaded alone, and the page numbers of the
  whole paper would need the `.aux` of a full run of the same paper (stale, or missing on a fresh clone), which is
  more machinery than the separate file is worth. An unknown part is an error.

### Fixed

- Bibliography: corporate authors that start with two letters and a hyphen (IT-Planungsrat, EU-Kommission,
  QX-Connect) are sorted under the letter as printed; biber's default rule dropped the prefix (B-2).
- List of figures and tables (and the contents, the lists of formulas, algorithms and source code): the page number
  keeps a gap of 3 bp to the entry, or moves to the next line with its leader dots (B-8).
- `scripts/check-thesis.sh`, check 9 (page numbers in citations): counts every class citation command (`\citecf`,
  `\citeq`, `\citesee`, `\citelaw`), each `[page]{key}` pair of `\citecfs` once, and the biblatex commands `\footcite`,
  `\parencite`, `\autocite`, `\textcite`, `\cite`, `\sourcecite` with their postnote (B-5). Before, a paper that cited
  with `\citecfs` reported "1 of 1".
- New `\longtablesource{…}` for a longtable: its source line stays with the last row and is never set alone on the
  next page (B-9).
- A plain `latexmk` no longer fails after the unused examples (`seminar.tex`, `expose.tex`, `group.tex`) are deleted:
  `latexmkrc` builds only the start files that exist (B-1).
- Installation guide: an optional step for diagrams (`pgf`, `pgfplots`; TeX Live, MiKTeX, Debian, Fedora, Arch) and a
  row in the troubleshooting table for `tikz.sty not found` (B-4).

## [0.5.0] - 2026-12-10

### Removed (breaking)

- **Option `titlepage=guide|exam|header`** (T-35, ADR-19): every kind of work now has one title
  page. A document with `titlepage=…` stops with the error "Option titlepage=… was removed in
  FOM-LaTeX 0.5.0"; delete the option.
- **The seminar title page of LF Anhang 3** (left-aligned): a seminar paper gets the page of a
  thesis (below).
- **The keys `address` and `email` of `\addauthor`**: the title page shows name and student ID only
  (ITM 5.1, footnote 11); either key stops with an error.

### Changed

- **One title page for every paper** (ADR-19): the thesis page of LF Anhang 4 and ITM Anhang I for
  seminar papers, term papers, group papers and theses. A paper with `\module{…}` names the module
  ("im Modul …") in the form of the degree block; with `type=seminar` the table says "Betreuer/-in"
  instead of "Erstgutachter/-in" (`\supervisor[<label>]` still overrides). New rows: `\semester{…}`
  and, with `\wordsontitle`, "Anzahl Wörter 3.912 (Vorgabe 4.000)" with the thousands separator of
  the language. A thesis without `\module`, `\semester` and `\wordsontitle` is set as before, byte
  for byte (45 PDFs compared with 0.4.0). The exposé keeps its page.
- **Group papers: up to six authors**, in two columns below "von" (the name, below it the student
  ID; an odd last one centred); a seventh stops with an error. The gaps of the page shrink only when
  six authors, a long title and the full table would not fit otherwise.
- **`\wordtarget[tolerance=<percent>, margin=<percent>]{<words>}`** for any type: the scope as a
  range target ± tolerance. `scripts/check-thesis.sh` shows ✅ inside, ⚠️ near an edge (within
  `margin`, default 2 % of the target) and ❌ below or above (exit code 1), with the words, the
  target, the range and the distance to the edge; the build warns above the range. Neither guide
  names a tolerance (LF 1.2 (10a): agree with the first examiner; ITM 7.1: the examiner's rules come
  first), so the default is 0; the exposé keeps ±15 % (ADR-11). The placeholder examples are far
  below their targets and fail the scope check, like the thesis example.
- Example `seminar.tex` on the new page with `\wordtarget{4000}` and `\wordsontitle`; `group.tex`
  with six authors and `\wordtarget{2000}`.

To update: replace `fom-latex.cls`, `fom-strings.def` and `scripts/check-thesis.sh` with those of
0.5.0; remove `titlepage=…` from `\documentclass` and `address=…`, `email=…` from `\addauthor`.

## [0.4.0] - 2026-12-09

### Added

- Option `titlepage=guide|exam|header` (T-34, ADR-18) for other examinations in a module: term
  papers, group papers, self-reflections, transfer tasks.
  - `guide` (default): the title pages of the guides for the type, as before; the examples give the
    same PDF byte for byte as 0.3.7.
  - `exam`: the centred page "<kind> als Prüfungsleistung im Rahmen des Moduls <module>" of the
    exposé, for any type.
  - `header`: no title page; the module and "semester | supervisor" above the text on page 1.
- Several authors: `\addauthor[studentid=…, address={…}, email=…, signature=…]{Name}`, one per
  person; `\author` and `\studentid` stay the first person. Two columns on the `exam` title page
  (an odd last author centred below), one line each on the guides' title pages, every author in the
  PDF metadata. The declaration of authorship of a group is in the plural with a signature line per
  person; the confidentiality clause alike. Address and e-mail appear on the `exam` page only and
  only if given (the ITM guide advises against contact details).
- `\subtitle{…}` on a line of its own; `\supervisor[<label>]{…}` for another label than
  "vorgelegt bei", "Betreuer/-in" or "Erstgutachter/-in".
- Example `group.tex` with `group/`: a self-reflection of five authors, one chapter per person in a
  file of its own; a fourth example PDF in the release.

### Changed

- Every empty field drops its line on the title pages: without `\module` no "als Prüfungsleistung
  im Rahmen des Moduls", with `\degree{}` no "zur Erlangung des …" line, without a date no
  "Abgabedatum"; below the declaration the place without a comma if the date is empty. To update:
  replace `fom-latex.cls`, `fom-strings.def` and `latexmkrc` with those of 0.4.0.

## [0.3.7] - 2026-12-09

### Changed

- `latexmkrc` allows up to 8 LuaLaTeX runs instead of latexmk's default of 5 (T-33). A long paper
  already needs 5 when the contents, the lists and the pages of the abbreviations settle one after
  the other; one more moved page ended the build with "Maximum runs of lualatex reached". A build
  that does not settle in 8 runs still stops. To update: replace `latexmkrc` and `fom-latex.cls`
  with those of 0.3.7.

## [0.3.6] - 2026-12-09

### Fixed

- latexmk stopped with "Maximum runs of lualatex reached without getting stable files" when the
  headings of the lists after the text moved the contents onto a new page (B-12; found with
  Source Sans 3 at 12 pt, but any font or text could reach it). The first run asks biber for
  every list the class may print, so biber runs once instead of twice and the lists reach the
  contents one run earlier. To update: replace `fom-cite-common.def` and `fom-latex.cls` with
  those of 0.3.6.

### Changed

- Installation guide (T-32): the packages of the fonts checked against the package indexes and
  installed in the official container images of Debian 13, Fedora 44 and Arch. Fedora needs
  `texlive-arimo`, `texlive-carlito`, `texlive-sourcesans` and `texlive-firamath`, Arch
  `adobe-source-sans-fonts` (its `texlive-fontsextra` leaves out Source Sans 3); both added to the
  commands.

## [0.3.5] - 2026-12-09

### Added

- Option `font=times|arial|calibri|sourcesans` (T-31, ADR-17): one font for the whole paper, its
  size adapted as LF 1.2 (2) and ITM 5.2.2 ask. Arial 11.5 pt (`guide=itm`: 11 pt), footnotes
  9.5 pt, the values of the guides; Calibri 12 pt and Source Sans 3 11.5 pt, footnotes 10 pt,
  measured against Times New Roman 12 pt (characters a line and a page). Without the font
  installed its free twin of TeX Live (Arimo, Carlito; Source Sans 3 is free itself); formulas in
  Fira Math. Line heights as Word sets them, from the font's metrics; every distance that follows
  from them (headings, captions, bibliography, formulas, title page) changes with the font. The
  default `times` sets a paper exactly as 0.3.4. If neither the font nor its substitute is found,
  the build stops with a message naming the TeX Live package. To update: replace
  `fom-latex.cls`, `fom-cite-common.def`, `fom-cite-ieee.def`, `fom-formulas.def` and
  `fom-lists.def` with those of 0.3.5; for the new fonts install the TeX Live packages `arimo`,
  `carlito`, `sourcesans` and `firamath` (`docs/local-install.md`).

## [0.3.4] - 2026-12-09

### Added

- Option `backmatter=continuous` (T-30, ADR-16): the lists after the bibliography (court decisions,
  laws, other sources) and the AI tools list run on below the list before instead of starting a new
  page; a heading moves to the next page with its first entry rather than stand alone at the foot.
  The first list after the text, the appendix, the glossary and the declaration still start a new
  page, and the parts of the appendix are set exactly as with the default, so the number of text
  pages for the scope check stays the same. The default
  `backmatter=newpage` keeps every list on a new page as before; the template's notes on the guides
  record no rule for this break. To update: replace `fom-latex.cls` and `fom-cite-common.def` with
  those of 0.3.4.

## [0.3.3] - 2026-12-09

### Changed

- In the bibliography every URL begins a line of its own within its entry (a line break, the hanging
  indent stays), and "(Datum) [Zugriff JJJJ-MM-TT]" or "(keine Datumsangabe) [Zugriff …]" is never
  split: it follows the end of the URL or goes to the next line as a whole (B-11, ADR-15). The guide
  says nothing about these breaks; the template sets them for readability. To update: replace
  `fom-cite-common.def` with the one of 0.3.3.

### Fixed

- Internet sources and other entries with a URL (B-10): the bibliography sets the address without
  angle brackets, "https://… (2015-09-30) [Zugriff 2021-03-17]". The "<URL>" of the guide (LF 2.6)
  is a placeholder; up to 0.3.2 the template printed "<https://…>". Order, date of the page,
  "(keine Datumsangabe)", access date in brackets, font, line breaks and link stay as in 0.3.2;
  `onlinestyle=url` set the URL without brackets already, IEEE keeps its own format. To update:
  replace `fom-cite-common.def` with the one of 0.3.3.

## [0.3.2] - 2026-12-09

### Added

- Landscape figures and tables (B-7): `landscapefigure` and `landscapetable` work like `figure` and
  `table` (caption, label, source line, lists, `scripts/check-thesis.sh`) and put the content on a
  page of its own, turned so that its top lies at the binding. The PDF shows the page in landscape
  (/Rotate 90), the page number stands upright at the top centre of the page as read, as on every
  page (LF 1.2 (10)), and the text runs on to the end of the page before it instead of breaking
  there as `pdflscape`'s `landscape` does. To update: replace `fom-latex.cls` and
  `scripts/check-thesis.sh` with those of 0.3.2, then use the environments instead of `\rotatebox`
  or `landscape` around a float.

### Fixed

- URLs in the bibliography (B-6) are set in the font of the text, as the guide's examples, not in a
  typewriter font. A URL no longer breaks inside or directly after "https://" ("<https:" at the end of a
  line, "//www…" on the next, on a phone "<https: //www…"); it breaks preferably after "/", ".", "-" or
  "_", after a letter or digit only where a part does not fit on a line. To update: replace
  `fom-cite-common.def` with the one of 0.3.2.

## [0.3.1] - 2026-12-09

### Added

- `.github/CODEOWNERS` names the maintainer as owner of every path. Repository rulesets (no deletion or force-push of the default branch, tags cannot be moved or deleted) are settings, not files.

### Fixed

- The title page of a paper shows the FOM logo alone, as the title page models of the guides do
  (LF Anhang 3 and 4, ITM Anhang I). Up to 0.3.0 every title page said "LaTeX-Vorlage inoffiziell"
  below the logo, also in the papers students hand in (B-3). The mark is now the class option
  `unofficial`, off by default; only the release build sets it for the example PDFs
  (`latexmk -usepretex='\PassOptionsToClass{unofficial}{fom-latex}'`), the start files never do
  (ADR-5 amended). To update: replace `fom-latex.cls` with the one of 0.3.1 and build again.
- Seminar paper with `language=english`: the logo stands in the top right margin as in German. The
  English name of the university filled the first line, so the logo broke to a line of its own at
  the left and overlapped the name (found with B-3).

## [0.3.0] - 2026-12-08

### Added

- Internet sources by URL and access date only, the variant of LF 2.6 (`onlinestyle=url`, T-10):
  "Vgl. https://…, Zugriff am 15.01.2024." in the citation (Harvard in brackets, "Ebd." with `ibid`
  stays), "https://…, Zugriff am 15.01.2024" without full stop under "Internetquellen", sorted by the
  address without "https://" and "www." (LF Anhang 12). English: "accessed 2024-01-15". The full
  entry stays the default; with IEEE the option has no effect and warns. `scripts/check-thesis.sh`
  asks for no keyword of such an entry.
- Zotero guide (`docs/zotero.md`, German `i18n/zotero.de.md`): how Better BibTeX exports court
  decisions, laws and interviews, which fields go into Zotero's Extra field (`tex.type`,
  `tex.addendum`, `tex.howpublished`) and which are not printed (T-13). Test entries in the exported
  form (`tests/fixtures/bbt-export.bib`).
- Court decisions and laws optionally in the bibliography (`legalsources=bibliography`, T-14,
  ADR-13), sorted with the literature by court or title; no Rechtsprechungsverzeichnis then, the
  other sources stay in the Quellenverzeichnis. The separate lists stay the default (ADR-7).

- `scripts/check-thesis.sh` reports a displayed formula outside the `formula` environment
  (`equation`, `align`, `gather`, `multline`, `\[`, `$$` …), which has neither caption nor source
  (LF 2.5, T-15); with `guide=itm` as information only, because ITM 5.8 shows numbered equations
  without a caption. The example thesis sets its single equation in a `formula` block.

- Option `yearparens` for `citestyle=chicago-short`: "Vgl. Theisen (2021), S. 179–193." as in the
  example of ITM 6.2.1 (T-26, ADR-10); the comma form stays the default.
- `guide=itm` with an explicit `legalsources=separate`: court decisions in a Rechtsprechungsverzeichnis
  and laws in a Gesetzesverzeichnis after the one list, as ITM 6.3 allows for legal papers (T-27,
  ADR-13). Without the option ITM keeps one list.
- `scripts/check-thesis.sh` reports in English when the paper sets `language=english` (T-12): the same
  checks, every message in both languages; in an English paper the style check looks for "I think",
  "in my opinion", "I believe" and "one should".

### Fixed

- A court decision cited with a page shows it in the usual legal form, "Vgl. BVerfG, …, BVerfGE 65,
  1 (43) = NJW 1984, 419." instead of "…, BVerfGE 65, 1–71 = NJW 1984, 419, S. 43." (chicago,
  chicago-short; T-23). "S." or "p." before the page is dropped; Harvard keeps "S. 43".
- Interviews, archive records, videos and other sources without a publisher keep their URL and
  access date, "<https://…> [Zugriff 2026-05-10]", so a source that is only online can be found
  (T-24). Books and articles still print no URL (LF 2.6).
- Contents and lists: a page number wider than 1.55 em ("VIII") no longer sticks out of its box with
  an overfull line; the number takes its own width at the right margin, the dot leader runs up to it
  as in Word (T-28).
- Installation guide: package names checked against the package indexes (T-21). Debian needs
  `fonts-texgyre-math` for the formula font; Fedora 43 ships TeX Live 2023 like Ubuntu 24.04, so the
  table names Fedora 44; `latexmk` is listed on Fedora.
- The caption of a formula is 32.7 bp below the text line before it, as Word sets the guide's
  example (LF p. 15), instead of 25.2 bp (T-17, ADR-9).
- A caption above a figure or table is 32.7 bp below the text line before it, as in Word, instead of
  31.2 bp, or 33.6 bp after a line with descenders; formula captions no longer depend on the
  descenders of that line either (T-25, ADR-9).
- A bibliography built only from `\nocite` appears (T-19): the lists that have entries are now
  known from the entries biber writes, not from the first citation.

### Changed

- `language=english`: the confidentiality clause takes the English wording both guides give for
  English papers, "Confidentiality Clause … (Location, date) (genuine signature)" (LF 1.3, ITM 7.2).
  The declaration of authorship stays German: the guide has a German template only (LF 2.10) and
  FOM publishes no English one (T-11, ADR-14).
- Laws: the part of the gazette (`volume`, Zotero "Code Number") is printed, "(BGBl. I, 2097)" (T-13).
- README: the template keeps its own title page; `\titlepagepdf` is the fallback when a supervisor
  asks for the title page of the Online-Campus. Being unofficial, the template promises no acceptance
  (T-1).
- Glossary: terms are sorted as in a German dictionary (DIN 5007-1, variant 1: Ä as A, ß as ss,
  case ignored), the sort key comes from the term; a key in brackets still wins (T-18). Before, a
  term starting with an umlaut came after "Z" unless it had a key of its own.
- ADR-9 records the comparison with a real ITM seminar paper (T-22): the ITM parts agree where the
  ITM guide backs the paper; two variants it allows are planned (T-26, T-27).
- `guide=itm`: formulas are centred with the number at the right margin, as in every example of
  ITM 5.8, which has no rule on the indent (T-16, ADR-6). The general guide keeps the 1 cm indent
  of LF 2.5.

## [0.2.0] - 2026-12-08

### Changed

- Compared with Word (Muster Seminararbeit, Word template, LF Anhang 12, ADR-9): the page number and
  the first line of the text sit 11.34 bp below the edge of their area as in Word (0.65 bp lower and
  higher than before); dot leaders without gaps; bibliography, AI tools list and glossary start
  26.7 bp below their heading; 46.5 bp between entries at a new initial letter; the seminar title
  page follows the grid of empty lines of LF Anhang 3 (details line by line), the logo moves into the
  top margin.
- `@misc` entries are listed in the Quellenverzeichnis, no longer in the bibliography
  (`keywords = {literature}` keeps them there).

### Added

- English variant (`language=english`, T-5, ADR-12): title pages, list names, captions and citation
  words in English ("Bibliography", "Figure 1:", "Source:", "Cf.", "n. d.", "[accessed …]"), babel
  and biblatex in English. All strings of the class in the new module `fom-strings.def`. The
  declaration of authorship and the confidentiality clause keep the German wording (T-11).
- Local installation guide `docs/local-install.md` (German: `i18n/local-install.de.md`): TeX Live,
  MiKTeX or MacTeX per operating system, mostly without admin rights, editor, font, Zotero, a first
  test run and the typical errors (T-8). The README has a prompt to copy for AI assistants that do
  the installation.
- `AGENTS.md` (and `CLAUDE.md`, which imports it) for AI tools that help a student: folder, build,
  options, `scripts/check-thesis.sh`, citing, and what not to do (change the class, invent sources).
  Both go into the release ZIP; `tests/test_docs.py` checks that the files, options, commands and
  error messages named in the guides exist and that their links resolve.
- Document type exposé (`type=expose`, ADR-11): title page "Exposé zur Bachelor-Thesis als
  Prüfungsleistung im Rahmen des Moduls …", bibliography, Internet sources, AI tools list and
  declaration as numbered chapters; example `expose.tex` with the outline of the module and a
  schedule table, in the release ZIP and as example PDF. `scripts/check-thesis.sh` reports the words
  against `\wordtarget` with ±15 %.
- `citestyle=chicago-short` (ITM 6.2.1, ADR-10): footnotes with author, year and page,
  "Vgl. Mustermann/Zweitautor, 2019, S. 438.", the bibliography without keyword. New module
  `fom-cite-chicago-short.def`; `scripts/check-thesis.sh` reads the value and asks for no keyword.
- Formulas (LF 2.5, ADR-6): environment `formula` with the caption "Formel 1: …" above and a source
  line below; the lines of a formula are numbered "(1)", "(1a)", "(1b)". Set off by a double line
  (27.6 bp between formula lines, 33.6 bp to the text), indented 1 cm. New module `fom-formulas.def`.
- "Formel- und Symbolverzeichnis" after the list of abbreviations (LF 1.1, 2.5): captioned formulas
  and the symbols declared with `\addsymbol` in the new file `symbols.tex`.
- `scripts/check-thesis.sh` also reports a captioned formula without a source line and a formula
  at the start of a section.
- Court decisions and other sources (LF 2.7, ADR-7): Rechtsprechungsverzeichnis (`@jurisdiction`,
  sorted by court and date) and Quellenverzeichnis (laws, standards, patents, interviews, archives,
  `@misc`) after the bibliography; `\citelaw[§~16]{urhg}` cites a law in the text. Chicago cites a
  court decision in full in the footnote, Harvard by court, date and file number. IEEE and
  `guide=itm` keep one list. New module `fom-cite-legal.def`.
- ITM parts (ITM 2.1, 5.1, 5.9, ADR-8): environment `algorithm` ("Algorithmus 1: …", pseudocode
  with numbered lines), source code with `lstlisting` ("Quelltext 1: …"), their lists after the list
  of tables; glossary with `\addglossaryterm` (new file `glossary.tex`) last in the back matter.
  `\IfGuideITM{…}{…}` for parts of one guide only. New module `fom-lists.def`, new package `listings`.
- `\titlepagepdf{titelblatt.pdf}`: the title page PDF from the Online-Campus (LF 2.1) in place of
  the set title page, counted as page I without a number (the way back if the set title page is
  not accepted, T-1).
- `nightly-repeat` workflow: the full suite twice a night on main (only after new commits), a flaky
  test turns it red; `ci.yml` can be called by it (`workflow_call`).

### Fixed

- A source without author printed "V., o." instead of "o. V." (LF 2.6): the value is protected as one
  name.
- The release ZIP contains `docs/logo.png`, which the README in it shows; the file list moves to
  `.github/release_files`, and the release checks that `AGENTS.md` is in the ZIP.
- `scripts/check-thesis.sh` runs on macOS (bash 3.2, BSD grep, sed and paste): no `grep -P`, no
  `mapfile`, no GNU-only sed alternation (T-9). The suite runs it with BusyBox tools as well.
- The first entry of each bibliography list got the gap of a new initial letter whenever the text
  cited anything (biblatex's global instance counter).

## [0.1.0] - 2026-12-08

### Added

- Class `fom-latex.cls` (LuaLaTeX, KOMA-Script) with the layout of the FOM guide of January 2024
  and the Word template "Formatvorlage Seminararbeiten": A4, margins 4/2/4/2 cm, Times New Roman
  12 pt (Tinos if not installed), 1.5 lines, page number centred in the header, headings 12 pt bold
  with the number hanging at 1.5 cm, captions bold above figures and tables, footnotes 10 pt.
- Options `type=seminar|bachelor|master`, `citestyle=chicago|harvard|ieee` and `guide=general|itm`
  (guide of the faculties IT Management and Engineering, version 1.4: figure captions centred,
  confidentiality clause after the title page, declaration last, other order of the back matter).
- Citation styles: Chicago in footnotes (default), Harvard, IEEE; the same commands `\citecf`,
  `\citeq`, `\citesee`, `\citecfs` and `\sourcecite` in every style. Keyword from the field
  `shorttitle` (Zotero "Kurztitel"); Internet sources listed separately. Adapted from the biblatex
  settings of andygrunwald/FOM-LaTeX-Template (MIT, see `NOTICE.md`).
- Title pages for seminar papers (word count on request) and theses, with the FOM logo marked
  "LaTeX-Vorlage, inoffiziell"; confidentiality clause, declaration of authorship, list of AI tools,
  appendix parts "Anhang I, II, …".
- Word count of the text while typesetting; `scripts/check-thesis.sh` checks scope, keywords,
  outline, figures and tables, AI tools and citations against the guide.
- Zotero guide (Better BibTeX, keys, automatic export), cheat sheet, German translations.
- Test suite: build, layout measured in the PDF, citation examples in the wording of the guide,
  variants, check script, hygiene; CI on GitHub-hosted runners and a release workflow that
  publishes the template as a ZIP for Overleaf.

[Unreleased]: https://github.com/Ollornog/FOM-LaTeX/compare/v0.6.0...HEAD
[0.6.0]: https://github.com/Ollornog/FOM-LaTeX/compare/v0.5.0...v0.6.0
[0.5.0]: https://github.com/Ollornog/FOM-LaTeX/compare/v0.4.0...v0.5.0
[0.4.0]: https://github.com/Ollornog/FOM-LaTeX/compare/v0.3.7...v0.4.0
[0.3.7]: https://github.com/Ollornog/FOM-LaTeX/compare/v0.3.6...v0.3.7
[0.3.6]: https://github.com/Ollornog/FOM-LaTeX/compare/v0.3.5...v0.3.6
[0.3.5]: https://github.com/Ollornog/FOM-LaTeX/compare/v0.3.4...v0.3.5
[0.3.4]: https://github.com/Ollornog/FOM-LaTeX/compare/v0.3.3...v0.3.4
[0.3.3]: https://github.com/Ollornog/FOM-LaTeX/compare/v0.3.2...v0.3.3
[0.3.2]: https://github.com/Ollornog/FOM-LaTeX/compare/v0.3.1...v0.3.2
[0.3.1]: https://github.com/Ollornog/FOM-LaTeX/compare/v0.3.0...v0.3.1
[0.3.0]: https://github.com/Ollornog/FOM-LaTeX/compare/v0.2.0...v0.3.0
[0.2.0]: https://github.com/Ollornog/FOM-LaTeX/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/Ollornog/FOM-LaTeX/releases/tag/v0.1.0
