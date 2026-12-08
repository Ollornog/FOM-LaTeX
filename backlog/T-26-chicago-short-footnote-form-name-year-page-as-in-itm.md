---
id: T-26
type: Task
title: "chicago-short: footnote form \"Vgl. Name (2018), S. 39\" as in ITM Abbildung 7"
status: erledigt
milestone: M-3
points: 2
sprint: S1
created: '2026-12-08'
---
# T-26 — chicago-short: footnote form "Vgl. Name (2018), S. 39" as in ITM Abbildung 7

Found in T-22: the example of ITM 6.2.1 (Abbildung 7) and a real ITM paper cite "Vgl. Name (Jahr),
S. 45"; `citestyle=chicago-short` prints "Vgl. Name, 2018, S. 45" (ADR-10, from exposé examples).
ITM 6.2.3 leaves the form open as long as it is uniform. Decide whether the ITM form becomes the
default of `chicago-short` or an option, with a test of the footnote and of "Ebd.".

**Done 2026-12-08 (ADR-10):** an option, not the default: `yearparens` gives "Vgl. Theisen (2021),
S. 179–193." with `chicago-short`; tests of the footnotes, "S. dazu", "(o. J.)", the source line and
"Ebd.", and of the warning with `chicago`.
