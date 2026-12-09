---
id: ADR-16
type: Decision
title: "Lists after the text: each on a new page by default, 'backmatter=continuous' runs them on"
status: erledigt
tags: [bibliography, layout]
created: 2026-12-09
---

**Context:** up to 0.3.3 every list after the text started a new page: the bibliography, the
Rechtsprechungsverzeichnis, the Quellenverzeichnis, the list of laws of `guide=itm,
legalsources=separate` (T-27) and the AI tools list. The page break came from a `\clearpage` before
each list; the headings themselves do not break the page (chapters run on, Word, ADR-9). The author
of a thesis asked for the lists to run on one page where they fit, to save nearly empty pages (M-4,
T-30). Guide check (2026-12-09), from the template's own notes on the guides (ADR-9, the class
comments): LF 1.1 and ITM 2.1 give the order of the parts after the text, LF 2.6 to 2.9 and ITM 6.3
their content; a page break is recorded only for the lists before the text (ITM 2.1, 5.1: each on a
page of its own) and for the declaration as the last sheet (ITM 7.2). For the lists after the text
the notes record no rule either way.

**Options:** keep the page break · run the lists on for everyone · an option, default unchanged.

**Choice:** an option, the default unchanged, so that papers built with the template keep their
pages and the example PDFs stay as they were. `backmatter=newpage` (default) as up to 0.3.3;
`backmatter=continuous`:

- the first list after the text starts a new page as before (with `guide=general` after the
  appendix); the last page of the text, written to the .aux file for the scope check
  (`\fom@textpages`), is unchanged;
- court decisions, laws, other sources and the AI tools list run on below the list before. Their
  heading keeps the 12 bp before a chapter heading in the flow (dropped at the top of a page), and
  `\needspace` sends it to the next page unless the heading, the gap below it and about three lines
  fit, so that no heading stands alone at the foot of a page;
- the option covers the bibliography and the lists of court decisions, laws and other sources and
  the AI tools list only. The appendix (`guide=itm`: after the AI tools list), the glossary and the
  declaration keep their new page, and the parts of the appendix stay exactly as with the default
  (their page breaks are the matter of T-29); contents and PDF bookmarks are unchanged.

**Consequences:** `\fom@backbreak` (fom-latex.cls) replaces the `\clearpage` before the second and
later lists in `fom-cite-common.def` and before the AI tools list. IEEE has one list, so there only
the AI tools list runs on. tests/test_template.py builds the example with `continuous` (bibliography,
Internet sources and court decisions on one page, the AI tools list on the page of the other
sources, the same number of text pages, the declaration on a page of its own) and checks that the
default keeps a page per list.
