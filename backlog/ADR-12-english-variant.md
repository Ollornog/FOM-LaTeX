---
id: ADR-12
type: Decision
title: English variant as language=english with a string table
status: erledigt
tags: [i18n]
created: 2026-12-08
---

**Context:** A paper may be written in English after agreement with the supervisor. Neither guide
gives English wording: the title pages, list names, "Vgl.", "Quelle:" and "o. J." exist only in
German. andygrunwald/FOM-LaTeX-Template switches the language with a macro and has English strings
for most of them ("Bibliography", "List of Abbreviations", "to obtain the degree of", "n. d.").

**Options:** a second set of modules per language · `\iffom@english` at every string · one string
table loaded by the class.

**Choice:** option `language=german|english` (default `german`) and the module `fom-strings.def`:
`\fom@defstr{key}{German}{English}` defines each string once for the chosen language, `\fom@s{key}`
prints it. babel switches the main language (hyphenation, "Contents", "Figure", "Table", the date),
biblatex follows it ("ed.", "eds.", "pp.", "no.", "Ibid."). The English wording: the English name of
FOM, "FOM University of Applied Sciences for Economics and Management"; title pages "Bachelor
Thesis", "in the degree programme", "to obtain the degree of", "on the subject", "First examiner",
"Matriculation number", "Submission date"; lists "Bibliography", "Internet Sources", "Table of
Cases", "List of Sources", "List of Formulas and Symbols", "List of Algorithms", "List of Listings",
"Glossary", "Appendix I: …", "List of AI Tools"; captions "Formula", "Algorithm", "Listing";
citations "Cf." / "cf.", "See" / "see", "Source:", "n. d.", "Anon.", "n. p.", "[accessed …]",
"(no date)", page ranges "f." and "ff." as in German (not biblatex's "sq." and "sqq.").

**Not translated:** the declaration of authorship keeps the German wording of FOM (ADR-14; until
2026-12-08 the confidentiality clause did, too: both guides do give an English one, T-11). Court
decisions and laws
keep the German form ("Beschl. v. 01.03.1979", "vom 09.09.1965"): they are German sources. The page
in a citation is written by the author (`[p.~12]` in English). `scripts/check-thesis.sh` reports
in English since T-12 (before: German messages only).

**Consequences:** a new string goes into `fom-strings.def` with both languages; the tests check the
English wording of every example and style and that no German string of the class is left.
