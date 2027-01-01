---
type: Bug
title: 'longtable: source line can end up alone on the following page'
status: erledigt
id: B-9
milestone: M-4
created: '2026-12-09'
---
# B-9 — longtable: source line can end up alone on the following page

Expected: a template helper that keeps the \source line together with the last row of a longtable. Actual: if the source line no longer fits on the page of the last row, it is set alone at the top of the next page. Workaround: source as \multicolumn in \endlastfoot.
