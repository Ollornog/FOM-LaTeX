---
id: ADR-11
type: Decision
title: "Exposé as type=expose: title page, outline of the module, numbered back matter"
status: erledigt
tags: [expose]
created: 2026-12-08
---

**Context:** The module "Exposé" prepares the thesis: about 1,500 words (±15 %), covering the
research question and objective, the method, a short review of the literature, a first outline and
a schedule. Neither guide describes the form of an exposé. Exposés accepted in the module (one graded
1.0 was measured, nothing of it is in the repository) use a centred title page "Exposé zur
Bachelor-Thesis als Prüfungsleistung im Rahmen des Moduls Exposé", contents and list of tables, five
chapters, and then the bibliography, Internet sources, AI tools list and declaration as numbered
chapters 6 to 9.

**Options:** a fourth value of `type` · an example file on top of `type=seminar` (its title page is
that of a seminar paper, LF Anhang 3, and its back matter unnumbered) · only a section in the README.

**Choice:** `type=expose` with a title page of its own (centred like a thesis; title, author,
student ID, "Exposé zur Bachelor-Thesis", "als Prüfungsleistung im Rahmen des Moduls", module,
degree, programme, university, date, "vorgelegt bei" and the supervisor) and the example
`expose.tex` with the outline of the module and a schedule table. The parts after the text are
numbered chapters as in the accepted exposés; the declaration is the last chapter, with page number
and in the contents. Otherwise the rules of LF apply (layout, citations, Internet sources separate,
AI tools list). `\thesiskind{Exposé zur Master-Thesis}` and `\degree{…}` adapt it to a master
thesis. The scope check reports the words against `\wordtarget` with ±15 %, as information like a
seminar paper, because the example text is only a placeholder.

**Consequences:** `\fom@backchap` gives an unnumbered chapter (LF 1.1) or, in an exposé, a numbered
one; the bibliography uses the heading `fom:chapter` there. Chapters run on without a page break
(as in the text), so the Internet sources follow the bibliography on the same page. With
`guide=itm` the exposé keeps one bibliography (ADR-7).
