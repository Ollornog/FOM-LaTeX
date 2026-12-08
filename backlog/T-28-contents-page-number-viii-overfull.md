---
id: T-28
type: Task
title: "Contents: a page number such as \"VIII\" is wider than its box (overfull line)"
status: erledigt
milestone: M-3
points: 1
sprint: S1
created: '2026-12-08'
---
# T-28 — Contents: a page number such as "VIII" is wider than its box

Found in T-27: with `guide=itm` and two more lists the list of abbreviations moved to page VIII; the
contents line reported "Overfull \hbox (2.06pt too wide)". KOMA-Script sets page numbers of the
contents in a box of `\@pnumwidth` = 1.55 em (18.7 bp); "VIII" in Times New Roman 12 pt is 20.7 bp
wide.

**Expected:** every page number fits, right-aligned at the margin. **Actual:** the number stuck out
by 2 bp, with a warning in the log.

**Done 2026-12-08:** every contents and list entry sets its page number in a box of its own width
(`pagenumberbox=\mbox`); the dot leader runs up to the number, as Word's tab leader does. The test
of `guide=itm, legalsources=separate` builds without warnings; the leader patterns of the tests
allow the number right after the dots.
