---
type: Bug
title: Title page shows the mark 'LaTeX-Vorlage inoffiziell' below the FOM logo in every paper
status: erledigt
id: B-3
milestone: M-4
points: 2
created: '2026-12-09'
---
# B-3 — Title page shows the mark 'LaTeX-Vorlage inoffiziell' below the FOM logo in every paper

Found while handing in a real paper (2026-12-09): \fom@logoblock always set the string unofficial below the logo, so every student's title page said 'LaTeX-Vorlage inoffiziell'. Expected: a paper shows the FOM logo alone, as the title page models do (LF Anhang 3 and 4, ITM Anhang I); the mark belongs only to the template's own showcase (release example PDFs, previews). Actual: the mark on every title page, removable only together with the logo (\logo{}).


**Done 2026-12-09 (0.3.1):** class option `unofficial`, off by default (ADR-5 amended). The release build passes it
for the example PDFs with `latexmk -usepretex='\PassOptionsToClass{unofficial}{fom-latex}'`; thesis.tex, seminar.tex
and expose.tex never set it (tests/test_repo.py). tests/test_template.py: the default title page has no mark, the
English build with the option shows 'LaTeX template unofficial'.
