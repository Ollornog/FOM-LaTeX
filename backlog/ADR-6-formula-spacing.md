---
id: ADR-6
type: Decision
title: "\"2facher Zeilenabstand\" around formulas means a double line per formula line"
status: erledigt
tags: [layout]
created: 2026-12-08
---

**Context:** LF 2.5 says formulas are set off from the text "mit einem 2fachen Zeilenabstand" and
indented by 1 cm, but gives no measure. LF 1.2 (2b) adds 12 pt before and 6 pt after the caption of
a formula. Measured in the guide's own examples (Word PDF, LF 2.5 and Anhang 7): the lines of one
formula are 27.1 bp apart; from the last formula line to the source line 33.2 and 35.9 bp; from
the caption to the first formula line 27.9 to 30.2 bp. Body text runs at 20.7 bp.

**Options:**
1. One empty 1.5 line above and below: text to formula 41.4 bp. Wider than any gap in the guide.
2. Word line spacing "double" for the formula lines: 2 x 13.8 bp = 27.6 bp per formula line, plus
   the 6 pt after a paragraph (LF 1.2 (2a)) towards the text: 33.6 bp.
3. Only the 1 cm indent and TeX's default display skips (about 32 bp, stretchable): no fixed value.

**Choice:** option 2. Lines of an aligned formula are 27.6 bp apart (baseline to baseline); the
text line, the caption or the source line before and after a formula is 33.6 bp away from the
formula line. It matches the measured guide (27.1 / 33.2 / 35.9 bp) best and reads "2fach" the way
Word does. A formula with fractions or sums is taller than a double line; then TeX adds the extra
height, as Word does.

**Consequences:** `\abovedisplayskip` = `\belowdisplayskip` = 12.9 bp (20.7 + 12.9 = 33.6), `\jot`
= 6.9 bp (20.7 + 6.9 = 27.6). `tests/test_template.py` measures all four distances in a fixture
with simple lines. A blank line before or after an equation starts a new paragraph and adds the
6 pt paragraph space again; the cheat sheet says to write none.

**ITM (T-16, 2026-12-08):** ITM 5.8 says nothing about the position of a formula; all five of its
examples are centred with the number at the right margin, like the captions of figures and tables
under ITM (ITM 5.7). With `guide=itm` formulas are therefore centred (amsmath without `fleqn`); the
spacing above stays. LF 2.5 keeps the 1 cm indent. Test: the single equation of the example thesis
with `guide=itm` is centred to 0.6 bp, its number at the right margin.
