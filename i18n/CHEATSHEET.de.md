# Spickzettel: Bausteine zum Kopieren

<a href="../CHEATSHEET.md">English</a> · <b>Deutsch</b>
<br /><br />

Alles hier lässt sich in die Kapiteldateien (`chapters/01-einleitung.tex` usw.) kopieren.

## Grundregeln

- **Neuer Absatz:** eine Leerzeile. Ein einzelner Zeilenumbruch im Quelltext ändert nichts.
- **Kommentar:** alles nach `%` wird nicht gedruckt.
- **Sonderzeichen:** `%`, `&`, `_`, `#` und `$` als `\%`, `\&`, `\_`, `\#` und `\$` schreiben.
- **Anführungszeichen:** `\enquote{Text}` ergibt „Text“.
- **Gedankenstrich:** `--` ergibt –, z. B. `S.~12--14`.
- **Andere Schrift:** `font=arial`, `calibri` oder `sourcesans` in `\documentclass`, nie
  `\setmainfont`: die Option setzt auch den Schriftgrad, den die Leitfäden verlangen (ADR-17).

## Titelblatt und mehrere Personen

In der Präambel (ADR-19). Jede Arbeit hat das Titelblatt der Thesis; eine Hausarbeit,
Selbstreflexion oder Seminararbeit nennt statt eines Grades ihr Modul:

```latex
\documentclass[type=seminar]{fom-latex}
\title{Titel der Arbeit}
\subtitle{Untertitel}                       % eigene Zeile
\thesiskind{Hausarbeit}                     % Vorgabe bei type=seminar: Seminararbeit
\programme{Wirtschaftsinformatik}
\module{Wissenschaftliches Arbeiten}        % „im Modul …“
\semester{Wintersemester 2026/27}           % eine Zeile der Tabelle
\supervisor{Prof. Dr. Vorname Nachname}     % \supervisor[Dozent/-in]{…}: andere Bezeichnung
\wordtarget[tolerance=10]{4000}             % 3.600 bis 4.400 Wörter, geprüft von scripts/check-thesis.sh
\wordsontitle                               % „Anzahl Wörter 3.912 (Vorgabe 4.000)“
```

`\wordtarget[tolerance=<Prozent>, margin=<Prozent>]{<Wörter>}`: ✅ innerhalb Vorgabe ± Puffer, ⚠️
näher als `margin` (Standard 2 % der Vorgabe) an einem Rand, ❌ darunter oder darüber. Die Leitfäden
nennen keinen Puffer (Standard 0; Exposé 15): den der Modulbeschreibung nehmen.

Gruppenarbeit: ein `\addauthor` je Person, höchstens sechs, jeder Schlüssel freiwillig; auf dem
Titelblatt zweispaltig, am Ende eine Erklärung mit einer Unterschriftszeile je Person
(`\makedeclaration`):

```latex
\addauthor[studentid=100001]{Alex Muster}
\addauthor[studentid=100002, signature=unterschrift-b]{Bea Beispiel}
```

## Überschriften

```latex
\chapter{Grundlagen}          % 1
\section{Begriffe}            % 1.1
\subsection{Prozess}          % 1.1.1
\subsubsection{Modell}        % 1.1.1.1
```

Exposé (`expose.tex`): Der Zeitplan ist eine Tabelle wie im Abschnitt „Tabellen“ unten, beschriftet
mit „Zeitplan der Bachelor-Thesis“ und der Quellenzeile „Eigene Darstellung“.

Zwischen einer Überschrift und ihrer ersten Unterüberschrift steht eine kurze Einführung (LF 2.2),
und jede unterteilte Ebene hat mindestens zwei Punkte: Zu 3.2.1 gehört ein 3.2.2.
`scripts/check-thesis.sh` prüft beides.

## Zitieren

Der Schlüssel (`theisen_2021`) ist die erste Zeile eines Eintrags in `references.bib`.

```latex
Sinngemäß übernommen.\citecf[S.~187]{theisen_2021}         % ¹ Vgl. Theisen, M. R., …, S. 187.
\enquote{Wörtlich übernommen.}\citeq[S.~187]{theisen_2021}  % ¹ Theisen, M. R., …, S. 187.
Nur lose angelehnt.\citesee[S.~187\psqq]{theisen_2021}      % ¹ S. dazu Theisen, …, S. 187 ff.
Zwei Quellen.\citecfs[S.~1]{autor_2012}[S.~2]{zeitschrift_2018}   % ¹ Vgl. Autor, …; Probe, ….
```

Chicago: Der Beleg steht nach dem Satzpunkt. Harvard und IEEE: vor dem Satzpunkt, nach einem
Leerzeichen: `Text \citecf[S.~187]{theisen_2021}.`

Kurze Fußnoten des ITM-Leitfadens (`citestyle=chicago-short`, ITM 6.2.1): Das Zeichen steht vor dem
Satzpunkt, wenn sich der Beleg auf den Satz bezieht.

```latex
Sinngemäß übernommen\citecf[S.~187]{theisen_2021}.         % ¹ Vgl. Theisen, 2021, S. 187.
% mit der Option yearparens (Beispiel aus ITM 6.2.1):         % ¹ Vgl. Theisen (2021), S. 187.
```

Internetquellen mit `onlinestyle=url` (Variante aus LF 2.6): dieselben Befehle, die URL ersetzt
Verfasser, Stichwort und Jahr.

```latex
Sinngemäß übernommen.\citecf{verein_oj}   % ¹ Vgl. https://example.org/faq, Zugriff am 15.01.2024.
```

## Längere Zitate

```latex
\begin{longquote}
\enquote{Langes wörtliches Zitat …}\citeq[S.~190]{theisen_2021}
\end{longquote}
```

## Abkürzungen

In `abbreviations.tex`: `\DeclareAcronym{ERP}{short = ERP, long = Enterprise Resource Planning}`.
Im Text `\ac{ERP}`: Beim ersten Mal steht „Enterprise Resource Planning (ERP)“, danach „ERP“.
Allgemein gebräuchliche Abkürzungen aus dem Duden (z. B., usw.) gehören nicht ins Verzeichnis
(LF 2.4).

## Abbildungen

```latex
\begin{figure}
  \caption{Titel der Abbildung}\label{fig:prozess}
  \includegraphics[width=\linewidth]{figures/prozess}
  \sourcecite[In Anlehnung an][S.~8]{zeitschrift_2018}   % oder: \source{Eigene Darstellung}
\end{figure}
```

Im Text darauf verweisen: `Abbildung~\ref{fig:prozess} zeigt …`. Nie am Anfang eines Abschnitts
(LF 2.3). Mit `guide=itm` steht `\caption` unter der Abbildung.

## Tabellen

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

## Tabelle über mehrere Seiten (longtable)

Eine `longtable` trägt ihre Beschriftung in der Tabelle. Ihre Quellenzeile setzt `\longtablesource`
anstelle des abschließenden `\hline`, und die letzte Zeile endet mit `\\*`: dann steht die Zeile nie allein
auf der nächsten Seite (mit `\source` nach `\end{longtable}` kann sie das). Eine Zeile, also kurz halten.

```latex
\begin{longtable}{ll}
  \caption{Anforderungen}\label{tab:anforderungen}\\
  \hline Merkmal & Wert \\ \hline \endhead
  Kosten & gering \\
  Aufwand & hoch \\*
  \longtablesource{Eigene Darstellung}
\end{longtable}
```

## Abbildungen und Tabellen im Querformat

Eine Abbildung oder Tabelle, die für die Seite zu breit ist, kommt auf eine eigene Seite im
Querformat: `landscapefigure` und `landscapetable` funktionieren wie `figure` und `table`, mit
Beschriftung, Label und Quellenzeile, und die Verzeichnisse führen sie. Der Inhalt ist so breit wie
die Texthöhe der Seite (`\linewidth`).

```latex
\begin{landscapefigure}
  \caption{Gesamtprozess}\label{fig:gesamtprozess}
  \includegraphics[width=\linewidth]{figures/gesamtprozess}
  \source{Eigene Darstellung}
\end{landscapefigure}
```

Die Seite folgt auf die Seite, auf der der Text weiterläuft; sie steht nicht an der Stelle im
Quelltext. Das PDF zeigt sie quer, im Druck liegt ihre Oberkante am Bund, und die Seitenzahl steht
aufrecht oben wie auf jeder Seite. Kein `pdflscape`, `\rotatebox` oder `\newpage` im Dokument.

## Urteile, Gesetze und sonstige Quellen

LF 2.7: Urteile kommen ins Rechtsprechungsverzeichnis, Gesetze, Normen, Interviews und Archivalien
ins Quellenverzeichnis. Ein Gesetz wird im Text zitiert, nicht in der Fußnote.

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

`keywords = {source}` verschiebt einen Eintrag ins Quellenverzeichnis, `keywords = {literature}`
hält ihn im Literaturverzeichnis. IEEE und `guide=itm`: ein Verzeichnis (`guide=itm, legalsources=separate`:
eigene Verzeichnisse für Urteile und Gesetze, ITM 6.3). Urteile und Gesetze für die ganze Arbeit im
Literaturverzeichnis: `legalsources=bibliography` in `\documentclass`.

Jedes Verzeichnis nach dem Text beginnt auf einer neuen Seite. `backmatter=continuous` in
`\documentclass` lässt die Verzeichnisse nach dem Literaturverzeichnis (Rechtsprechung, Gesetze,
Quellen, KI-Hilfsmittel) direkt unter dem Verzeichnis davor weiterlaufen; Literaturverzeichnis,
Anhang und Erklärung beginnen weiter auf einer neuen Seite.

## Formeln

LF 2.5: vom Text abgesetzt, 1 cm eingerückt (mit `guide=itm` zentriert, ITM 5.8), nummeriert, beschriftet „Formel 1: …“ mit Quelle.
Eine Umformung behält die Nummer und bekommt einen Buchstaben, „(1a)“. Keine Leerzeile vor oder
nach einer Formel. Die Formel endet mit einem Punkt; Gleichheitszeichen mit `&=` untereinander.

```latex
\begin{formula}{Kapitalwert einer Investition}\label{f:kapitalwert}
  \begin{align}
    C_0 &= \sum_{t=1}^{n} \frac{Z_t}{(1+i)^t} - A_0 \label{eq:kapitalwert}\\
        &= \sum_{t=0}^{n} \frac{Z_t}{(1+i)^t}. \label{eq:kapitalwert-a}
  \end{align}
  \sourcecite[In Anlehnung an][S.~440]{mustermann_2019}
\end{formula}
```

`Formel~\ref{f:kapitalwert}` ergibt „Formel 1“, `\eqref{eq:kapitalwert-a}` „(1a)“. Jede
abgesetzte Formel steht in einem `formula`-Block, auch eine einzelne Gleichung (LF 2.5);
`scripts/check-thesis.sh` meldet `equation`, `align` oder `\[` außerhalb davon (mit `guide=itm` nur als
Hinweis: ITM 5.8 erlaubt Gleichungen ohne Beschriftung). Symbole für das
Formel- und Symbolverzeichnis stehen in `symbols.tex`:

```latex
\addsymbol{$C_0$}{Kapitalwert}
```

## Algorithmen, Quelltexte, Glossar (ITM)

ITM 5.9 und 5.1; die Verzeichnisse erscheinen nur bei Verwendung.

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

`\end{lstlisting}` an den Zeilenanfang schreiben, sonst werden die Leerzeichen davor eine leere
nummerierte Zeile. Glossarbegriffe stehen in `glossary.tex`:

```latex
\addglossaryterm{Cloud-Computing}{Bereitstellung von Rechenleistung über das Internet.}
\addglossaryterm{Änderungsmanagement}{…}  % sortiert wie im Wörterbuch, Ä wie A, ß wie ss
\addglossaryterm[Zwei]{2-Faktor-Authentisierung}{…}  % eigener Sortierschlüssel in Klammern
```

## KI-Hilfsmittel

```latex
Unverändert übernommen.\aicite{ChatGPT, Version 3.5, Zugriff am 01.11.2023}
Überarbeitet.\aicitecf{DeepL Write, Zugriff am 01.11.2023}
```

In der Präambel (`thesis.tex`) für das KI-Hilfsmittelverzeichnis: `\aitool{ChatGPT, Version 3.5}`.

## Anhang

In der Präambel: `\addappendix{Fragebogen}{appendix/fragebogen}` ergibt „Anhang I: Fragebogen“. Die Teile laufen fortlaufend; `appendixbreak` in `\documentclass` lässt jeden Teil
auf einer neuen Seite beginnen.

Ein Teil als eigenes PDF (Fragebogen, Interviewtranskript zum getrennten Hochladen):

```
latexmk -jobname=anhang-II -usepretex='\def\fomappendixonly{II}' thesis.tex
```

Das PDF enthält nur diesen Teil („Anhang II: …“), ohne Titelblatt, Inhaltsverzeichnis, Text und Literaturverzeichnis;
die Seiten zählen ab 1. `-jobname` lässt die Dateien der ganzen Arbeit unberührt. Der Teil wird mit Ziffer (`II`)
oder Zahl (`2`) benannt; ein unbekannter Teil bricht mit einem Fehler ab. `\mainmatter` und `\makebackmatter` müssen
in der Hauptdatei stehen, wie in `thesis.tex`.

<br /><br />
<p align="right"><img src="../docs/logo.png" alt="FOM-LaTeX" width="60" height="60"></p>
