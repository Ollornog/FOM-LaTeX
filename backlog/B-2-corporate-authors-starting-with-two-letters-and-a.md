---
type: Bug
title: Corporate authors starting with two letters and a hyphen sort without them (IT-Planungsrat under
  P)
status: offen
id: B-2
milestone: M-4
created: '2026-12-08'
---
# B-2 — Corporate authors starting with two letters and a hyphen sort without them (IT-Planungsrat under P)

Found with a real bibliography (2026-12-08): the entry author = {{FM-Connect.com Network GmbH}} got sortinit C and stood between B and D. Cause (to confirm in the fix): biber's default nosort rule for names strips a leading two-letter prefix with a hyphen (meant for Arabic names such as al-), which also hits German corporate names like IT-Planungsrat, EU-Kommission or ZF-... Expected: sorted under the first letter as printed (LF 2.6 alphabetical). Actual: sorted under the letter after the hyphen. Fix idea: \DeclareNosort without that rule for names, test with such an author.
