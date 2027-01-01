<p align="center"><img src="docs/logo.png" alt="FOM-LaTeX" width="250" height="250"></p>

<h1 align="center">FOM-LaTeX</h1>

<p align="center"><b>English</b> · <a href="i18n/README.de.md">Deutsch</a></p>

<p align="right"><a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue" alt="License: MIT"></a></p>

Unofficial LaTeX template for seminar papers, exposés and bachelor or master theses at FOM Hochschule für
Oekonomie & Management, and for other examinations in a module: term papers, group papers,
self-reflections, transfer tasks. **This is not an official template of FOM Hochschule**; it is not endorsed
by it, and the FOM logo on the title page is a trademark of FOM Hochschule ([notices](NOTICE.md)).
Your paper shows the logo alone; the mark "LaTeX-Vorlage inoffiziell" below it appears only in the
example PDFs of the releases.

It implements the *Leitfaden zur formalen Gestaltung von Seminar- und Abschlussarbeiten* (January
2024, "LF") and the styles of the Word template *Formatvorlage Seminararbeiten* of the module
"Wissenschaftliches Arbeiten". With `guide=itm` it follows the *Leitfaden zur Gestaltung
wissenschaftlicher Arbeiten* of the faculties IT Management (Wirtschaftsinformatik) and Engineering
(version 1.4, March 2024, "ITM"). The template sets its own title page. FOM provides the title page
of a thesis in the Online-Campus (LF 2.1); being unofficial, the template cannot promise that FOM
accepts a LaTeX version or its title page: if in doubt, ask your supervisor. If the supervisor asks
for the Online-Campus page, put the PDF next to `thesis.tex` and write
`\titlepagepdf{titelblatt.pdf}` in `metadata.tex`, then it replaces the title page set by the
template.

## Quick start without installing anything (Overleaf)

1. **[Download the template (ZIP)](https://github.com/Ollornog/FOM-LaTeX/releases/latest/download/fom-latex.zip)**; do not unpack it.
2. **[Open Overleaf](https://www.overleaf.com/project)** and sign in (a free account is enough).
3. **New Project** → **Upload Project** → choose `fom-latex.zip`.
4. **Menu** → **Compiler**: **LuaLaTeX**. Main document: `thesis.tex` (thesis), `seminar.tex`
   (seminar paper), `expose.tex` (exposé) or `group.tex` (group paper).
5. **Recompile**. Enter your details in `metadata.tex` (seminar paper, exposé and group paper: at
   the top of `seminar.tex`, `expose.tex` or `group.tex`) and write in `chapters/` (`seminar/`,
   `expose/`, `group/`).
6. References: export your Zotero library as `references.bib` ([Zotero guide](docs/zotero.md)).

The free Overleaf account stops compiling after a time limit; a long thesis may need a licence or
your own computer.

## On your own computer

1. Install TeX Live (Linux), MacTeX (macOS) or MiKTeX (Windows) and an editor such as TeXstudio.
2. [Download the ZIP](https://github.com/Ollornog/FOM-LaTeX/releases/latest/download/fom-latex.zip) and unpack it.
3. In TeXstudio: **Options** → **Configure TeXstudio** → **Build**: compiler **LuaLaTeX**,
   bibliography tool **Biber**. Or on the command line: `latexmk thesis.tex`. The template's
   `latexmkrc` allows up to 8 LuaLaTeX runs instead of latexmk's 5: a long paper already needs 5
   when the contents, the lists and the pages of the abbreviations settle one after the other.
4. `scripts/check-thesis.sh thesis.tex` checks the rules of the guide (Linux, macOS with its own bash 3.2,
   Git Bash).

Step by step per operating system, mostly without admin rights, with VS Code as an alternative
editor, the font, Zotero and the typical errors: [local installation guide](docs/local-install.md).

## Local installation with an AI assistant

AI tools that can run commands on your computer (Claude Code, Codex, Cursor, GitHub Copilot in
agent mode and others) can do the installation with you. Unpack the ZIP, open the tool in that
folder and paste:

```text
Read docs/local-install.md and set this up for my system. Ask before every installation step,
avoid admin rights where possible, and finish by building thesis.tex as a test.
```

A chat in the browser cannot install anything; there the same prompt walks you through the guide
step by step. For writing with such a tool the ZIP contains `AGENTS.md` (read by most tools
automatically; `CLAUDE.md` points to it): it explains the folder, the build, the options and the
rules for citing, and it tells the tool not to change the layout of the class or invent sources.
The responsibility for the text stays with you: follow the rules of FOM on AI use and list every
AI tool (`\aitool`, LF 1.6, 2.9).

## Options

```latex
\documentclass[type=bachelor, citestyle=chicago, guide=general]{fom-latex}
```

| Option | Values | Effect |
|---|---|---|
| `type` | `seminar`, `bachelor` (default), `master`, `expose` | kind of work and degree or module on the title page, label of the supervisor, scope check |
| `citestyle` | `chicago` (default), `chicago-short`, `harvard`, `ieee` | citation style (LF 3.2; short footnotes without keyword: ITM 6.2.1; IEEE: ITM 6.2) |
| `guide` | `general` (default), `itm` | guide of the faculties IT Management and Engineering |
| `ibid` | – | "Ebd." for a repeated source in the footnotes (LF 3.2) |
| `language` | `german` (default), `english` | English headings, title pages and citation words for a paper in English (after agreement with the supervisor) |
| `onlinestyle` | `full` (default), `url` | Internet sources by URL and access date only, the variant of LF 2.6 (not with IEEE) |
| `legalsources` | `separate` (default), `bibliography` | court decisions and laws in their own lists (LF 2.7) or in the bibliography; with `guide=itm` one list unless `separate` is set (ITM 6.3) |
| `backmatter` | `newpage` (default), `continuous` | the lists after the text each on a new page, or with `continuous` the court decisions, laws, other sources and the AI tools list running on below the list before; the first list after the text, the appendix and the declaration still start a new page ([ADR-16](backlog/ADR-16-lists-after-the-text-on-the-same-page.md)) |
| `font` | `times` (default), `arial`, `calibri`, `sourcesans` | one font for the whole paper, the size adapted as the guides ask (LF 1.2 (2), ITM 5.2.2): Times New Roman 12 pt, footnotes 10 pt; Arial 11.5 pt (`guide=itm`: 11 pt), footnotes 9.5 pt; Calibri 12 pt, footnotes 10 pt; Source Sans 3 11.5 pt, footnotes 10 pt. Without the font installed its free twin of TeX Live (Tinos, Arimo, Carlito; Source Sans 3 is free itself); formulas in Fira Math with the sans-serif fonts ([ADR-17](backlog/ADR-17-font-presets.md)) |
| `appendixbreak` | – | every appendix part starts on a new page (`\addappendix`); default: the parts run on |
| `yearparens` | – | with `chicago-short`: "Vgl. Theisen (2021), S. 187." as in the example of ITM 6.2.1 |
| `unofficial` | – | the mark "LaTeX-Vorlage inoffiziell" below the logo; for the template's own example PDFs, not for a paper (the release passes it with `latexmk -usepretex='\PassOptionsToClass{unofficial}{fom-latex}'`) |

**Exposé** (`type=expose`, module "Exposé", about 1,500 words): title page "Exposé zur
Bachelor-Thesis als Prüfungsleistung im Rahmen des Moduls …" (`\thesiskind{Exposé zur Master-Thesis}`
and `\degree{…}` for a master thesis), then contents and list of tables. `expose.tex` gives the
outline of the module: 1 Problemstellung, Forschungsfrage und Zielsetzung, 2 Theoretischer
Hintergrund und Forschungsstand, 3 Methodisches Vorgehen, 4 Vorläufige Gliederung, 5 Zeitplan (a
table), then bibliography, Internet sources, AI tools list and declaration as numbered chapters 6–9
([ADR-11](backlog/ADR-11-expose.md)). `\wordtarget{1500}`: `scripts/check-thesis.sh` checks the
words against the range of ±15 % (the default tolerance of `type=expose`).

**One title page for every paper** ([ADR-19](backlog/ADR-19-one-title-page-for-all-kinds-of-work.md)):
seminar papers, term papers, group papers and self-reflections get the title page of a thesis (LF
Anhang 4, ITM Anhang I). Where a thesis names its degree ("zur Erlangung des Grades eines …"), a
paper with `\module{…}` names the module ("im Modul …"); with `type=seminar` the table at the bottom
says "Betreuer/-in" instead of "Erstgutachter/-in" and gets the rows `\semester{…}` and, with
`\wordsontitle`, "Anzahl Wörter 3.912 (Vorgabe 4.000)". `\thesiskind{Hausarbeit}` sets the kind of
work. Every empty field drops its line.

**Group papers**: `group.tex` is a self-reflection of six authors, one chapter per person in a file
of its own, one declaration of authorship in the plural with a signature line per person. Every
author is one `\addauthor`; up to **six** persons fit on the title page, in two columns below "von"
(name, below it the student ID; an odd last one centred). A seventh stops the build with an error.

```latex
\addauthor[studentid=100002, signature=signature-b]{Bea Beispiel}
```

Every key is optional; `\author` and `\studentid` stay the first person. The PDF metadata name every
author. Further fields: `\subtitle{…}` (a line of its own), `\supervisor[Dozent/-in]{…}` (another
label). The title page shows no address or e-mail (ITM 5.1, footnote 11). Neither guide has rules for
group papers; the plural of the declaration is the wording of the guides in the first person plural,
and if the examination board gives a wording of its own (ITM 7.2), that one applies.

**Scope in words**: `\wordtarget[tolerance=10, margin=2]{4000}` sets the scope the module asks for
(LF 1.2 (10a): "z. B. 4.000 Worte") as a range of target ± tolerance in percent, here 3,600 to 4,400
words. `scripts/check-thesis.sh` shows ✅ inside the range, ⚠️ within `margin` percent of the target
from an edge (default 2 %) and ❌ below or above it (exit code 1); the build warns above the range.
Neither guide names a tolerance, so the default is 0 (the exposé: 15): enter the one of the module
description; LF asks to agree on the exact scope with the first examiner, ITM 7.1 lets the examiner's
rules take precedence.

Up to 0.4.0 the option `titlepage=guide|exam|header` chose between three layouts and `\addauthor`
took `address` and `email`; since 0.5.0 they stop with an error that says what to do instead.

`guide=itm` changes: figure captions centred (write `\caption` below the figure), confidentiality
clause right after the title page without page number, back matter in the order bibliography, AI
tools, appendix, declaration last without page number.

Optional parts of the ITM guide (ITM 2.1, 5.1, 5.9), each with its list only if used: algorithms
(`\begin{algorithm}` with `\caption` and a `lstlisting` in the style `pseudocode`), source code
(`\begin{lstlisting}[language=Java, caption={…}]`) and a glossary (`\addglossaryterm{Term}{Explanation}`
in `glossary.tex`). `\IfGuideITM{…}{…}` includes them only with `guide=itm`, as `thesis.tex` shows
([ADR-8](backlog/ADR-8-itm-lists-packages.md)).

**English** (`language=english`, for a paper in English after agreement with the supervisor): title
pages, list names, captions and citation words in English, "FOM University of Applied Sciences for
Economics and Management", "Bibliography", "Figure 1: …", "Source: …", "Cf. Theisen, M. R., …",
"n. d."; hyphenation and quotation marks follow. Write the page as `[p.~12]`. The confidentiality
clause is the "Confidentiality Clause" both guides give for English papers (LF 1.3, ITM 7.2). The
declaration of authorship stays German: the guide offers its template in German only (LF 2.10), the
binding wording is set by the examination board (ITM 7.2), and FOM publishes no English one; it is
confirmed in the Online-Campus anyway. `scripts/check-thesis.sh` reports in English
([ADR-12](backlog/ADR-12-english-variant.md), [ADR-14](backlog/ADR-14-english-clause-german-declaration.md)).

## Citing

The commands are the same in every style:

| Command | Chicago (footnote) | Harvard | IEEE |
|---|---|---|---|
| `\citecf[S.~438]{key}` | ¹ Vgl. Mayer, D., Finanzinvestitionen, 2019, S. 438. | (vgl. Mayer, 2019, S. 438) | [vgl. 1, S. 438] |
| `\citeq[S.~438]{key}` | ¹ Mayer, D., Finanzinvestitionen, 2019, S. 438. | (Mayer, 2019, S. 438) | [1, S. 438] |
| `\citesee[S.~438]{key}` | ¹ S. dazu Mayer, D., … | (s. dazu Mayer, …) | [s. dazu 1, S. 438] |
| `\citecfs[S.~1]{a}[S.~2]{b}` | ¹ Vgl. A, …; B, …. | (vgl. A, …; B, …) | vgl. [1, S. 1], [2, S. 2] |
| `\sourcecite[In Anlehnung an][S.~8]{key}` | Quelle: In Anlehnung an Mayer, D., …, S. 8 | … | … |
| `\aicite{ChatGPT, Version 3.5, Zugriff am 01.11.2023}` | footnote | in brackets | in brackets |
| `\citecf{bverfg_1979}` (court decision) | ¹ Vgl. BVerfG, Beschl. v. 01.03.1979, 1 BvR 532/77, BVerfGE 50, 290–381. | (vgl. BVerfG, Beschl. v. 01.03.1979, 1 BvR 532/77) | [vgl. 1] |
| `\citecf[S.~300]{bverfg_1979}` (court decision, page) | ¹ Vgl. BVerfG, …, BVerfGE 50, 290 (300) = DB 32 (1979), S. 593–605. | (vgl. BVerfG, …, S. 300) | [vgl. 1, S. 300] |
| `\citelaw[§~16]{urhg}` (law, in the text) | § 16 UrhG | § 16 UrhG | § 16 UrhG |

In the Chicago style the citation follows the full stop (`Text.\citecf{key}`), in Harvard and
IEEE it precedes it (`Text \citecf{key}.`). Page numbers: `S.~45\psq` gives "S. 45 f.",
`S.~45\psqq` "S. 45 ff.". More in the [cheat sheet](CHEATSHEET.md).

**Short footnotes (ITM):** `citestyle=chicago-short` cites author, year and page in the footnote, as
the guide of the faculties IT Management and Engineering describes it (ITM 6.2.1): "¹ Vgl.
Mustermann/Zweitautor, 2019, S. 438." Names are separated by a slash, from four authors
"Beispiel et al."; the bibliography has no keyword, "Mustermann, Daniel (2019): …". Under ITM the
footnote mark stands before the full stop if the citation refers to the sentence (ITM 6.2):
`Text\citecf[S.~438]{key}.` ([ADR-10](backlog/ADR-10-chicago-short.md))

**Court decisions, laws and other sources (LF 2.7):** entries of the type `@jurisdiction` go to a
Rechtsprechungsverzeichnis, laws (`@legislation`), standards (`@standard`), patents, interviews,
archives and company documents (`@misc`) to a Quellenverzeichnis, both after the bibliography.
`keywords = {source}` or `keywords = {literature}` moves an entry. IEEE and `guide=itm` keep one
list ([ADR-7](backlog/ADR-7-legal-and-other-sources.md)); with `guide=itm`, `legalsources=separate`
gives a legal paper a Rechtsprechungsverzeichnis and a Gesetzesverzeichnis of its own, as ITM 6.3
allows. Examples in `references.bib`. If the
supervisor wants court decisions and laws in the bibliography, `legalsources=bibliography` puts them
there, sorted by court or title; the other sources stay in the Quellenverzeichnis
([ADR-13](backlog/ADR-13-legal-sources-in-the-bibliography.md)).

**Internet sources by URL only (LF 2.6):** the guide allows a variant that names an Internet source
by its address and the access date only. `onlinestyle=url` sets it in every citation and in the
list: "¹ Vgl. https://example.org/faq, Zugriff am 15.01.2024." (Harvard: "(vgl. https://…, Zugriff
am …)"), under "Internetquellen" "https://example.org/faq, Zugriff am 15.01.2024" without full stop,
sorted by the address without "https://" and "www." (LF Anhang 12). Such an entry needs no keyword.
The default is the full entry; IEEE keeps its own format.

**Keyword ("Stichwort"):** the Chicago style of FOM names a keyword of one or two words for every
source. The template takes it from the field `shorttitle`, in Zotero the field **Kurztitel**
(*Short Title*). Without one the full title is used and `scripts/check-thesis.sh` reports it.

## Zotero

Use the Zotero add-on Better BibTeX with an automatic export to `references.bib`:
[Zotero guide](docs/zotero.md). For Word documents there is a CSL style of the FOM citation style
by a third party, [FinnRiedel/fom-chigaco-citation](https://github.com/FinnRiedel/fom-chigaco-citation)
(GPL-3.0, not part of this template).

## What is implemented

| Requirement | Source | Implementation |
|---|---|---|
| A4, margins top 4, bottom 2, left 4, right 2 cm | LF 1.2 (9), Word | `geometry` |
| Times New Roman 12 pt, 1.5 lines, justified, 6 pt after paragraphs, hyphenation | LF 1.2 (2a), (3), (5), Word | Tinos if Times New Roman is missing |
| Another font throughout, its size adapted to about the text of a Times page (about 2,200 characters); 1.5 lines from the font's metrics as in Word | LF 1.2 (2a), (2c), ITM 5.2.2, ADR-17 | `font=arial`, `calibri`, `sourcesans` |
| Headings 12 pt bold, numbered "1", "1.1", number hanging 1.5 cm, 12 pt before, 6 pt after | LF 1.2 (2b), (8), Word | class |
| Footnotes 10 pt, single, separated by a rule, left-aligned, numbered through | LF 1.2 (2c), (6), (7) | class |
| Page number top centre; title page I without number, front matter Roman, text Arabic from 1 | LF 1.2 (10), Word | class |
| Page number and first line of the text 11.34 bp below the edge of their area, dot leaders without gaps, as Word sets them | LF Anhang 12, Muster Seminararbeit, ADR-9 | class |
| Order: title page, contents, lists of figures, tables, abbreviations, (formulas and symbols), (confidentiality), text, appendix, bibliography, (court decisions), (other sources), AI tools | LF 1.1 | `\makefrontmatter`, `\makebackmatter` |
| Captions bold above figures and tables, "Abbildung 1: …", source line below | LF 2.3, Word | `\source`, `\sourcecite` |
| Wide figures and tables on a landscape page of their own: shown in landscape in the PDF, top at the binding, page number upright at the top; the text runs on before it | LF 1.2 (9), (10), B-7 | `landscapefigure`, `landscapetable` |
| Formulas set off by a double line, indented 1 cm (`guide=itm`: centred, ITM 5.8), numbered "(1)", "(1a)", caption "Formel 1: …" with source; list of formulas and symbols | LF 2.5, ADR-6 | `formula`, `\addsymbol` |
| Bibliography: names italic, "(Stichwort, Jahr):", hanging indent 1 cm, no full stop, Internet sources separately; first entry 26.7 bp below the heading, 46.5 bp at a new initial letter; URLs "https://…" without "<>" on a line of their own in the font of the text, broken after "/", ".", "-" or "_", never inside "https://"; "(Datum) [Zugriff …]" never split | LF 2.6, Anhang 12, ADR-9, ADR-15, B-6, B-10, B-11 | `fom-cite-*.def` |
| Court decisions in a Rechtsprechungsverzeichnis, laws, standards, interviews, archives in a Quellenverzeichnis; laws cited in the text | LF 2.7, ADR-7 | `@jurisdiction`, `@legislation`, `\citelaw` |
| Appendix parts "Anhang I: …" | LF 2.8 | `\addappendix` |
| List of AI tools, AI citations | LF 1.6, 2.9 | `\aitool`, `\aicite` |
| Declaration of authorship (optional, confirmed in the Online-Campus) | LF 2.10, Anhang 8 | `\makedeclaration` |
| Confidentiality clause | LF 1.3, ITM 7.2 | `\confidential` |
| Algorithms "Algorithmus 1: …" with numbered lines, source code "Quelltext 1: …" in a fixed-width font, their lists after the list of tables; glossary after the appendix, sorted as in a German dictionary (Ä as A) | ITM 2.1, 5.1, 5.9, ADR-8 | `algorithm`, `lstlisting`, `\addglossaryterm` |
| One title page for every paper: the thesis page, a seminar or group paper with its module, "Betreuer/-in", semester and number of words in the table; every empty field drops its line | LF 2.1, Anhang 4, ITM 5.1, Anhang I, ADR-19 | `\maketitlepage`, `\module`, `\semester`, `\wordsontitle` |
| Scope: seminar e.g. 4,000 words, bachelor 40–60, master 60–80 pages; the words as a range target ± tolerance, a warning near its edges | LF 1.2 (10), ITM 7.1, ADR-19 | `\wordtarget[tolerance=…, margin=…]`, `scripts/check-thesis.sh` |
| Exposé: title page, outline of the module, schedule, back matter as numbered chapters; about 1,500 words (±15 %) | module "Exposé", ADR-11 | `type=expose`, `expose.tex` |
| Group papers: up to six authors in two columns on the title page, a declaration in the plural with a signature line each | LF 2.1, ITM 5.1, ADR-18, ADR-19 | `\addauthor`, `group.tex` |

`scripts/check-thesis.sh` also reports: missing keywords, a heading directly followed by a
subheading, a figure or table at the start of a section, a single subpoint (3.2.1 without 3.2.2),
a figure, table or captioned formula without a source line, a displayed formula outside the `formula`
environment (no caption, no source), AI citations without an entry in the list of AI tools.

## Open points

Where the guides leave a value open or contradict each other, the template chooses and says so:

- Bibliography: 6 pt between entries and one empty line more where the initial letter changes
  (LF 2.6 says single spacing and shows wider gaps at a new letter; the distances are measured in LF
  Anhang 12).
- Compared with Word (Muster Seminararbeit, LF Anhang 12, [ADR-9](backlog/ADR-9-comparison-with-word.md)):
  the remaining differences are below 0.5 mm (the last footnote line sits 1.4 bp lower). Word's word count includes the footnotes by default; the template counts the text only
  (LF 1.2 (10)), so its number is lower. The Muster lists Internet sources by their URL only, a
  variant LF 2.6 allows; the template uses the full entry, `onlinestyle=url` the variant.
- Bibliography ragged right (long URLs); the text is justified.
- Font size of another font: LF 1.2 (2a) names Arial 11.5 pt, ITM 5.2.2 Arial 11 pt; `font=arial`
  takes the value of the guide chosen. ITM 5.2.2 asks for about 37 lines of 60 characters, 2,200
  characters a page; on the page of both guides Times New Roman 12 pt gives about 31 lines of 85
  characters, about the same 2,200 characters. Calibri and Source Sans 3 get the size measured
  against Times New Roman 12 pt ([ADR-17](backlog/ADR-17-font-presets.md)); the title page's 14 and
  16 pt lines keep their size.
- Math in TeX Gyre Termes Math, a Times-like font; with the sans-serif fonts in Fira Math.
- Glossary (ITM): ITM 2.1 puts it after the appendix, ITM 5.1 also among the front matter lists; the
  template follows 2.1 ([ADR-8](backlog/ADR-8-itm-lists-packages.md)).
- "2facher Zeilenabstand" around formulas (LF 2.5): 27.6 bp between the lines of a formula and
  33.6 bp to the text before and after, measured against the guide's examples
  ([ADR-6](backlog/ADR-6-formula-spacing.md)); the caption of a formula 32.7 bp below the text line
  before it, as Word sets the guide's example ([ADR-9](backlog/ADR-9-comparison-with-word.md)); a
  caption above a figure or table alike.

## Development

```bash
git config core.hooksPath .githooks
./scripts/check.sh        # build, layout, citations, check script, hygiene
```

Requirements: TeX Live 2026 (LuaLaTeX, biber, latexmk), Python 3, poppler-utils, BusyBox. See
[CONTRIBUTING.md](CONTRIBUTING.md); every layout value names its source in the class comments.
Planned work: [backlog](backlog/README.md).

## License

[MIT](LICENSE). The biblatex settings are adapted from andygrunwald/FOM-LaTeX-Template (MIT); the
FOM logo is a trademark of FOM Hochschule and not covered by the MIT License. Details:
[NOTICE.md](NOTICE.md).
