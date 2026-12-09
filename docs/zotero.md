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
| URL, Accessed | `url`, `urldate` | Internet sources: "https://… (2015-09-30) [Zugriff 2021-03-17]", without "<>" (the guide's "<URL>" is a placeholder); with `onlinestyle=url` "https://…, Zugriff am 17.03.2021". Interviews, archive records, videos and other sources without a publisher keep them, too; books and articles print no URL (LF 2.6) |

- Books: item type **Book**; contributions in edited volumes: **Book Section** with the editors and
  the title of the volume. The edited volume is listed as an entry of its own (LF 2.6).
- Internet sources: item type **Web Page**; they appear in the separate list "Internetquellen".
- Court decisions, laws, standards, interviews (LF 2.7): the template sorts them by the biblatex
  entry type in `references.bib`: `@jurisdiction` to the Rechtsprechungsverzeichnis, `@legislation`,
  `@standard`, `@misc` and the like to the Quellenverzeichnis (see the next section). Check the type
  of the exported entry once; add `keywords = {source}` or `keywords = {literature}` (Zotero tag,
  exported as `keywords`) to move an entry.
- `scripts/check-thesis.sh` lists every cited source without a keyword.

## Court decisions, laws and interviews

Better BibTeX exports these item types as below (its biblatex translator and its export tests,
checked in December 2026). Zotero has no field for the kind of decision, the parallel reporter, the
amendments of a law or the description of an interview: write them into the field **Extra**, one per
line, as `tex.<field>: <value>`; Better BibTeX copies such a line into the entry.

| Zotero | `references.bib` | Printed |
|---|---|---|
| **Case** | `@jurisdiction` | Rechtsprechungsverzeichnis; footnote in full (Chicago), court, date and file number (Harvard) |
| Court | `institution` | "BVerfG" |
| Date Decided | `date` | "15.12.1983" |
| Docket Number | `number` | "1 BvR 209/83" |
| Reporter, Reporter Volume, First Page | `journaltitle`, `volume`, `pages` | "BVerfGE 65, 1–71"; in a footnote with a page "BVerfGE 65, 1 (43)" (T-23) |
| Extra `tex.type: Urt.` | `type` | "Urt." or "Beschl." |
| Extra `tex.addendum: NJW 1984, 419` | `addendum` | "= NJW 1984, 419" (parallel reporter) |
| Case Name, Short Title | `title`, `shorttitle` | not printed: LF 2.7 names a decision by court, date and file number |
| **Statute** | `@legislation` | Quellenverzeichnis; `\citelaw` in the text |
| Name of Act, Short Title | `title`, `shorttitle` | "Bundesdatenschutzgesetz (BDSG)"; `\citelaw[§~26]{key}` gives "§ 26 BDSG" |
| Date Enacted | `date` | "vom 30.06.2017" |
| Code, Code Number, Pages | `journaltitle`, `volume`, `pages` | "(BGBl. I, 2097)" |
| Extra `tex.addendum: zuletzt geändert durch …` | `addendum` | the amendments after the gazette |
| Public Law Number | `number` | not printed: not part of a German citation |
| **Interview** | `@misc` | Quellenverzeichnis |
| Interviewee | `author` | "Experte, Erik" |
| Short Title, Date, Title | `shorttitle`, `date`, `title` | "(Digitalisierung, 2026): Digitalisierung im Mittelstand" |
| Extra `tex.howpublished: Interview vom 04.~Mai 2026 in Essen [Transkript im Anhang]` | `howpublished` | the description (LF 2.6) |
| Interviewer | `author` as well | enter only the interviewee as a creator; name the interviewer in the description if needed |
| Medium | not exported | write it into the description |
| URL, Accessed | `url`, `urldate` | an interview that is only online: "…, https://… [Zugriff 2026-05-10]" after the description (T-24) |

Example of the field Extra of a case:

```text
tex.type: Urt.
tex.addendum: NJW 1984, 419
```

`tests/fixtures/bbt-export.bib` in the repository holds the three entries in exactly this form; the
tests check that every field above is printed.

## Word documents

For Word, Zotero needs a CSL style. A third party maintains one for the FOM citation style:
[FinnRiedel/fom-chigaco-citation](https://github.com/FinnRiedel/fom-chigaco-citation) (GPL-3.0). It
is not part of this template and not needed for LaTeX.

<br /><br />
<p align="right"><img src="logo.png" alt="FOM-LaTeX" width="60" height="60"></p>
