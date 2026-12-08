# Zotero with FOM-LaTeX

<b>English</b> · <a href="../i18n/zotero.de.md">Deutsch</a>
<br /><br />

The template reads the references from `references.bib`. With the Zotero add-on
[Better BibTeX](https://retorque.re/zotero-better-bibtex/) Zotero writes this file and keeps it up
to date.

## Install Better BibTeX

1. Download the latest `.xpi` from the
   [Better BibTeX releases](https://github.com/retorquere/zotero-better-bibtex/releases).
2. Zotero: **Tools** → **Plugins** (older versions: **Add-ons**) → gear icon → **Install Plugin
   From File…** → choose the `.xpi`, restart Zotero.

## Citation keys

Every entry gets a key such as `theisen_2021`; you cite it with `\citecf[S.~187]{theisen_2021}`.

1. **Edit** → **Settings** → **Better BibTeX** → **Citation keys**.
2. Citation key formula, for example: `auth.lower + "_" + year`
3. Keys stay as they are once you cite them: right-click an entry → **Better BibTeX** → **Pin
   BibTeX key** fixes a key, so later changes to the entry do not change it.

## Automatic export

1. Right-click the collection of the paper → **Export Collection…**
2. Format **Better BibLaTeX**, tick **Keep updated**, save as `references.bib` in the folder of the
   template (replace the example file).

Zotero now rewrites the file whenever an entry changes. On Overleaf upload the file again after
changes (paid Overleaf plans can link Zotero directly).

## Fields the FOM style needs

| Zotero field | biblatex field | Used for |
|---|---|---|
| **Short Title** (*Kurztitel*) | `shorttitle` | the keyword ("Stichwort") of the Chicago style, one or two words (LF 2.6) |
| Author / Editor | `author` / `editor` | without author "o. V." |
| Date | `date` | without date "o. J." |
| Place | `location` | without place "o. O." |
| Edition | `edition` | "3. Aufl." (only from the second edition) |
| Accessed | `urldate` | Internet sources: "[Zugriff 2021-03-17]"; with `onlinestyle=url` "Zugriff am 17.03.2021" |

- Books: item type **Book**; contributions in edited volumes: **Book Section** with the editors and
  the title of the volume. The edited volume is listed as an entry of its own (LF 2.6).
- Internet sources: item type **Web Page**; they appear in the separate list "Internetquellen".
- Court decisions, laws, standards, interviews (LF 2.7): the template sorts them by the biblatex
  entry type in `references.bib`: `@jurisdiction` to the Rechtsprechungsverzeichnis (fields
  `institution` court, `type` "Urt."/"Beschl.", `date`, `number` file number, `journaltitle`,
  `volume`, `pages`, `addendum` parallel reporter), `@legislation`, `@standard`, `@misc` and the
  like to the Quellenverzeichnis. Check the type of the exported entry once; add
  `keywords = {source}` or `keywords = {literature}` (Zotero tag, exported as `keywords`) to move
  an entry.
- `scripts/check-thesis.sh` lists every cited source without a keyword.

## Word documents

For Word, Zotero needs a CSL style. A third party maintains one for the FOM citation style:
[FinnRiedel/fom-chigaco-citation](https://github.com/FinnRiedel/fom-chigaco-citation) (GPL-3.0). It
is not part of this template and not needed for LaTeX.

<br /><br />
<p align="right"><img src="logo.png" alt="FOM-LaTeX" width="60" height="60"></p>
