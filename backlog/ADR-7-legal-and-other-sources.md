---
id: ADR-7
type: Decision
title: Court decisions and other sources in lists of their own, by biblatex type; one list for IEEE and ITM
status: erledigt
tags: [citations]
created: 2026-12-08
---

**Context:** LF 1.1 and 2.7 ask for a Rechtsprechungsverzeichnis (court decisions) and a
Quellenverzeichnis (laws, standards, patents, interviews, archives, company documents, ...) after
the bibliography; laws are cited in the text, not in a footnote. ITM 6.3 has one list
("Literaturverzeichnis / Quellenverzeichnis"). IEEE numbers the sources in the order of first
citation.

**Options:** sort by a keyword the author sets on every entry · sort by the biblatex entry type
(what Zotero's item type becomes), with keywords as an override.

**Choice:** by entry type. `jurisdiction` goes to the Rechtsprechungsverzeichnis (sorted by court
and date); `standard`, `patent`, `legislation`, `legal`, `misc`, `letter`, audio, video, `image`,
`dataset`, `software` go to the Quellenverzeichnis; `keywords = {source}` adds any entry there,
`keywords = {literature}` keeps one in the bibliography. `\citelaw[§~16]{urhg}` gives "§ 16 UrhG"
in the text. Chicago cites a court decision in full in the footnote (the LF example), Harvard by
court, date and file number in the text.

IEEE and `guide=itm` keep one list: the court decision and the law appear in it with the same
format. Separate lists would break the IEEE numbering in order of citation, and ITM, the guide that
offers IEEE, asks for one list.

**Consequences:** a `@misc` entry is now a "source", not literature; the keyword `literature`
reverses it. LF allows one list when there are only one or two entries (LF 2.7); that is not a
switch yet: `keywords = {literature}` on those entries does it.
