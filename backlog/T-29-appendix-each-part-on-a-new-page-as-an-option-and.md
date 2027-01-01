---
type: Task
title: 'Appendix: each part on a new page as an option, and a mode that sets one part as a PDF of its
  own'
status: erledigt
id: T-29
milestone: M-4
points: 3
created: '2026-12-09'
---
# T-29 — Appendix: each part on a new page as an option, and a mode that sets one part as a PDF of its own

Found in real use (2026-12-09): \addappendix runs the parts on without a page break, and there is no way to set a single appendix part (e.g. a questionnaire or an interview transcript to upload separately) as a PDF of its own. Guide check (2026-12-09): LF 2.8 and ITM 5.1 ask only that the parts are named separately ('Anhang I: …') with capital Roman numerals and listed in the contents; neither rule requires or forbids a page break per part. Both guides start each part of their own appendix on a new page (usage, not a rule), so the break stays an option, the default unchanged. To do: an option (e.g. appendixbreak) that starts every part on a new page; a single mode (e.g. \appendixonly{II} or a job that sets one part with its heading and page style) for a separate PDF. Done when: both options are documented in README, CHEATSHEET and AGENTS.md and tested (page of 'Anhang II' > page of 'Anhang I'; the single PDF holds only that part).
