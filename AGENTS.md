# AGENTS.md: writing a paper with FOM-LaTeX

Instructions for AI tools with file access (Claude Code, Codex, Cursor, GitHub Copilot and others)
that help a student in this folder. The folder holds a seminar paper, exposé, bachelor or master
thesis or another examination in a module (term paper, group paper, self-reflection, transfer task)
at FOM Hochschule, written in LaTeX with the unofficial template FOM-LaTeX. The student is
the author; you assist. The paper is German, or English with `language=english`; this file and the code comments are English.

## Folder layout

| Path | Content | Change? |
|---|---|---|
| `thesis.tex` | thesis: class options, AI tools, appendix parts, order of the chapters | options, `\aitool`, `\addappendix`, `\input` lines |
| `metadata.tex` | title page of the thesis: title, name, supervisor, date | yes |
| `chapters/` | text of the thesis | yes |
| `seminar.tex`, `seminar/` | seminar paper: details at the top of `seminar.tex`, text in `seminar/` | yes |
| `expose.tex`, `expose/` | exposé: details at the top of `expose.tex`, text in `expose/` | yes |
| `group.tex`, `group/` | group paper (here a self-reflection of six authors): details at the top of `group.tex`, one file per person in `group/` | yes |
| `abbreviations.tex` | abbreviations (`\DeclareAcronym`) | yes |
| `symbols.tex` | symbols of the formulas (`\addsymbol`) | yes |
| `glossary.tex` | glossary, `guide=itm` only (`\addglossaryterm`) | yes |
| `references.bib` | bibliography, exported from Zotero | only through Zotero, see [Citing](#citing) |
| `appendix/` | appendix parts | yes |
| `fom-latex.cls`, `fom-cite-chicago.def` and the other `fom-*.def` | the class: layout of the guide and the Word template | **never** |
| `assets/` | FOM logo (trademark of FOM Hochschule) | **never** |
| `latexmkrc` | build settings (LuaLaTeX, biber) | **never** |
| `scripts/check-thesis.sh` | checks the measurable rules of the guide | **never** |
| `README.md`, `CHEATSHEET.md` | documentation and snippets to copy (German: `i18n/`) | no |
| `docs/local-install.md`, `docs/zotero.md` | installation per operating system, Zotero settings | no |

## Build and check

```sh
latexmk thesis.tex                    # builds thesis.pdf next to thesis.tex; seminar.tex, expose.tex, group.tex alike
scripts/check-thesis.sh thesis.tex    # rules of the guide; exit code 1 while a line shows ❌
```

- Build after every change and fix the errors and new warnings you caused (`thesis.log`).
- `scripts/check-thesis.sh` reads the last build. Report its ❌ lines to the student instead of
  working around them: scope, missing glyphs, unresolved references, sources without keyword,
  a heading directly followed by a subheading, a single subpoint, a figure, table or formula
  without a source line, a displayed formula outside the `formula` environment, AI citations
  without an entry in the list of AI tools.
- Nothing installed? Follow `docs/local-install.md` and ask before every installation step.

## Class options

Set in the first line of `thesis.tex` (`seminar.tex`, `expose.tex`, `group.tex`):
`\documentclass[type=bachelor, citestyle=chicago]{fom-latex}`.

| Option | Values |
|---|---|
| `type` | `seminar`, `bachelor` (default), `master`, `expose` |
| `citestyle` | `chicago` (default), `chicago-short`, `harvard`, `ieee` |
| `guide` | `general` (default), `itm` (faculties IT Management and Engineering) |
| `ibid` | "Ebd." for a repeated source |
| `language` | `german` (default), `english` |
| `onlinestyle` | `full` (default), `url` (Internet sources by URL and access date only, LF 2.6) |
| `legalsources` | `separate` (default), `bibliography` (court decisions and laws in the bibliography); with `guide=itm` one list unless set |
| `backmatter` | `newpage` (default), `continuous` (the lists after the bibliography run on below it instead of starting a new page) |
| `font` | `times` (default), `arial`, `calibri`, `sourcesans`: one font for the whole paper with the size the guides ask for; never `\setmainfont` or a font size in the document |
| `appendixbreak` | every appendix part on a new page (default: the parts run on) |
| `yearparens` | with chicago-short the year in brackets: "Vgl. Theisen (2021), S. 187." |
| `unofficial` | "LaTeX-Vorlage inoffiziell" below the logo, for the template's own example PDFs; never in a paper |

Change an option only when the student asks; the citation style and the guide are set by the
module or the supervisor. `\IfGuideITM{…}{…}` includes a part with `guide=itm` only.

Other settings in `metadata.tex` or the preamble: `\titlepagepdf{titelblatt.pdf}` (title page PDF
from the Online-Campus instead of the set one), `\confidential` and `\company{…}` (confidentiality
clause), `\wordtarget[tolerance=10, margin=2]{4000}` (scope of the module as a range of target ±
tolerance in percent; `scripts/check-thesis.sh` shows ✅ inside, ⚠️ near an edge, ❌ outside; the
guides name no tolerance, the default is 0, with `type=expose` 15: take the tolerance from the module
description, never guess it), `\wordsontitle` (word count on the title page),
`\makedeclaration` after `\makebackmatter` (declaration of authorship).

Every kind of work has the same title page, the one of a thesis; a paper with `\module` names its
module where a thesis names its degree. Title page fields: `\title`, `\subtitle`, `\author` and
`\studentid` (the first person), `\addauthor[studentid=…, signature=…]{Name}` (one more person each,
up to six in all; two columns on the title page, one signature line per person), `\thesiskind`,
`\module`, `\programme`, `\degree` (`\degree{}` drops its line), `\semester`, `\supervisor[label]{…}`,
`\date`, `\place`. An empty field drops its line. No address or e-mail on the title page (ITM
footnote 11); there is no field for them.

## Never change

- `fom-latex.cls`, the `fom-*.def` modules, `assets/`, `latexmkrc` and `scripts/check-thesis.sh`.
  Every value in them has a source in the guide; a change breaks the formal requirements.
- No layout in the document: no `\vspace`, `\newpage`, font sizes, margins, line spacing or
  packages that change the look. If a page looks wrong, explain why and ask the student.
- Do not delete or rewrite the student's text or comments without being asked.

## Citing

- Cite only with the commands of the class and only with keys that exist in `references.bib`:
  `\citecf[S.~12]{key}` (paraphrase, "Vgl."), `\citeq[S.~12]{key}` (direct quotation),
  `\citesee[S.~12]{key}` ("S. dazu"), `\citecfs[S.~1]{a}[S.~2]{b}` (several sources),
  `\citelaw[§~16]{key}` (a law, in the text). Never invent a source, a key, an author, a year, a page
  or a URL. If a source is missing, say so and ask the student to add it in Zotero.
- No citations or bibliography typed by hand: biblatex and biber produce both, including the lists
  of Internet sources, court decisions and other sources.
- A page only if the student knows it from the source; never guess one.
- Chicago (`chicago`): the citation follows the full stop, `Text.\citecf{key}`. Harvard, IEEE:
  before it, `Text \citecf{key}.` `chicago-short`: the mark before the full stop if the citation
  refers to the sentence.
- Direct quotations in `\enquote{…}`, longer ones in the `longquote` environment.
- Zotero usually keeps `references.bib` updated and overwrites changes made by hand: suggest
  corrections for Zotero. The keyword of the Chicago style is the field **Short Title**
  (`shorttitle`).
- You cannot verify a statement against a full text you have not read. Mark such passages for the
  student to check.

## Figures, tables, formulas and lists

- Figures and tables: `figure` or `table` with `\caption` and `\label`, below them the source line
  `\source{Eigene Darstellung}` or `\sourcecite[In Anlehnung an][S.~8]{key}`. Referred to in the
  text with `\ref`, never at the start of a section. With `guide=itm` the `\caption` of a figure
  goes below it. A table over several pages is a `longtable`: last row `\\*`, then `\longtablesource{…}` instead
  of the closing rule and `\source`. Too wide for the page: `landscapefigure` or `landscapetable`, the same with a page
  of its own in landscape; never `pdflscape`, `landscape` or a turned box around a float.
- Formulas: the `formula` environment with a caption and a source line, also for a single
  equation (no bare `equation`, `align` or `\[`); symbols in `symbols.tex` with `\addsymbol`.
- `guide=itm`: algorithms in the `algorithm` environment, source code with `lstlisting`, glossary
  terms with `\addglossaryterm`.
- Abbreviations: declare once in `abbreviations.tex` with `\DeclareAcronym{ID}{short = …, long = …}`,
  write `\ac{ID}` in the text. Common abbreviations of the Duden (z. B., usw.) are not listed.
- Appendix parts: `\addappendix{Title}{appendix/file}` in the preamble. Option `appendixbreak` starts each
  part on a new page. One part as a PDF of its own (upload, questionnaire):
  `latexmk -jobname=anhang-II -usepretex='\def\fomappendixonly{II}' thesis.tex` (also `{2}`); title page, lists,
  text and bibliography are dropped, pages count from 1. Keep `\mainmatter` and `\makebackmatter` in the main file.
- Contents, all lists and the bibliography are generated by `\makefrontmatter` and
  `\makebackmatter`. Never write them by hand.
- Between a heading and its first subheading a short introduction; a divided level has at least
  two points.

Snippets for all of this: `CHEATSHEET.md`.

## AI use and responsibility

- The rules of FOM on AI use apply (guide, sections 1.6 and 2.9). The student is responsible for
  every sentence and every source; what is allowed is agreed with the supervisor.
- Every AI tool used goes into the list of AI tools: `\aitool{Name, Version}` in the preamble.
  Text taken from an AI is cited with `\aicite{…}` (unchanged) or `\aicitecf{…}` (revised).
  Remind the student of both and offer to draft the entry with the real name and version.
- Prefer explaining, structuring, checking language and helping with LaTeX over writing passages.
  Say clearly which text you wrote. Text presented as the student's own that was written by you
  or copied from a source is plagiarism.
- No personal data of interviewees or internal company data in prompts unless the student
  decides so; a thesis with company data may need `\confidential`.

## Changing the template itself

This file is for writing a paper. Changes to the template belong in its repository; see the
[contributing guide](https://github.com/Ollornog/FOM-LaTeX/blob/main/CONTRIBUTING.md).
