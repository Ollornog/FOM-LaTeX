---
type: Task
title: English messages of scripts/check-thesis.sh for language=english
status: erledigt
id: T-12
milestone: M-3
points: 2
created: '2026-12-08'
sprint: S1
---
# T-12 — English messages of scripts/check-thesis.sh for language=english

The check script reports in German. With language=english it could report in English; the tests compare the messages, so both sets need the same checks.

**Done 2026-12-08:** `scripts/check-thesis.sh` reads `language` from the main file and prints every
message in German or English (`ok "<German>" "<English>"`); the style check looks for English phrases
("I think", "in my opinion", "I believe", "one should") in an English paper. The suite checks the
English messages of the three examples and compares them with the BusyBox run (T-9).
