---
type: Task
title: Lists after the text on the same page as an option (backmatter=continuous)
status: erledigt
id: T-30
milestone: M-4
points: 3
created: '2026-12-09'
---
# T-30 — Lists after the text on the same page as an option (backmatter=continuous)

Asked for in real use (2026-12-09): the bibliography, the Rechtsprechungs-, Gesetzes- and Quellenverzeichnis and the AI tools list each start a new page, which leaves nearly empty pages; the author wants them to run on where they fit. Guide check: the template's notes on LF and ITM record no page break for the lists after the text (ADR-16), so an option with the default unchanged.

**Done 2026-12-09 (0.3.4):** option `backmatter=newpage|continuous` (ADR-16). With `continuous` the first list after the text still starts a new page (text pages unchanged), the further lists run on with the space before a chapter heading and `\needspace`, the appendix after the AI tools list (`guide=itm`), the glossary and the declaration keep their new page. Documented in README, CHEATSHEET (en, de) and AGENTS.md; tests in tests/test_template.py.
