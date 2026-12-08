---
id: ADR-14
type: Decision
title: "English papers: the guides' Confidentiality Clause, the declaration of authorship stays German"
status: erledigt
tags: [i18n]
created: 2026-12-08
---

**Context:** ADR-12 kept both texts German, assuming FOM had no English wording (T-11). Checked on
2026-12-08:

- **Confidentiality clause:** both guides print an English wording "Bei englischsprachigen Arbeiten"
  right below the German one: LF 1.3 (guide of January 2024, p. 4) and ITM 7.2 (version 1.4,
  p. 41): heading "Confidentiality Clause", text "The following assignment contains confidential
  data relating to internal company matters of the company named in the assignment. Therefore, the
  publication of the thesis is not permitted. Outside the university, the thesis may only be
  published with the prior written consent of the company.", signature line "(Location, date)
  (genuine signature)".
- **Declaration of authorship:** LF 2.10 offers "eine Vorlage auf Deutsch" (LF Anhang 8), and the
  declaration is confirmed at the registration in the Online-Campus, so it need not be attached.
  ITM 7.2 leaves the binding wording to the examination board. No English wording was found on the
  public pages of FOM: searched https://www.fom.de and https://www.fom-international.com (including
  the International Office FAQ, https://www.fom-international.com/en/international-office/faqs.html) for a
  declaration of authorship, statutory declaration or thesis guidelines in English; none is
  published there. The Online-Campus is not public.

**Options:** translate the declaration ourselves · keep it German · leave the choice to the user.

**Choice:** with `language=english` the confidentiality clause takes the English wording of the
guides (strings `confidentiality`, `confstart`, `confend`, `confplacedate`, `confsignature` in
`fom-strings.def`); `\company{…}` goes in brackets after "the company named in the assignment" as in
German. The declaration of authorship stays German: it is a legal statement (§ 156 StGB, fine of
the Rahmenprüfungsordnung) whose wording FOM sets, and an unofficial translation would make the
paper state something FOM never worded.

**Consequences:** the tests check the English clause and the German declaration in an English
thesis. If FOM publishes an English declaration, it goes into `fom-strings.def` like the clause.
T-11 is done with this decision.
