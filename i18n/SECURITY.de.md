# Sicherheitsrichtlinie

<a href="../SECURITY.md">English</a> · <b>Deutsch</b>
<br /><br />

## Schwachstelle melden

Bitte vertraulich über GitHubs
[private Schwachstellenmeldung](https://github.com/Ollornog/FOM-LaTeX/security/advisories/new)
oder per Mail an mail@ollornog.de melden, nicht als öffentliches Issue. Eine erste Antwort kommt
innerhalb von 14 Tagen.

## Umfang

Das Repo enthält eine LaTeX-Dokumentklasse mit Beispieldateien und ein Shell-Skript. Relevant sind
Probleme, die jemandem schaden können, der damit eine Arbeit baut, zum Beispiel:

- Code in der Klasse oder in `scripts/check-thesis.sh`, der Befehle ausführt oder Dateien außerhalb
  des Build-Verzeichnisses liest;
- ein Build, der Daten irgendwohin sendet (die Vorlage lädt nichts aus dem Netz).

Die Vorlage braucht kein `--shell-escape`. Für diese Vorlage nicht einschalten.

<br /><br />
<p align="right"><img src="../docs/logo.png" alt="FOM-LaTeX" width="60" height="60"></p>
