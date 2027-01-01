# Cheat sheet: snippets to copy

<b>English</b> · <a href="i18n/CHEATSHEET.de.md">Deutsch</a>
<br /><br />

Everything here can be copied into the chapter files (`chapters/01-einleitung.tex` etc.). The
example text in the snippets is German, like the paper.

## Basic rules

- **New paragraph:** an empty line. A single line break in the source changes nothing.
- **Comment:** everything after `%` is not printed.
- **Special characters:** write `%`, `&`, `_`, `#` and `$` as `\%`, `\&`, `\_`, `\#` and `\$`.
- **Quotation marks:** `\enquote{Text}` gives „Text“.
- **Dash:** `--` gives –, e.g. `S.~12--14`.
- **Another font:** `font=arial`, `calibri` or `sourcesans` in `\documentclass`, never
  `\setmainfont`: the option also sets the size the guides ask for (ADR-17).

## Title page and several authors

In the preamble (ADR-19). Every paper has the title page of a thesis; a term paper,
self-reflection or seminar paper names its module instead of a degree:

```latex
\documentclass[type=seminar]{fom-latex}
\title{Titel der Arbeit}
\subtitle{Untertitel}                       % a line of its own
\thesiskind{Hausarbeit}                     % default with type=seminar: Seminararbeit
\programme{Wirtschaftsinformatik}
\module{Wissenschaftliches Arbeiten}        % "im Modul …"
\semester{Wintersemester 2026/27}           % a row of the table
\supervisor{Prof. Dr. Vorname Nachname}     % \supervisor[Dozent/-in]{…}: another label
\wordtarget[tolerance=10]{4000}             % 3,600 to 4,400 words, checked by scripts/check-thesis.sh
\wordsontitle                               % "Anzahl Wörter 3.912 (Vorgabe 4.000)"
```

`\wordtarget[tolerance=<percent>, margin=<percent>]{<words>}`: ✅ inside target ± tolerance, ⚠️
closer than `margin` (default 2 % of the target) to an edge, ❌ below or above. The guides name no
tolerance (default 0; exposé 15): take the one of the module description.

Group paper: one `\addauthor` per person, up to six, every key optional; on the title page two
columns, at the end one declaration with a signature line each (`\makedeclaration`):

```latex
\addauthor[studentid=100001]{Alex Muster}
\addauthor[studentid=100002, signature=unterschrift-b]{Bea Beispiel}
```

## Headings

```latex
\chapter{Grundlagen}          % 1
\section{Begriffe}            % 1.1
\subsection{Prozess}          % 1.1.1
\subsubsection{Modell}        % 1.1.1.1
```

Exposé (`expose.tex`): the schedule is a table like the one in the section "Tables" below,
captioned "Zeitplan der Bachelor-Thesis" with the source line "Eigene Darstellung".

Between a heading and its first subheading there is a short introduction (LF 2.2), and every
divided level has at least two points: 3.2.1 needs a 3.2.2. `scripts/check-thesis.sh` checks both.

## Citing

The key (`theisen_2021`) is the first line of an entry in `references.bib`.

```latex
Sinngemäß übernommen.\citecf[S.~187]{theisen_2021}         % ¹ Vgl. Theisen, M. R., …, S. 187.
\enquote{Wörtlich übernommen.}\citeq[S.~187]{theisen_2021}  % ¹ Theisen, M. R., …, S. 187.
Nur lose angelehnt.\citesee[S.~187\psqq]{theisen_2021}      % ¹ S. dazu Theisen, …, S. 187 ff.
Zwei Quellen.\citecfs[S.~1]{autor_2012}[S.~2]{zeitschrift_2018}   % ¹ Vgl. Autor, …; Probe, ….
```

Chicago style: the citation follows the full stop. Harvard and IEEE: before the full stop, after a
space: `Text \citecf[S.~187]{theisen_2021}.`

Short footnotes of the ITM guide (`citestyle=chicago-short`, ITM 6.2.1): the mark before the full
stop if the citation refers to the sentence.

```latex
Sinngemäß übernommen\citecf[S.~187]{theisen_2021}.         % ¹ Vgl. Theisen, 2021, S. 187.
% with the option yearparens (example of ITM 6.2.1):          % ¹ Vgl. Theisen (2021), S. 187.
```

Internet sources with `onlinestyle=url` (LF 2.6 variant): the same commands, the URL replaces
author, keyword and year.

```latex
Sinngemäß übernommen.\citecf{verein_oj}   % ¹ Vgl. https://example.org/faq, Zugriff am 15.01.2024.
```

## Longer quotations

```latex
\begin{longquote}
\enquote{Langes wörtliches Zitat …}\citeq[S.~190]{theisen_2021}
\end{longquote}
```

## Abbreviations

In `abbreviations.tex`: `\DeclareAcronym{ERP}{short = ERP, long = Enterprise Resource Planning}`.
In the text `\ac{ERP}`: the first use prints "Enterprise Resource Planning (ERP)", later ones "ERP".
Common abbreviations of the Duden (z. B., usw.) are not listed (LF 2.4).

## Figures

```latex
\begin{figure}
  \caption{Titel der Abbildung}\label{fig:prozess}
  \includegraphics[width=\linewidth]{figures/prozess}
  \sourcecite[In Anlehnung an][S.~8]{zeitschrift_2018}   % or: \source{Eigene Darstellung}
\end{figure}
```

Refer to it in the text: `Abbildung~\ref{fig:prozess} zeigt …`. Never at the start of a section
(LF 2.3). With `guide=itm` the `\caption` goes below the figure.

## Tables

```latex
\begin{table}
  \caption{Titel der Tabelle}\label{tab:vergleich}
  \begin{tabular}{L{4cm}L{4cm}L{4cm}}
    \toprule
    Merkmal & Variante A & Variante B \\
    \midrule
    Kosten  & gering     & hoch \\
    \bottomrule
  \end{tabular}
  \source{Eigene Darstellung}
\end{table}
```

## Table over several pages (longtable)

A `longtable` has its caption inside the table. Its source line goes in with `\longtablesource`, in place
of the closing `\hline`, and the last row ends with `\\*`: then the line cannot land alone on the next
page (with `\source` after `\end{longtable}` it can). One line, so keep it short.

```latex
\begin{longtable}{ll}
  \caption{Anforderungen}\label{tab:anforderungen}\\
  \hline Merkmal & Wert \\ \hline \endhead
  Kosten & gering \\
  Aufwand & hoch \\*
  \longtablesource{Eigene Darstellung}
\end{longtable}
```

## Landscape figures and tables

A figure or table too wide for the page goes on a page of its own in landscape: `landscapefigure`
and `landscapetable` work like `figure` and `table`, with caption, label and source line, and the
lists show them. The content is as wide as the text height of the page (`\linewidth`).

```latex
\begin{landscapefigure}
  \caption{Gesamtprozess}\label{fig:gesamtprozess}
  \includegraphics[width=\linewidth]{figures/gesamtprozess}
  \source{Eigene Darstellung}
\end{landscapefigure}
```

The page follows the page on which the text continues; it is not set at the place in the source. The
PDF shows it in landscape, the print has its top at the binding, and the page number stands upright
at the top as on every page. No `pdflscape`, `\rotatebox` or `\newpage` in the document.

## Court decisions, laws and other sources

LF 2.7: court decisions go to the Rechtsprechungsverzeichnis, laws, standards, interviews and
archives to the Quellenverzeichnis. A law is cited in the text, not in a footnote.

```latex
Urteil.\citecf{bverfg_1979}            % Vgl. BVerfG, Beschl. v. 01.03.1979, 1 BvR 532/77, ...
Urteil.\citecf[S.~300]{bverfg_1979}    % ..., BVerfGE 50, 290 (300) = ... (page in brackets, T-23)
Das regelt \citelaw[§~16]{urhg}.       % § 16 UrhG
Interview.\citecf[im Anhang Nr.~2, S.~67]{zuend_2012}
```

```bibtex
@jurisdiction{bverfg_1979, institution = {BVerfG}, type = {Beschl.}, date = {1979-03-01},
  number = {1 BvR 532/77}, journaltitle = {BVerfGE}, volume = {50}, pages = {290--381},
  addendum = {DB 32 (1979), S.~593--605}}
@legislation{urhg, title = {Gesetz über Urheberrechte ... -- Urheberrechtsgesetz},
  shorttitle = {UrhG}, date = {1965-09-09}, journaltitle = {BGBl I}, pages = {1273}}
@standard{din_16511, number = {DIN 16511}, title = {Korrekturzeichen},
  shorttitle = {Korrekturzeichen}, howpublished = {Ausgabe 1966-01}, date = {1966}}
```

`keywords = {source}` moves any entry to the Quellenverzeichnis, `keywords = {literature}` keeps
one in the bibliography. IEEE and `guide=itm`: one list (`guide=itm, legalsources=separate`: lists of
court decisions and laws of their own, ITM 6.3). Court decisions and laws in the bibliography for
the whole paper: `legalsources=bibliography` in `\documentclass`.

Every list after the text starts a new page. `backmatter=continuous` in `\documentclass` lets the
lists after the bibliography (court decisions, laws, other sources, AI tools) run on below the one
before; the bibliography, the appendix and the declaration still start a new page.

## Formulas

LF 2.5: set off from the text, indented 1 cm (with `guide=itm` centred, ITM 5.8), numbered, captioned "Formel 1: …" with a source. A
transformation keeps the number and gets a letter, "(1a)". No blank line before or after a
formula. End the formula with a full stop; align the equals signs with `&=`.

```latex
\begin{formula}{Kapitalwert einer Investition}\label{f:kapitalwert}
  \begin{align}
    C_0 &= \sum_{t=1}^{n} \frac{Z_t}{(1+i)^t} - A_0 \label{eq:kapitalwert}\\
        &= \sum_{t=0}^{n} \frac{Z_t}{(1+i)^t}. \label{eq:kapitalwert-a}
  \end{align}
  \sourcecite[In Anlehnung an][S.~440]{mustermann_2019}
\end{formula}
```

`Formel~\ref{f:kapitalwert}` gives "Formel 1", `\eqref{eq:kapitalwert-a}` "(1a)". Every
displayed formula goes into a `formula` block, a single equation too (LF 2.5); `scripts/check-thesis.sh`
reports an `equation`, `align` or `\[` outside one (with `guide=itm` only as a
note: ITM 5.8 allows equations without a caption). Symbols for the "Formel- und
Symbolverzeichnis" go into `symbols.tex`:

```latex
\addsymbol{$C_0$}{Kapitalwert}
```

## Algorithms, source code, glossary (ITM)

ITM 5.9 and 5.1; the lists appear only if used.

```latex
\begin{algorithm}
  \caption{Euklidischer Algorithmus (Pseudocode)}\label{alg:euklid}
  \begin{lstlisting}[style=pseudocode]
Euklid(a, b)
  solange b $\neq$ 0
  ...
\end{lstlisting}
\end{algorithm}

\begin{lstlisting}[language=Java, caption={Euklidischer Algorithmus (Java)}, label=lst:euklid]
static int ggt(int a, int b) { ... }
\end{lstlisting}
```

Write `\end{lstlisting}` at the start of the line, or the spaces before it become an empty
numbered line. Glossary terms go into `glossary.tex`:

```latex
\addglossaryterm{Cloud-Computing}{Bereitstellung von Rechenleistung über das Internet.}
\addglossaryterm{Änderungsmanagement}{…}  % sorted as in a dictionary, Ä as A, ß as ss
\addglossaryterm[Zwei]{2-Faktor-Authentisierung}{…}  % sort key of your own in brackets
```

## AI tools

```latex
Unverändert übernommen.\aicite{ChatGPT, Version 3.5, Zugriff am 01.11.2023}
Überarbeitet.\aicitecf{DeepL Write, Zugriff am 01.11.2023}
```

In the preamble (`thesis.tex`), for the list of AI tools: `\aitool{ChatGPT, Version 3.5}`.

## Appendix

In the preamble: `\addappendix{Fragebogen}{appendix/fragebogen}` gives "Anhang I: Fragebogen". The parts run on; `appendixbreak` in `\documentclass` starts each part on a
new page.

One part as a PDF of its own (questionnaire, interview transcript to upload separately):

```
latexmk -jobname=anhang-II -usepretex='\def\fomappendixonly{II}' thesis.tex
```

The PDF holds only that part ("Anhang II: …"), without title page, contents, text and bibliography; the pages
count from 1. `-jobname` keeps the whole paper's files untouched. The part is named by numeral (`II`) or number
(`2`); an unknown part stops with an error. `\mainmatter` and `\makebackmatter` must stand in the main file, as in
`thesis.tex`.

<br /><br />
<p align="right"><img src="docs/logo.png" alt="FOM-LaTeX" width="60" height="60"></p>
