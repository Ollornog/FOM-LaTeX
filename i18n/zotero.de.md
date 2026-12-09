# Zotero mit FOM-LaTeX

<a href="../docs/zotero.md">English</a> · <b>Deutsch</b>
<br /><br />

Die Vorlage liest die Quellen aus `references.bib`. Mit dem Zotero-Add-on
[Better BibTeX](https://retorque.re/zotero-better-bibtex/) schreibt Zotero diese Datei und hält sie
aktuell.

## Better BibTeX installieren

1. Die neueste `.xpi` von den
   [Better-BibTeX-Releases](https://github.com/retorquere/zotero-better-bibtex/releases) laden.
2. Zotero: **Werkzeuge** → **Plugins** (ältere Versionen: **Add-ons**) → Zahnrad → **Plugin aus
   Datei installieren…** → die `.xpi` wählen, Zotero neu starten.

## Zitierschlüssel

Jeder Eintrag bekommt einen Schlüssel wie `theisen_2021`; zitiert wird mit
`\citecf[S.~187]{theisen_2021}`.

1. **Bearbeiten** → **Einstellungen** → **Better BibTeX** → **Citation keys**.
2. Formel für den Schlüssel, zum Beispiel: `auth.lower + "_" + year`
3. Schlüssel bleiben, wie sie sind, sobald sie zitiert werden: Rechtsklick auf den Eintrag →
   **Better BibTeX** → **BibTeX-Schlüssel festsetzen** (*Pin BibTeX key*), dann ändern spätere
   Korrekturen am Eintrag den Schlüssel nicht mehr.

## Automatischer Export

1. Rechtsklick auf die Sammlung der Arbeit → **Sammlung exportieren…**
2. Format **Better BibLaTeX**, **Aktuell halten** (*Keep updated*) anhaken, als `references.bib` im
   Ordner der Vorlage speichern (die Beispieldatei ersetzen).

Zotero schreibt die Datei jetzt bei jeder Änderung neu. Auf Overleaf die Datei nach Änderungen neu
hochladen (bezahlte Overleaf-Tarife können Zotero direkt verbinden).

## Felder, die die FOM-Zitierweise braucht

| Zotero-Feld | biblatex-Feld | Verwendet für |
|---|---|---|
| **Kurztitel** | `shorttitle` | das Stichwort der Chicago-Zitierweise, ein bis zwei Wörter (LF 2.6) |
| Autor / Herausgeber | `author` / `editor` | ohne Verfasser „o. V.“ |
| Datum | `date` | ohne Datum „o. J.“ |
| Ort | `location` | ohne Ort „o. O.“ |
| Auflage | `edition` | „3. Aufl.“ (erst ab der zweiten Auflage) |
| URL, Zugriff | `url`, `urldate` | Internetquellen: „https://… (2015-09-30) [Zugriff 2021-03-17]“, ohne „<>“ (das „<URL>“ des Leitfadens ist ein Platzhalter); mit `onlinestyle=url` „https://…, Zugriff am 17.03.2021“. Interviews, Archivalien, Videos und andere Quellen ohne Verlag behalten sie ebenfalls; Bücher und Aufsätze zeigen keine URL (LF 2.6) |

- Bücher: Eintragsart **Buch**; Beiträge in Sammelwerken: **Buchteil** mit den Herausgebenden und
  dem Titel des Sammelwerks. Das Sammelwerk steht als eigener Eintrag im Verzeichnis (LF 2.6).
- Urteile, Gesetze, Normen, Interviews (LF 2.7): Die Vorlage ordnet sie nach dem biblatex-Typ in
  `references.bib`: `@jurisdiction` ins Rechtsprechungsverzeichnis, `@legislation`, `@standard`,
  `@misc` und ähnliche ins Quellenverzeichnis (siehe nächster Abschnitt). Den Typ des exportierten
  Eintrags einmal prüfen; `keywords = {source}` oder `keywords = {literature}` (Zotero-Tag,
  exportiert als `keywords`) verschiebt einen Eintrag.
- Internetquellen: Eintragsart **Webseite**; sie stehen im eigenen Verzeichnis „Internetquellen“.
- `scripts/check-thesis.sh` listet jede zitierte Quelle ohne Stichwort.

## Urteile, Gesetze und Interviews

Better BibTeX exportiert diese Eintragsarten wie unten (sein biblatex-Übersetzer und seine
Exporttests, geprüft im Dezember 2026). Für die Art der Entscheidung, die Parallelfundstelle, die
Änderungen eines Gesetzes und die Beschreibung eines Interviews hat Zotero kein Feld: sie gehören ins
Feld **Extra**, je Zeile eine, als `tex.<feld>: <wert>`; Better BibTeX übernimmt eine solche Zeile in
den Eintrag.

| Zotero | `references.bib` | Gedruckt |
|---|---|---|
| **Gerichtsentscheidung** (*Case*) | `@jurisdiction` | Rechtsprechungsverzeichnis; Fußnote vollständig (Chicago), Gericht, Datum und Aktenzeichen (Harvard) |
| Gericht | `institution` | „BVerfG“ |
| Entscheidungsdatum | `date` | „15.12.1983“ |
| Aktenzeichen | `number` | „1 BvR 209/83“ |
| Entscheidungssammlung, Band, Erste Seite | `journaltitle`, `volume`, `pages` | „BVerfGE 65, 1–71“; in der Fußnote mit Seite „BVerfGE 65, 1 (43)“ (T-23) |
| Extra `tex.type: Urt.` | `type` | „Urt.“ oder „Beschl.“ |
| Extra `tex.addendum: NJW 1984, 419` | `addendum` | „= NJW 1984, 419“ (Parallelfundstelle) |
| Titel, Kurztitel | `title`, `shorttitle` | nicht gedruckt: LF 2.7 nennt eine Entscheidung nach Gericht, Datum und Aktenzeichen |
| **Gesetz** (*Statute*) | `@legislation` | Quellenverzeichnis; `\citelaw` im Text |
| Name des Erlasses, Kurztitel | `title`, `shorttitle` | „Bundesdatenschutzgesetz (BDSG)“; `\citelaw[§~26]{key}` ergibt „§ 26 BDSG“ |
| Datum des Inkrafttretens | `date` | „vom 30.06.2017“ |
| Code, Codenummer, Seiten | `journaltitle`, `volume`, `pages` | „(BGBl. I, 2097)“ |
| Extra `tex.addendum: zuletzt geändert durch …` | `addendum` | die Änderungen nach der Fundstelle |
| Öffentliche Gesetzesnummer | `number` | nicht gedruckt: kein Teil einer deutschen Angabe |
| **Interview** | `@misc` | Quellenverzeichnis |
| Interview mit | `author` | „Experte, Erik“ |
| Kurztitel, Datum, Titel | `shorttitle`, `date`, `title` | „(Digitalisierung, 2026): Digitalisierung im Mittelstand“ |
| Extra `tex.howpublished: Interview vom 04.~Mai 2026 in Essen [Transkript im Anhang]` | `howpublished` | die Beschreibung (LF 2.6) |
| Interviewer | ebenfalls `author` | nur „Interview mit“ als Beitragende eintragen; den Interviewer bei Bedarf in der Beschreibung nennen |
| Medium | nicht exportiert | in die Beschreibung schreiben |
| URL, Zugriff | `url`, `urldate` | ein Interview, das nur online vorliegt: „…, https://… [Zugriff 2026-05-10]“ nach der Beschreibung (T-24) |

Beispiel für das Feld Extra einer Gerichtsentscheidung:

```text
tex.type: Urt.
tex.addendum: NJW 1984, 419
```

`tests/fixtures/bbt-export.bib` im Repository enthält die drei Einträge in genau dieser Form; die
Tests prüfen, dass jedes Feld oben gedruckt wird.

## Word-Dokumente

Für Word braucht Zotero einen CSL-Stil. Für die FOM-Zitierweise pflegt ihn eine dritte Person:
[FinnRiedel/fom-chigaco-citation](https://github.com/FinnRiedel/fom-chigaco-citation) (GPL-3.0). Er
ist nicht Teil dieser Vorlage und für LaTeX nicht nötig.

<br /><br />
<p align="right"><img src="../docs/logo.png" alt="FOM-LaTeX" width="60" height="60"></p>
