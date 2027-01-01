<p align="center"><img src="../docs/logo.png" alt="FOM-LaTeX" width="250" height="250"></p>

<h1 align="center">FOM-LaTeX</h1>

<p align="center"><a href="../README.md">English</a> · <b>Deutsch</b></p>

<p align="right"><a href="../LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue" alt="Lizenz: MIT"></a></p>

Inoffizielle LaTeX-Vorlage für Seminararbeiten, Exposés sowie Bachelor- und Master-Thesen an der FOM
Hochschule für Oekonomie & Management, und für andere Prüfungsleistungen eines Moduls: Hausarbeiten,
Gruppenarbeiten, Selbstreflexionen, Transferaufgaben. **Das ist keine offizielle Vorlage der FOM Hochschule**; sie
ist nicht von ihr freigegeben, und das FOM-Logo auf dem Titelblatt ist eine Marke der FOM
Hochschule ([Hinweise](../NOTICE.md)). Die eigene Arbeit zeigt das Logo allein; der Vermerk
„LaTeX-Vorlage inoffiziell“ darunter steht nur in den Beispiel-PDFs der Releases.

Sie setzt den *Leitfaden zur formalen Gestaltung von Seminar- und Abschlussarbeiten* (Januar 2024,
„LF“) und die Formatvorlagen der Word-Datei *Formatvorlage Seminararbeiten* aus dem Modul
„Wissenschaftliches Arbeiten“ um. Mit `guide=itm` folgt sie dem *Leitfaden zur Gestaltung
wissenschaftlicher Arbeiten* der Dekanate IT-Management (Wirtschaftsinformatik) und
Ingenieurwesen (Version 1.4, März 2024, „ITM“). Die Vorlage setzt ein eigenes Titelblatt. Das
Titelblatt einer Abschlussarbeit stellt die FOM im Online-Campus bereit (LF 2.1); als inoffizielle
Vorlage kann sie nicht zusagen, dass die FOM eine LaTeX-Fassung oder ihr Titelblatt annimmt: im
Zweifel die Betreuung fragen. Verlangt die Betreuung das Titelblatt aus dem Online-Campus, das PDF
neben `thesis.tex` legen und `\titlepagepdf{titelblatt.pdf}` in `metadata.tex` schreiben, dann
ersetzt es das von der Vorlage gesetzte Titelblatt.

## Schnellstart ohne Installation (Overleaf)

1. **[Vorlage herunterladen (ZIP)](https://github.com/Ollornog/FOM-LaTeX/releases/latest/download/fom-latex.zip)**, nicht entpacken.
2. **[Overleaf öffnen](https://www.overleaf.com/project)** und anmelden (ein kostenloses Konto reicht).
3. **New Project** → **Upload Project** → `fom-latex.zip` wählen.
4. **Menu** → **Compiler**: **LuaLaTeX**. Hauptdokument: `thesis.tex` (Thesis), `seminar.tex`
   (Seminararbeit), `expose.tex` (Exposé) oder `group.tex` (Gruppenarbeit).
5. **Recompile**. Angaben in `metadata.tex` eintragen (Seminararbeit, Exposé und Gruppenarbeit: oben
   in `seminar.tex`, `expose.tex` bzw. `group.tex`) und in `chapters/` (`seminar/`, `expose/`,
   `group/`) schreiben.
6. Literatur: die Zotero-Bibliothek als `references.bib` exportieren ([Zotero-Anleitung](zotero.de.md)).

Das kostenlose Overleaf-Konto bricht nach einer Zeitgrenze ab; für eine lange Thesis braucht es
eine Lizenz oder den eigenen Rechner.

## Auf dem eigenen Rechner

1. TeX Live (Linux), MacTeX (macOS) oder MiKTeX (Windows) installieren, dazu einen Editor wie
   TeXstudio.
2. [ZIP herunterladen](https://github.com/Ollornog/FOM-LaTeX/releases/latest/download/fom-latex.zip) und entpacken.
3. In TeXstudio: **Optionen** → **TeXstudio konfigurieren** → **Erzeugen**: Compiler **LuaLaTeX**,
   Literaturverzeichnis **Biber**. Oder auf der Kommandozeile: `latexmk thesis.tex`. Die
   `latexmkrc` der Vorlage erlaubt bis zu 8 LuaLaTeX-Läufe statt der 5 von latexmk: Eine lange
   Arbeit braucht schon 5, wenn Inhaltsverzeichnis, Verzeichnisse und die Seiten der Abkürzungen
   nacheinander zur Ruhe kommen.
4. `scripts/check-thesis.sh thesis.tex` prüft die Regeln des Leitfadens (Linux, macOS mit seiner eigenen
   bash 3.2, Git Bash).

Schritt für Schritt je Betriebssystem, meist ohne Administratorrechte, mit VS Code als zweitem
Editor, der Schrift, Zotero und den typischen Fehlern: [Anleitung zur lokalen Installation](local-install.de.md).

## Lokale Installation mit einem KI-Assistenten

KI-Werkzeuge, die auf deinem Rechner Befehle ausführen können (Claude Code, Codex, Cursor, GitHub
Copilot im Agent-Modus und andere), können die Installation mit dir erledigen. Das ZIP entpacken,
das Werkzeug in diesem Ordner öffnen und einfügen:

```text
Lies docs/local-install.md und richte das für mein System ein. Frag vor jedem Installationsschritt,
vermeide Administratorrechte, wo es geht, und baue zum Schluss thesis.tex als Probe.
```

Ein Chat im Browser kann nichts installieren; dort führt derselbe Prompt Schritt für Schritt durch
die Anleitung. Für das Schreiben mit so einem Werkzeug enthält das ZIP `AGENTS.md` (von den meisten
Werkzeugen von selbst gelesen; `CLAUDE.md` verweist darauf): es erklärt den Ordner, das Bauen, die
Optionen und die Regeln zum Zitieren und verbietet dem Werkzeug, das Layout der Klasse zu ändern
oder Quellen zu erfinden. Die Verantwortung für den Text bleibt bei dir: die Regeln der FOM zur
KI-Nutzung beachten und jedes KI-Werkzeug aufführen (`\aitool`, LF 1.6, 2.9).

## Optionen

```latex
\documentclass[type=bachelor, citestyle=chicago, guide=general]{fom-latex}
```

| Option | Werte | Wirkung |
|---|---|---|
| `type` | `seminar`, `bachelor` (Vorgabe), `master`, `expose` | Art der Arbeit und Grad oder Modul auf dem Titelblatt, Bezeichnung der Betreuung, Umfangsprüfung |
| `citestyle` | `chicago` (Vorgabe), `chicago-short`, `harvard`, `ieee` | Zitierweise (LF 3.2; kurze Fußnoten ohne Stichwort: ITM 6.2.1; IEEE: ITM 6.2) |
| `guide` | `general` (Vorgabe), `itm` | Leitfaden der Dekanate IT-Management und Ingenieurwesen |
| `ibid` | – | „Ebd.“ bei wiederholter Quelle in den Fußnoten (LF 3.2) |
| `language` | `german` (Vorgabe), `english` | englische Überschriften, Titelseiten und Zitierwörter für eine Arbeit auf Englisch (nach Absprache mit der Betreuung) |
| `onlinestyle` | `full` (Vorgabe), `url` | Internetquellen nur mit URL und Zugriffsdatum, die Variante aus LF 2.6 (nicht bei IEEE) |
| `legalsources` | `separate` (Vorgabe), `bibliography` | Urteile und Gesetze in eigenen Verzeichnissen (LF 2.7) oder im Literaturverzeichnis; mit `guide=itm` ein Verzeichnis, außer `separate` ist gesetzt (ITM 6.3) |
| `backmatter` | `newpage` (Vorgabe), `continuous` | die Verzeichnisse nach dem Text je auf einer neuen Seite, oder mit `continuous` Rechtsprechungs-, Gesetzes-, Quellen- und KI-Hilfsmittelverzeichnis direkt unter dem Verzeichnis davor; das erste Verzeichnis nach dem Text, der Anhang und die Erklärung beginnen weiter auf einer neuen Seite ([ADR-16](../backlog/ADR-16-lists-after-the-text-on-the-same-page.md)) |
| `font` | `times` (Vorgabe), `arial`, `calibri`, `sourcesans` | eine Schrift für die ganze Arbeit, der Schriftgrad angepasst, wie die Leitfäden es verlangen (LF 1.2 (2), ITM 5.2.2): Times New Roman 12 pt, Fußnoten 10 pt; Arial 11,5 pt (`guide=itm`: 11 pt), Fußnoten 9,5 pt; Calibri 12 pt, Fußnoten 10 pt; Source Sans 3 11,5 pt, Fußnoten 10 pt. Ist die Schrift nicht installiert, ihr freier Zwilling aus TeX Live (Tinos, Arimo, Carlito; Source Sans 3 ist selbst frei); Formeln mit den serifenlosen Schriften in Fira Math ([ADR-17](../backlog/ADR-17-font-presets.md)) |
| `appendixbreak` | – | jeder Anhangteil (`\addappendix`) beginnt auf einer neuen Seite; Vorgabe: die Teile laufen fortlaufend |
| `yearparens` | – | mit `chicago-short`: „Vgl. Theisen (2021), S. 187.“ wie im Beispiel von ITM 6.2.1 |
| `unofficial` | – | der Vermerk „LaTeX-Vorlage inoffiziell“ unter dem Logo; für die Beispiel-PDFs der Vorlage, nicht für eine Arbeit (das Release setzt ihn mit `latexmk -usepretex='\PassOptionsToClass{unofficial}{fom-latex}'`) |

**Exposé** (`type=expose`, Modul „Exposé“, ca. 1.500 Wörter): Titelblatt „Exposé zur
Bachelor-Thesis als Prüfungsleistung im Rahmen des Moduls …“ (für eine Master-Thesis
`\thesiskind{Exposé zur Master-Thesis}` und `\degree{…}`), danach Inhalts- und
Tabellenverzeichnis. `expose.tex` gibt die Gliederung des Moduls vor: 1 Problemstellung,
Forschungsfrage und Zielsetzung, 2 Theoretischer Hintergrund und Forschungsstand, 3 Methodisches
Vorgehen, 4 Vorläufige Gliederung, 5 Zeitplan (als Tabelle), danach Literaturverzeichnis,
Internetquellen, KI-Hilfsmittelverzeichnis und Eigenständigkeitserklärung als nummerierte Kapitel
6–9 ([ADR-11](../backlog/ADR-11-expose.md)). Mit `\wordtarget{1500}` prüft
`scripts/check-thesis.sh` die Wörter gegen den Bereich von ±15 % (der Puffer von `type=expose`).

**Ein Titelblatt für jede Arbeit** ([ADR-19](../backlog/ADR-19-one-title-page-for-all-kinds-of-work.md)):
Seminararbeiten, Hausarbeiten, Gruppenarbeiten und Selbstreflexionen bekommen das Titelblatt der
Thesis (LF Anhang 4, ITM Anhang I). Wo die Thesis ihren Grad nennt („zur Erlangung des Grades eines
…“), nennt eine Arbeit mit `\module{…}` das Modul („im Modul …“); bei `type=seminar` steht in der
Tabelle unten „Betreuer/-in“ statt „Erstgutachter/-in“, dazu die Zeilen `\semester{…}` und mit
`\wordsontitle` „Anzahl Wörter 3.912 (Vorgabe 4.000)“. `\thesiskind{Hausarbeit}` setzt die Art der
Arbeit. Jedes leere Feld lässt seine Zeile weg.

**Gruppenarbeiten**: `group.tex` ist eine Selbstreflexion von sechs Personen, ein Kapitel je Person in
einer eigenen Datei, eine Eigenständigkeitserklärung im Plural mit einer Unterschriftszeile je Person.
Jede Person ist ein `\addauthor`; bis zu **sechs** Personen passen auf das Titelblatt, zweispaltig
unter „von“ (Name, darunter die Matrikelnummer; eine ungerade letzte mittig). Eine siebte bricht den
Bau mit einer Fehlermeldung ab.

```latex
\addauthor[studentid=100002, signature=unterschrift-b]{Bea Beispiel}
```

Jeder Schlüssel ist freiwillig; `\author` und `\studentid` bleiben die erste Person. Die
PDF-Metadaten nennen alle. Weitere Felder: `\subtitle{…}` (eigene Zeile), `\supervisor[Dozent/-in]{…}`
(eine andere Bezeichnung). Adresse und E-Mail stehen nicht auf dem Titelblatt (ITM 5.1, Fußnote 11).
Keiner der Leitfäden regelt Gruppenarbeiten; der Plural der Erklärung ist der Wortlaut der Leitfäden
in der ersten Person Plural, und gibt der Prüfungsausschuss einen eigenen Wortlaut vor (ITM 7.2),
gilt dieser.

**Umfang in Wörtern**: `\wordtarget[tolerance=10, margin=2]{4000}` setzt den Umfang, den das Modul
verlangt (LF 1.2 (10a): „z. B. 4.000 Worte“), als Spanne Vorgabe ± Puffer in Prozent, hier 3.600 bis
4.400 Wörter. `scripts/check-thesis.sh` zeigt ✅ innerhalb der Spanne, ⚠️ näher als `margin` Prozent
der Vorgabe an einem Rand (Vorgabe 2 %) und ❌ darunter oder darüber (Exit-Code 1); der Bau warnt
oberhalb der Spanne. Keiner der Leitfäden nennt einen Puffer, die Vorgabe ist daher 0 (beim Exposé
15): den der Modulbeschreibung eintragen; das LF verlangt, den genauen Umfang mit der Erstgutachterin
oder dem Erstgutachter abzusprechen, nach ITM 7.1 gehen die Vorgaben der Prüfenden vor.

Bis 0.4.0 wählte die Option `titlepage=guide|exam|header` zwischen drei Layouts, und `\addauthor`
nahm `address` und `email`; seit 0.5.0 brechen sie mit einer Fehlermeldung ab, die sagt, was
stattdessen zu tun ist.

`guide=itm` ändert: Abbildungsbeschriftungen zentriert (`\caption` unter die Abbildung schreiben),
Sperrvermerk direkt nach dem Titelblatt ohne Seitenzahl, Nachspann in der Reihenfolge
Literaturverzeichnis, KI-Verzeichnis, Anhang, Eigenständigkeitserklärung zuletzt ohne Seitenzahl.

Wahlteile des ITM-Leitfadens (ITM 2.1, 5.1, 5.9), jeweils mit Verzeichnis nur bei Verwendung:
Algorithmen (`\begin{algorithm}` mit `\caption` und einem `lstlisting` im Stil `pseudocode`),
Quelltexte (`\begin{lstlisting}[language=Java, caption={…}]`) und ein Glossar
(`\addglossaryterm{Begriff}{Erklärung}` in `glossary.tex`). `\IfGuideITM{…}{…}` bindet sie nur mit
`guide=itm` ein, wie `thesis.tex` zeigt ([ADR-8](../backlog/ADR-8-itm-lists-packages.md)).

**Englisch** (`language=english`, für eine Arbeit auf Englisch nach Absprache mit der Betreuung):
Titelseiten, Verzeichnisnamen, Beschriftungen und Zitierwörter auf Englisch, „FOM University of
Applied Sciences for Economics and Management“, „Bibliography“, „Figure 1: …“, „Source: …“, „Cf.
Theisen, M. R., …“, „n. d.“; Silbentrennung und Anführungszeichen folgen. Die Seite als `[p.~12]`
schreiben. Der Sperrvermerk ist die „Confidentiality Clause“, die beide Leitfäden für englische
Arbeiten vorgeben (LF 1.3, ITM 7.2). Die Eigenständigkeitserklärung bleibt deutsch: Der Leitfaden
bietet ihre Vorlage nur auf Deutsch an (LF 2.10), den verbindlichen Wortlaut gibt der
Prüfungsausschuss vor (ITM 7.2), und die FOM veröffentlicht keinen englischen; bestätigt wird sie
ohnehin im Online-Campus. `scripts/check-thesis.sh` meldet auf Englisch
([ADR-12](../backlog/ADR-12-english-variant.md), [ADR-14](../backlog/ADR-14-english-clause-german-declaration.md)).

## Zitieren

Die Befehle sind in jeder Zitierweise gleich:

| Befehl | Chicago (Fußnote) | Harvard | IEEE |
|---|---|---|---|
| `\citecf[S.~438]{key}` | ¹ Vgl. Mayer, D., Finanzinvestitionen, 2019, S. 438. | (vgl. Mayer, 2019, S. 438) | [vgl. 1, S. 438] |
| `\citeq[S.~438]{key}` | ¹ Mayer, D., Finanzinvestitionen, 2019, S. 438. | (Mayer, 2019, S. 438) | [1, S. 438] |
| `\citesee[S.~438]{key}` | ¹ S. dazu Mayer, D., … | (s. dazu Mayer, …) | [s. dazu 1, S. 438] |
| `\citecfs[S.~1]{a}[S.~2]{b}` | ¹ Vgl. A, …; B, …. | (vgl. A, …; B, …) | vgl. [1, S. 1], [2, S. 2] |
| `\sourcecite[In Anlehnung an][S.~8]{key}` | Quelle: In Anlehnung an Mayer, D., …, S. 8 | … | … |
| `\aicite{ChatGPT, Version 3.5, Zugriff am 01.11.2023}` | Fußnote | in Klammern | in Klammern |
| `\citecf{bverfg_1979}` (Urteil) | ¹ Vgl. BVerfG, Beschl. v. 01.03.1979, 1 BvR 532/77, BVerfGE 50, 290–381. | (vgl. BVerfG, Beschl. v. 01.03.1979, 1 BvR 532/77) | [vgl. 1] |
| `\citecf[S.~300]{bverfg_1979}` (Urteil, Seite) | ¹ Vgl. BVerfG, …, BVerfGE 50, 290 (300) = DB 32 (1979), S. 593–605. | (vgl. BVerfG, …, S. 300) | [vgl. 1, S. 300] |
| `\citelaw[§~16]{urhg}` (Gesetz, im Text) | § 16 UrhG | § 16 UrhG | § 16 UrhG |

Bei Chicago steht der Beleg nach dem Satzpunkt (`Text.\citecf{key}`), bei Harvard und IEEE davor
(`Text \citecf{key}.`). Seitenangaben: `S.~45\psq` ergibt „S. 45 f.“, `S.~45\psqq` „S. 45 ff.“.
Mehr im [Spickzettel](CHEATSHEET.de.md).

**Kurze Fußnoten (ITM):** `citestyle=chicago-short` belegt in der Fußnote mit Verfasser, Jahr und
Seite, wie es der Leitfaden der Dekanate IT-Management und Ingenieurwesen beschreibt (ITM 6.2.1):
„¹ Vgl. Mustermann/Zweitautor, 2019, S. 438.“ Namen stehen mit Schrägstrich, ab vier Verfassenden
„Beispiel et al.“; das Literaturverzeichnis kommt ohne Stichwort aus, „Mustermann, Daniel (2019): …“.
Nach ITM steht das Fußnotenzeichen vor dem Satzpunkt, wenn sich der Beleg auf den Satz bezieht
(ITM 6.2): `Text\citecf[S.~438]{key}.` ([ADR-10](../backlog/ADR-10-chicago-short.md))

**Urteile, Gesetze und sonstige Quellen (LF 2.7):** Einträge vom Typ `@jurisdiction` kommen in
ein Rechtsprechungsverzeichnis, Gesetze (`@legislation`), Normen (`@standard`), Patente,
Interviews, Archivalien und Unternehmensunterlagen (`@misc`) in ein Quellenverzeichnis, beide nach
dem Literaturverzeichnis. `keywords = {source}` oder `keywords = {literature}` verschiebt einen
Eintrag. IEEE und `guide=itm` behalten ein Verzeichnis
([ADR-7](../backlog/ADR-7-legal-and-other-sources.md)); mit `guide=itm` gibt `legalsources=separate`
einer rechtswissenschaftlichen Arbeit ein eigenes Rechtsprechungs- und Gesetzesverzeichnis, wie
ITM 6.3 es erlaubt. Beispiele in `references.bib`. Will die
Betreuung Urteile und Gesetze im Literaturverzeichnis sehen, setzt `legalsources=bibliography` sie
dorthin, sortiert nach Gericht oder Titel; die übrigen Quellen bleiben im Quellenverzeichnis
([ADR-13](../backlog/ADR-13-legal-sources-in-the-bibliography.md)).

**Internetquellen nur mit URL (LF 2.6):** Der Leitfaden erlaubt eine Variante, die eine
Internetquelle nur mit Adresse und Zugriffsdatum nennt. `onlinestyle=url` setzt sie in jedem Beleg
und im Verzeichnis: „¹ Vgl. https://example.org/faq, Zugriff am 15.01.2024.“ (Harvard: „(vgl.
https://…, Zugriff am …)“), unter „Internetquellen“ „https://example.org/faq, Zugriff am
15.01.2024“ ohne Schlusspunkt, sortiert nach der Adresse ohne „https://“ und „www.“ (LF Anhang 12).
Ein solcher Eintrag braucht kein Stichwort. Vorgabe ist der volle Eintrag; IEEE behält sein eigenes
Format.

**Stichwort:** Die Chicago-Zitierweise der FOM nennt je Quelle ein Stichwort aus ein bis zwei
Wörtern. Die Vorlage nimmt es aus dem Feld `shorttitle`, in Zotero das Feld **Kurztitel**. Fehlt
es, steht der volle Titel da, und `scripts/check-thesis.sh` meldet es.

## Zotero

Mit dem Zotero-Add-on Better BibTeX und automatischem Export nach `references.bib`:
[Zotero-Anleitung](zotero.de.md). Für Word-Dokumente gibt es einen CSL-Stil der FOM-Zitierweise
von dritter Seite, [FinnRiedel/fom-chigaco-citation](https://github.com/FinnRiedel/fom-chigaco-citation)
(GPL-3.0, nicht Teil dieser Vorlage).

## Was umgesetzt ist

| Vorgabe | Quelle | Umsetzung |
|---|---|---|
| A4, Ränder oben 4, unten 2, links 4, rechts 2 cm | LF 1.2 (9), Word | `geometry` |
| Times New Roman 12 pt, 1,5-zeilig, Blocksatz, 6 pt nach dem Absatz, Silbentrennung | LF 1.2 (2a), (3), (5), Word | Tinos, wenn Times New Roman fehlt |
| Eine andere Schrift durchgängig, ihr Schriftgrad an etwa den Text einer Times-Seite angepasst (etwa 2.200 Zeichen); 1,5 Zeilen aus den Maßen der Schrift wie in Word | LF 1.2 (2a), (2c), ITM 5.2.2, ADR-17 | `font=arial`, `calibri`, `sourcesans` |
| Überschriften 12 pt fett, nummeriert „1“, „1.1“, Nummer hängend 1,5 cm, 12 pt davor, 6 pt danach | LF 1.2 (2b), (8), Word | Klasse |
| Fußnoten 10 pt, einzeilig, durch Strich getrennt, linksbündig, fortlaufend nummeriert | LF 1.2 (2c), (6), (7) | Klasse |
| Seitenzahl oben mittig; Titelblatt I ohne Zahl, Vorspann römisch, Text arabisch ab 1 | LF 1.2 (10), Word | Klasse |
| Seitenzahl und erste Textzeile 11,34 bp unter dem Rand ihres Bereichs, Füllpunkte ohne Lücke, wie Word sie setzt | LF Anhang 12, Muster-Seminararbeit, ADR-9 | Klasse |
| Reihenfolge: Titelblatt, Inhalts-, Abbildungs-, Tabellen-, Abkürzungsverzeichnis, (Formel- und Symbolverzeichnis), (Sperrvermerk), Text, Anhang, Literaturverzeichnis, (Rechtsprechungsverzeichnis), (Quellenverzeichnis), KI-Hilfsmittel | LF 1.1 | `\makefrontmatter`, `\makebackmatter` |
| Beschriftung fett über Abbildungen und Tabellen, „Abbildung 1: …“, Quellenzeile darunter | LF 2.3, Word | `\source`, `\sourcecite` |
| Breite Abbildungen und Tabellen auf einer eigenen Seite im Querformat: im PDF quer angezeigt, Oberkante am Bund, Seitenzahl aufrecht oben; der Text läuft davor weiter | LF 1.2 (9), (10), B-7 | `landscapefigure`, `landscapetable` |
| Formeln mit doppeltem Zeilenabstand abgesetzt, 1 cm eingerückt (`guide=itm`: zentriert, ITM 5.8), nummeriert „(1)“, „(1a)“, Beschriftung „Formel 1: …“ mit Quelle; Formel- und Symbolverzeichnis | LF 2.5, ADR-6 | `formula`, `\addsymbol` |
| Literaturverzeichnis: Namen kursiv, „(Stichwort, Jahr):“, hängender Einzug 1 cm, ohne Schlusspunkt, Internetquellen gesondert; erster Eintrag 26,7 bp unter der Überschrift, 46,5 bp beim neuen Anfangsbuchstaben; URLs „https://…“ ohne „<>“ in eigener Zeile in der Textschrift, umbrochen nach „/“, „.“, „-“ oder „_“, nie innerhalb von „https://“; „(Datum) [Zugriff …]“ nie getrennt | LF 2.6, Anhang 12, ADR-9, ADR-15, B-6, B-10, B-11 | `fom-cite-*.def` |
| Urteile im Rechtsprechungsverzeichnis, Gesetze, Normen, Interviews, Archivalien im Quellenverzeichnis; Gesetze im Text zitiert | LF 2.7, ADR-7 | `@jurisdiction`, `@legislation`, `\citelaw` |
| Anhangteile „Anhang I: …“ | LF 2.8 | `\addappendix` |
| KI-Hilfsmittelverzeichnis, KI-Belege | LF 1.6, 2.9 | `\aitool`, `\aicite` |
| Eigenständigkeitserklärung (freiwillig, wird im Online-Campus bestätigt) | LF 2.10, Anhang 8 | `\makedeclaration` |
| Sperrvermerk | LF 1.3, ITM 7.2 | `\confidential` |
| Algorithmen „Algorithmus 1: …“ mit nummerierten Zeilen, Quelltexte „Quelltext 1: …“ in fester Zeichenbreite, ihre Verzeichnisse nach dem Tabellenverzeichnis; Glossar nach dem Anhang, sortiert wie im Wörterbuch (Ä wie A) | ITM 2.1, 5.1, 5.9, ADR-8 | `algorithm`, `lstlisting`, `\addglossaryterm` |
| Ein Titelblatt für jede Arbeit: das der Thesis, eine Seminar- oder Gruppenarbeit mit ihrem Modul, „Betreuer/-in“, Semester und Wortzahl in der Tabelle; jedes leere Feld lässt seine Zeile weg | LF 2.1, Anhang 4, ITM 5.1, Anhang I, ADR-19 | `\maketitlepage`, `\module`, `\semester`, `\wordsontitle` |
| Umfang: Seminararbeit z. B. 4.000 Wörter, Bachelor 40–60, Master 60–80 Seiten; die Wörter als Spanne Vorgabe ± Puffer, eine Warnung nah an ihren Rändern | LF 1.2 (10), ITM 7.1, ADR-19 | `\wordtarget[tolerance=…, margin=…]`, `scripts/check-thesis.sh` |
| Exposé: Titelblatt, Gliederung des Moduls, Zeitplan, Nachspann als nummerierte Kapitel; ca. 1.500 Wörter (±15 %) | Modul „Exposé“, ADR-11 | `type=expose`, `expose.tex` |
| Gruppenarbeiten: bis zu sechs Personen zweispaltig auf dem Titelblatt, Erklärung im Plural mit einer Unterschriftszeile je Person | LF 2.1, ITM 5.1, ADR-18, ADR-19 | `\addauthor`, `group.tex` |

`scripts/check-thesis.sh` meldet außerdem: fehlende Stichwörter, eine Überschrift direkt vor einer
Unterüberschrift, eine Abbildung oder Tabelle am Anfang eines Abschnitts, einen einzelnen
Unterpunkt (3.2.1 ohne 3.2.2), eine Abbildung, Tabelle oder beschriftete Formel ohne Quellenzeile, eine abgesetzte Formel außerhalb
der Umgebung `formula` (ohne Beschriftung und Quelle), KI-Belege ohne
Eintrag im KI-Hilfsmittelverzeichnis.

## Offene Punkte

Wo die Leitfäden einen Wert offenlassen oder sich widersprechen, entscheidet die Vorlage und sagt
es:

- Literaturverzeichnis: 6 pt zwischen den Einträgen und eine Leerzeile mehr beim Wechsel des
  Anfangsbuchstabens (LF 2.6 nennt einfachen Abstand und zeigt größere Lücken beim neuen
  Buchstaben; die Abstände sind in LF Anhang 12 gemessen).
- Abgleich mit Word (Muster-Seminararbeit, LF Anhang 12, [ADR-9](../backlog/ADR-9-comparison-with-word.md)):
  Die übrigen Abweichungen liegen unter 0,5 mm (die letzte Fußnotenzeile steht 1,4 bp tiefer). Word zählt die Fußnoten in der Wortzahl standardmäßig mit; die Vorlage zählt nur den
  Text (LF 1.2 (10)), ihre Zahl ist deshalb kleiner. Die Muster-Seminararbeit führt Internetquellen
  nur mit der URL auf, eine Variante, die LF 2.6 zulässt; die Vorlage setzt den vollen Eintrag,
  `onlinestyle=url` die Variante.
- Literaturverzeichnis im Flattersatz (lange URLs); der Text steht im Blocksatz.
- Schriftgrad einer anderen Schrift: LF 1.2 (2a) nennt Arial 11,5 pt, ITM 5.2.2 Arial 11 pt;
  `font=arial` nimmt den Wert des gewählten Leitfadens. ITM 5.2.2 verlangt etwa 37 Zeilen mit je
  60 Zeichen, 2.200 Zeichen pro Seite; auf der Seite beider Leitfäden ergibt Times New Roman 12 pt
  etwa 31 Zeilen mit 85 Zeichen, also etwa dieselben 2.200 Zeichen. Calibri und Source Sans 3
  bekommen den gegen Times New Roman 12 pt gemessenen Grad
  ([ADR-17](../backlog/ADR-17-font-presets.md)); die Zeilen in 14 und 16 pt auf dem Titelblatt
  behalten ihre Größe.
- Formeln in TeX Gyre Termes Math, einer Times-ähnlichen Schrift; mit den serifenlosen Schriften in
  Fira Math.
- Glossar (ITM): ITM 2.1 stellt es hinter den Anhang, ITM 5.1 nennt es auch bei den Verzeichnissen
  des Vorspanns; die Vorlage folgt 2.1 ([ADR-8](../backlog/ADR-8-itm-lists-packages.md)).
- „2facher Zeilenabstand“ bei Formeln (LF 2.5): 27,6 bp zwischen den Zeilen einer Formel und
  33,6 bp zum Text davor und danach, gemessen an den Beispielen des Leitfadens
  ([ADR-6](../backlog/ADR-6-formula-spacing.md)); die Beschriftung einer Formel 32,7 bp unter der
  Textzeile davor, wie Word das Beispiel des Leitfadens setzt ([ADR-9](../backlog/ADR-9-comparison-with-word.md));
  eine Beschriftung über einer Abbildung oder Tabelle ebenso.

## Entwicklung

```bash
git config core.hooksPath .githooks
./scripts/check.sh        # Bau, Layout, Zitate, Prüfskript, Hygiene
```

Voraussetzungen: TeX Live 2026 (LuaLaTeX, biber, latexmk), Python 3, poppler-utils, BusyBox. Siehe
[CONTRIBUTING.de.md](CONTRIBUTING.de.md); jeder Layoutwert nennt im Kommentar der Klasse seine
Quelle. Geplantes: [Backlog](../backlog/README.md).

## Lizenz

[MIT](../LICENSE). Die biblatex-Einstellungen sind aus andygrunwald/FOM-LaTeX-Template (MIT)
übernommen und angepasst; das FOM-Logo ist eine Marke der FOM Hochschule und fällt nicht unter die
MIT-Lizenz. Einzelheiten: [NOTICE.md](../NOTICE.md).
