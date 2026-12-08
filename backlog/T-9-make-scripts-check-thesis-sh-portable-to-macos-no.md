---
type: Task
title: Make scripts/check-thesis.sh portable to macOS (no grep -P)
status: offen
id: T-9
milestone: M-2
points: 2
created: '2026-12-08'
---
# T-9 — Make scripts/check-thesis.sh portable to macOS (no grep -P)

macOS ships bash 3.2 and BSD grep/sed/paste: grep -P, mapfile and GNU sed alternation fail there. Replace them with POSIX grep -E, sed and awk; a test runs the script with BusyBox tools and a static check rejects GNU-only constructs.
