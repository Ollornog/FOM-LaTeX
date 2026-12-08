# Mitwirken

<a href="../CONTRIBUTING.md">English</a> · <b>Deutsch</b>
<br /><br />

Danke für die Zeit. Korrekturen sind willkommen, besonders wenn sich die Leitfäden der FOM oder
die Word-Formatvorlage des Moduls „Wissenschaftliches Arbeiten“ ändern.

## Grundregeln

1. **Jeder Layoutwert hat eine Quelle.** Sie steht im Kommentar der Klasse: Abschnitt des
   Leitfadens vom Januar 2024 („LF 1.2“), des Leitfadens der Dekanate IT-Management und
   Ingenieurwesen („ITM 5.7“) oder Formatvorlage der Word-Datei („Word“).
   Ein Wert ohne Quelle ist geraten.
2. **Tests gehören zur Änderung.** Wer Layout oder Prüfungen ändert, ändert im selben Commit einen
   Test. Doku und `CHANGELOG.md` gehen mit.
3. **Die Suite ist wiederholbar.** `./scripts/check.sh` zweimal laufen lassen, beide Läufe grün.
4. **Keine personenbezogenen Daten, keine Kopien.** Keine Namen von Studierenden oder Betreuenden,
   keine echten Arbeiten und keine Kopien der FOM-Unterlagen, nur Maße und Regeln.
   Beispielinhalte sind Platzhaltertext und erfundene Quellen.

## Ablauf

Auf einem Feature-Branch arbeiten und einen Pull Request öffnen; die CI läuft im Pull Request und
auf `main`.

```bash
git switch -c meine-aenderung
git config core.hooksPath .githooks    # einmal je Klon
# ... ändern, dann:
./scripts/check.sh
git commit -am "Die Änderung beschreiben, nicht den Diff"
git push -u origin meine-aenderung
```

Voraussetzungen: TeX Live 2026 mit LuaLaTeX und biber, Python 3, poppler-utils (`pdftotext`), BusyBox
(die Suite lässt `scripts/check-thesis.sh` auch mit dessen POSIX-Werkzeugen laufen, damit es auf macOS
funktioniert).

## KI-Assistenten

`AGENTS.md` und `CLAUDE.md` in der Wurzel sind für Studierende, die mit der Vorlage schreiben; sie
kommen ins Release-ZIP (`.github/release_files`). Sie beschreiben nicht die Arbeit am Repository. Ein
KI-Assistent, der die Vorlage ändert, folgt stattdessen dieser Anleitung: eine Quelle für jeden
Layoutwert, Tests im selben Commit, `./scripts/check.sh` grün, Doku und `CHANGELOG.md` mit der
Änderung.

## Stil

- Code, Kommentare und Commit-Nachrichten auf Englisch, der Vorlagentext auf Deutsch.
- Dateien in UTF-8 ohne BOM, Umlaute als Umlaute.
- Kommentare erklären das **Warum**, nicht was die nächste Zeile tut.

<br /><br />
<p align="right"><img src="../docs/logo.png" alt="FOM-LaTeX" width="60" height="60"></p>
