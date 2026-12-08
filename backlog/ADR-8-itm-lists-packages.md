---
id: ADR-8
type: Decision
title: "ITM glossary with acro, algorithms and source code with listings; glossary last"
status: erledigt
tags: [itm]
created: 2026-12-08
---

**Context:** ITM 2.1 and 5.1 name a glossary, ITM 5.9 a list of algorithms (pseudocode with title
and numbered lines) and a list of source code (fixed-width font, line numbers, title). The template
must build on Overleaf and with a plain `latexmk`, without external tools or `-shell-escape`.

**Options:**
- Glossary: `glossaries` (with `\makenoidxglossaries` no external tool, but a new package family
  of its own) · `acro`, already loaded for the list of abbreviations, with a tag for glossary terms.
- Algorithms: `algorithm2e` or `algorithmicx` (new packages, English keywords) · `listings` with a
  pseudocode style inside a captioned block of its own.
- Source code: `minted` (needs `-shell-escape` and Pygments) · `listings` (pure TeX).

**Choice:** `acro` for the glossary (`\addglossaryterm`, tag `glossary`, excluded from the list of
abbreviations), `listings` for both the pseudocode (environment `algorithm`, "Algorithmus 1: …") and
the source code (`lstlisting` with `caption`, "Quelltext 1: …"). One new package (`listings`) in
all. The pseudocode is free text with numbered lines, as ITM 5.9.1 says its syntax is not
standardised.

Position: the lists of algorithms and source code come after the list of tables (order of the ITM's
own front matter: figures, tables, algorithms). The glossary comes last in the back matter: ITM 2.1
lists it after the appendix; ITM 5.1 also counts it among the lists of the front matter. The
ordered list of 2.1 decides. LF has no glossary; with `guide=general` it is also printed last.

**Consequences:** the parts appear only if used; the example shows them with `guide=itm` only
(`\IfGuideITM`). acro sorts by character code; since T-18 `\addglossaryterm` derives the sort key
from the term as in a German dictionary (DIN 5007-1, variant 1: Ä as A, ß as ss), a key in brackets
still wins.
