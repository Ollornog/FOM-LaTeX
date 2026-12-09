---
type: Bug
title: 'Source Sans 3 at 12 pt: latexmk does not reach a stable state'
status: erledigt
id: B-12
milestone: M-4
points: 3
created: '2026-12-09'
---
# B-12 — Source Sans 3 at 12 pt: latexmk does not reach a stable state

While measuring the sizes for ADR-17, a build with font=sourcesans at 12 pt did not settle: latexmk ran to its maximum number of passes. 11.5 pt was chosen and is stable. Reproduce with a copy of the class at 12 pt (example document, thesis, seminar and expose), find what changes between the passes (.aux, .toc, page numbers, page or line breaks in a list entry). Done when: if the cause is in the class (it can happen with another font or text), it is fixed and a test reproduces the oscillation, the fix proven by a mutation; if it is only a borderline case of the content, a note in ADR-17 (and README, known limits, if needed).

**Done 2026-12-09 (0.3.6):** no oscillation, a chain one run too long, caused by the class. The
first run asked biber for no sorted list, as no .bbl told yet which lists have entries; biber ran a
second time once they appeared, and the list of court decisions (sorting `fomcourt`) reached the
contents only in the third LuaLaTeX run. At 12 pt that heading moved the contents of the example
thesis onto a second page: every page after it moved by one, acro recorded the new pages a run
later, and latexmk needed 6 LuaLaTeX runs (its limit is 5). Any font or text reaches it when the
lists move the contents onto a new page. Fix in `fom-cite-common.def`: `\fom@requestlists` after the
lists asks biber for the bibliography and the court decisions that were not printed in the run
(`\GenRefcontextData`, an empty `refcontext` for the sorting template), so the .bcf is the same in
every run and biber runs once (the three examples with the fonts, `guide=itm`, both
`legalsources` and all citation styles: 2 biber runs before, 1 now). Source Sans 3
12 pt now settles in 5 runs. Fixture `tests/fixtures/contents-edge.tex` (Times, 21 sections, the
heading of the court decisions alone on the second contents page): up to 0.3.5 "Maximum runs of
lualatex reached", now settled with one biber run; a check that the examples need one biber run.
Mutations (each red, then restored by edit): without the call of `\fom@requestlists` 2 checks red
(contents-edge again "Maximum runs"); without the empty `refcontext` 2 checks red (the thesis and
the fixture run biber twice).
Left: a paper whose only list is the one of court decisions still needs a second biber run (the
order of the lists in the .bcf changes); the template's own `guide=itm, legalsources=separate`
example uses 5 of latexmk's 5 LuaLaTeX runs as before (lists of figures and acro, not biber).
