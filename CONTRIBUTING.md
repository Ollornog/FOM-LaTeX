# Contributing

<b>English</b> · <a href="i18n/CONTRIBUTING.de.md">Deutsch</a>
<br /><br />

Thanks for taking the time. Corrections are welcome, especially when the FOM guides or the Word
template of the module "Wissenschaftliches Arbeiten" change.

## Ground rules

1. **Every layout value has a source.** Name it in the class comment: the section of the guide
   of January 2024 ("LF 1.2"), of the guide of the faculties IT Management and Engineering
   ("ITM 5.7") or the style of the Word template ("Word").
   A value without a source is a guess.
2. **Tests belong to the change.** If you change the layout or the checks, change a test in the
   same commit. Documentation and `CHANGELOG.md` move with it.
3. **The suite must be repeatable.** Run `./scripts/check.sh` twice; both runs must be green.
4. **No personal data, no copies.** No names of students or supervisors, no real theses, and no
   copies of the FOM documents: only measurements and rules. Example content is placeholder text
   and fictitious references.

## Workflow

Work on a feature branch and open a pull request; CI runs on the pull request and on `main`.

```bash
git switch -c my-change
git config core.hooksPath .githooks    # once per clone
# ... edit, then:
./scripts/check.sh
git commit -am "Describe the change, not the diff"
git push -u origin my-change
```

Requirements: TeX Live 2026 with LuaLaTeX and biber, Python 3, poppler-utils (`pdftotext`), BusyBox
(the suite runs `scripts/check-thesis.sh` with its POSIX tools as well, so that it keeps working on macOS).

## AI assistants

`AGENTS.md` and `CLAUDE.md` in the root are for students who write with the template; they go into
the release ZIP (`.github/release_files`). They do not describe work on the repository. An AI
assistant that changes the template follows this guide instead: a source for every layout value,
tests in the same commit, `./scripts/check.sh` green, documentation and `CHANGELOG.md` along with
the change.

## Style

- Code, comments and commit messages are English; the template text is German.
- Files are UTF-8 without BOM. Umlauts are written as umlauts.
- Comments explain **why**, not what the next line does.

<br /><br />
<p align="right"><img src="docs/logo.png" alt="FOM-LaTeX" width="60" height="60"></p>
