---
type: Task
title: Local installation guide, AGENTS.md and an AI prompt
status: erledigt
id: T-8
milestone: M-2
points: 3
created: '2026-12-08'
---
# T-8 — Local installation guide, AGENTS.md and an AI prompt

Students who write on their own computer need the installation per operating system (TeX Live,
MiKTeX or MacTeX without admin rights where possible, editor, font, Zotero with Better BibTeX, a
first test run, typical errors). AI tools with file access read `AGENTS.md`; it explains the
folder, the build, the options and `scripts/check-thesis.sh`, and what an AI must not do (change the
layout of the class, invent content or sources). Both go into the release ZIP, the README gets a
prompt to copy. Tests check that the commands and options named in the guides exist.

**Done:** `docs/local-install.md` and `i18n/local-install.de.md`, `AGENTS.md` and `CLAUDE.md` in the
release ZIP (list: `.github/release_files`), prompt in the README, `tests/test_docs.py`.
