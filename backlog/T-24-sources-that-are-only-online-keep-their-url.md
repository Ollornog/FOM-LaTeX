---
id: T-24
type: Task
title: "Interviews, archives and other sources that are only online keep their URL"
status: erledigt
milestone: M-3
points: 1
sprint: S1
created: '2026-12-08'
---
# T-24 — Interviews, archives and other sources that are only online keep their URL

The template cleared `url` and `urldate` of every entry except Internet sources (`@online`), so an
interview or archive record that only exists online lost its address.

**Done 2026-12-08:** `@misc` and the other source types without a publisher (`letter`, `audio`,
`video`, `music`, `movie`, `performance`, `image`, `dataset`, `software`) keep URL and access date:
"…, <https://…> [Zugriff 2026-05-10]" at the end of the entry. Literature (books, articles,
contributions) still prints no URL (LF 2.6 lists none). Zotero guide updated; tests on the Better
BibTeX fixture and a book with a URL.

*Corrected 2026-12-09 (B-10, 0.3.3):* the URL is set without "<>"; the guide's "<URL>" is a placeholder.
