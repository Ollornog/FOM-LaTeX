---
type: Task
title: 'latexmk: allow up to 8 LuaLaTeX runs'
status: erledigt
id: T-33
milestone: M-4
points: 2
created: '2026-12-09'
---
# T-33 — latexmk: allow up to 8 LuaLaTeX runs

latexmk stops after 5 LuaLaTeX runs (its default max_repeat). A thesis needs 5 already when the contents, the lists of figures and formulas and acro settle one after the other (B-12 left the guide=itm, legalsources=separate example and a long paper in real use at 5 of 5); one more page shift and the build ends with 'Maximum runs of lualatex reached'. Set $max_repeat = 8 in latexmkrc. Done when: a fixture that needs more than 5 and at most 8 runs builds with latexmk and fails with 5 (mutation), the reason is documented, release 0.3.7.

**Done 2026-12-09 (0.3.7):** `$max_repeat = 8` in `latexmkrc`, the reason in its comment, in the
README (en, de) and the CHANGELOG. Fixture `tests/fixtures/runs.tex`: its .aux settles only in the
7th LuaLaTeX run (each run writes the value of the last run plus one, up to 6), a stand-in for a
chain of moved pages, which is hard to rebuild exactly; tests/test_template.py builds it with
latexmk: 7 runs, no "Maximum runs". Mutation `$max_repeat = 5` (restored by edit): 1 check red,
"Maximum runs of lualatex reached".
