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
| Zugriff | `urldate` | Internetquellen: „[Zugriff 2021-03-17]“; mit `onlinestyle=url` „Zugriff am 17.03.2021“ |

- Bücher: Eintragsart **Buch**; Beiträge in Sammelwerken: **Buchteil** mit den Herausgebenden und
  dem Titel des Sammelwerks. Das Sammelwerk steht als eigener Eintrag im Verzeichnis (LF 2.6).
- Urteile, Gesetze, Normen, Interviews (LF 2.7): Die Vorlage ordnet sie nach dem biblatex-Typ in
  `references.bib`: `@jurisdiction` ins Rechtsprechungsverzeichnis (Felder `institution` Gericht,
  `type` „Urt.“/„Beschl.“, `date`, `number` Aktenzeichen, `journaltitle`, `volume`, `pages`,
  `addendum` Parallelfundstelle), `@legislation`, `@standard`, `@misc` und ähnliche ins
  Quellenverzeichnis. Den Typ des exportierten Eintrags einmal prüfen; `keywords = {source}` oder
  `keywords = {literature}` (Zotero-Tag, exportiert als `keywords`) verschiebt einen Eintrag.
- Internetquellen: Eintragsart **Webseite**; sie stehen im eigenen Verzeichnis „Internetquellen“.
- `scripts/check-thesis.sh` listet jede zitierte Quelle ohne Stichwort.

## Word-Dokumente

Für Word braucht Zotero einen CSL-Stil. Für die FOM-Zitierweise pflegt ihn eine dritte Person:
[FinnRiedel/fom-chigaco-citation](https://github.com/FinnRiedel/fom-chigaco-citation) (GPL-3.0). Er
ist nicht Teil dieser Vorlage und für LaTeX nicht nötig.

<br /><br />
<p align="right"><img src="../docs/logo.png" alt="FOM-LaTeX" width="60" height="60"></p>
