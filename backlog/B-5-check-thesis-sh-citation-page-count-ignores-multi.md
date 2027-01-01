---
type: Bug
title: 'check-thesis.sh: citation page count ignores multi-source and other citation commands'
status: erledigt
id: B-5
milestone: M-4
created: '2026-12-09'
---
# B-5 — check-thesis.sh: citation page count ignores multi-source and other citation commands

Expected: check 9 (page numbers in citations, LF 3.2) counts every class citation command, including the multi-source forms (\citecfs, \citeqs, \cites with several [page]{key} pairs, each pair counted once) and \citelaw. Actual: the regex only matches \cite(cf|q|see)(\[...\])?\{, so a paper that cites mostly with \citecfs or wraps the class commands in its own macro reports e.g. 'Zitate mit Seitenangabe: 1 von 1', which misleads. Also a page given only via the postnote of a footnote form is not seen. Suggestion: match \cite[a-z]*s? and count each [..]{..} pair, or count from the .bcf/.aux instead of the source.
