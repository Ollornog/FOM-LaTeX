---
type: Task
title: Make scripts/check-thesis.sh portable to macOS (no grep -P)
status: erledigt
id: T-9
milestone: M-2
points: 2
created: '2026-12-08'
---
# T-9 — Make scripts/check-thesis.sh portable to macOS (no grep -P)

macOS ships bash 3.2 and BSD grep/sed/paste: grep -P, mapfile and GNU sed alternation fail there. Replace them with POSIX grep -E, sed and awk; a test runs the script with BusyBox tools and a static check rejects GNU-only constructs.

**Done:** POSIX grep -E, sed and awk, arrays filled with `while read` (bash 3.2). `tests/test_template.py`
compares the report of every example and of the fault fixture with BusyBox tools against GNU tools;
`tests/test_repo.py` rejects grep -P, mapfile, `\|` in basic sed expressions, `\s`/`\K` and paste
without `-`. No macOS CI job: it would need the build artefacts from the Linux job or a TeX Live
installation on macOS in every run, for a script whose GNU-only parts the two checks already catch.
