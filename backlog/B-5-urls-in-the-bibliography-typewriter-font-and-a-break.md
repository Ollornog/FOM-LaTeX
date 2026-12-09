---
type: Bug
title: "URLs in the bibliography: typewriter font, and a line break directly after 'https:'"
status: erledigt
id: B-5
milestone: M-4
points: 2
created: '2026-12-09'
---
# B-5 — URLs in the bibliography: typewriter font, and a line break directly after 'https:'

Found in real use (2026-12-09, reading a thesis on a phone): a long URL broke as "<https:" at the end of
a line and "//www…" on the next; a phone viewer showed "<https: //www…". biblatex makes ":" its
preferred break (big break, penalty 100, with stretchable space) and the URL was set in a typewriter
font. Expected: the URL in the font of the text, as the guide's Word examples (LF 2.6, Anhang 12),
no break inside or directly after "https://", breaks preferably after "/", ".", "-" or "_".

**Done 2026-12-09 (0.3.2):** `fom-cite-common.def`: `\urlstyle{same}`; no big breaks, "/", ".", "-",
"_" and the other separators with penalty 100, letters and digits 9000; scheme and "//" in one box
with the rest of the address in the same link. The gap before a new initial letter in the list stays:
it is measured in LF Anhang 12 (ADR-9). tests/test_template.py: an entry that put "<https:" at the end
of a line up to 0.3.1, no typewriter font on the page, the link holds the whole address.
