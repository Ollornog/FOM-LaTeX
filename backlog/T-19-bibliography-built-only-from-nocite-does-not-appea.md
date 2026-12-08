---
id: T-19
type: Task
title: "Bibliography built only from \nocite does not appear"
status: erledigt
milestone: M-3
points: 2
sprint: S1
created: '2026-12-08'
---
# T-19 — Bibliography built only from \nocite does not appear

A bibliography whose entries come only from `\nocite` is not printed, because the switches are set at the first real citation. Print it when `\nocite` adds entries; add a test. Found in T-6.

**Done (2026-12-08):** the switches of the lists are set for every entry read from the `.bbl`
(`\AtDataInput`) instead of at every citation (`\AtEveryCitekey`), so `\nocite` entries count.
Fixture `tests/fixtures/nocite.tex`, tested with `guide=general` (four lists) and `guide=itm` (one list).
