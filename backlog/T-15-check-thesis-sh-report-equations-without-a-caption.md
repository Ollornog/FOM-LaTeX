---
id: T-15
type: Task
title: "check-thesis.sh: report equations without a caption"
status: erledigt
milestone: M-3
points: 2
sprint: S1
created: '2026-12-08'
---
# T-15 — check-thesis.sh: report equations without a caption

LF requires a caption with number and source for every formula (T-2). `scripts/check-thesis.sh` does not report a displayed equation without `\caption`/`\formulacaption`. Add the check with a test and a mutation. Follow-up of T-2 (ADR-6).

**Done (2026-12-08):** check 7a reports every display outside `\begin{formula}` (`equation`,
`align`, `alignat`, `gather`, `multline`, `flalign`, `eqnarray`, `displaymath`, starred too, `\[`,
`$$`) with file and line; `\\[2pt]` is a line break, not a display. The example thesis sets its
single equation in a `formula` block. Test: fault fixture with `equation` and `\[` outside and a
display inside a block.
