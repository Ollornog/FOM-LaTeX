---
id: ADR-9
type: Decision
title: Comparison with Word output, the Muster Seminararbeit and LF Anhang 12
status: erledigt
tags: [layout]
created: 2026-12-08
---

**Context:** T-6 compares the template with documents set in Word: the Muster Seminararbeit of the
module "Wissenschaftliches Arbeiten" (Word 2019, 25 pages, printed with the markup pane, so its page
is scaled by 0.739), the Word template "Formatvorlage Seminararbeiten" and the guide's own PDF (LF,
set in Word, unscaled; Anhang 3 and 12 are full-size examples). The structure of the Muster was
rebuilt with the template from placeholder text of the same word lengths, outside the repository;
every page was measured with `pdftotext -bbox`. Only measurements and rules go into the repository.

**Findings and decisions:**

| Part | Word (LF, Muster) | Template before | Decision |
|---|---|---|---|
| First baseline of the header and of the text | 11.34 bp below the edge of the area (ascent 10.69 + line gap 0.51 of Times New Roman 12 pt); header to first line 56.7 bp | header 10.69 bp, text 12.0 bp below; 58.0 bp | corrected: `headsep`, `\topskip`; test |
| Dot leaders | full stops without gaps, 3 bp apart | spaced dots | corrected: `\@dotsep` 0; test |
| Bibliography, AI tools list, glossary: heading to the first entry | 26.7 bp (Word puts the extra space of a 1.5-line paragraph below the line) | 19.8 bp | corrected: `\fom@singleafterheading` adds 6.9 bp; tests |
| Bibliography: new initial letter | 13.8 + 6 + 26.7 = 46.5 bp (LF Anhang 12) | 40.5 bp | corrected: `\bibinitsep` 32.7 bp; test |
| Bibliography: first entry of each list | no extra gap | the letter gap as well, whenever the text cites anything: biblatex compares initials once its global instance counter is above 1 | corrected: `\blx@initsep` patched; test |
| Seminar title page | lines on a grid of empty paragraphs of 26.7 bp from the first line of the text area (LF Anhang 3; Muster with the study centre in line 2) | logo line and fixed gaps in cm | corrected: grid of LF Anhang 3, details line by line (20.7 bp), logo in the top margin; tests |
| Kind of work on the seminar title page | LF Anhang 3: after 4 empty lines; Muster: 5 | – | LF |
| Headings | Muster: 6 pt before (LF 1.2 (2b) and the Word template: 12 pt) | 12 pt | kept (LF) |
| Formula caption after a text line | 32.7 bp baseline to baseline (LF p. 15: a 1.5 line and the 12 pt before a caption; LF Anhang 7 after a single-spaced source line: 25.8 bp) | 25.2 bp | corrected (T-17): 7.5 bp more before the formula block, dropped at the top of a page like the space before a heading; test |
| Figure and table caption after a text line | 32.7 bp (same caption style as formulas) | 31.2 bp, 33.6 bp after a line with descenders (TeX sets the float box below the descenders) | corrected (T-25): a kern before the float takes out the depth of the line before and adds what is missing, so 32.7 bp with and without descenders, for formulas too; dropped at the top of a page; test |
| Captions and source lines | Muster: 10 pt (Word template "Beschriftung": 12 pt bold) | 12 pt bold | kept (Word template, LF 1.2 (8)) |
| Footnote numbers in the footnote | Muster: full size; Word template: superscript | superscript | kept (Word template) |
| Last footnote line | its descent ends at the bottom margin (1.4 bp higher) | baseline on the bottom margin | kept: below 0.5 mm |
| Heading at the top of a page | Word keeps the space before | TeX drops it | kept: the text area starts at the margin |
| Contents: indent of the numbers | LF: text at 0.78 cm, Muster: 0.85 cm (level 1) | 1 cm | kept: the two Word documents differ |
| Internet sources | Muster: URL only, as the older guide; LF 2.6 allows it as a variant ("Zusatzinformation") | full entry of LF 2.6 | planned as a task of its own (backlog) |
| Word count | Muster: Word's count, which includes footnotes by default | text only (LF 1.2 (10)) | kept, README names the difference |
| Declaration | Muster: "Ehrenwörtliche Erklärung" of the older guide | LF Anhang 8 (2024) | kept |

**ITM paper (T-22, 2026-12-08):** a real seminar paper of the faculty IT Management (written in
Google Docs, printed from the browser, Arial substitute at its own line pitch, so only margins,
order and forms are comparable) was rebuilt with `type=seminar, guide=itm, citestyle=chicago-short`
from placeholder text of the same outline (six chapters, three levels, about 40 abbreviations, two
figures, five tables, one appendix part, laws and Internet sources), outside the repository. The
paper has no glossary, algorithm, source code or formula; those ITM parts stay checked against the
ITM guide only.

| Part | ITM paper | Template (`guide=itm`) | Decision |
|---|---|---|---|
| Margins | left 4 cm, right 2 cm | the same | – |
| Front matter | Roman numbers, the title page counts as I, contents on II | the same | – |
| Order of the lists | abbreviations before figures and tables, all lists on one page | figures, tables, abbreviations, each on a page of its own (ITM 2.1, 5.1) | kept (ITM) |
| List of appendices | a list of its own ("Anhangsverzeichnis") | appendix parts in the contents (ITM 5.1) | kept (ITM) |
| Appendix | "Anhang A", before the bibliography | "Anhang I", after the bibliography and the AI tools list (ITM 2.1, 5.1: capital Roman numerals) | kept (ITM) |
| Captions | figure caption below, "Abb. 1", source in brackets inside the caption | caption below, "Abbildung 1:", source line below (ITM 2.3: not abbreviated, source after the caption) | kept (ITM) |
| Footnote citation | "Vgl. Name (2018), S. 39 f." as in ITM Abbildung 7 | "Vgl. Name, 2018, S. 39" (ADR-10; ITM 6.2.3 leaves the form open) | kept; the form of ITM Abbildung 7 as a variant: T-26 |
| Bibliography | split by kind (monographs, articles, Internet sources) and a separate list of laws | one list (ITM 6.3) | kept; a separate list of laws, which ITM 6.3 allows "in besonderen Fällen", as an option: T-27 |
| Title page | address and e-mail, signature | neither (ITM 5.1, footnote 11: no address or contact data) | kept (ITM) |
| Declaration | last page, no page number, not in the contents | the same (ITM 7.2) | – |
| Chapters | start on the running page | the same | – |

**Consequences:** the vertical positions on every page now match Word within 0.2 bp; the remaining
differences are listed above and in the README. The calibration values are in the class comments
and in `tests/test_template.py`.
