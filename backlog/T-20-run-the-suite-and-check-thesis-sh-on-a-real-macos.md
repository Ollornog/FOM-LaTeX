---
id: T-20
type: Task
title: "Run the suite and check-thesis.sh on a real macOS"
status: verworfen
milestone: M-3
points: 3
sprint: S1
created: '2026-12-08'
---
# T-20 — Run the suite and check-thesis.sh on a real macOS

T-9 removed `grep -P` and compares BusyBox with GNU tools; BSD awk and sed are not covered. Run `scripts/check-thesis.sh` on macOS (a CI job with `macos-latest` on the release ZIP, or once by hand) and fix what differs. Follow-up of T-9.

Rejected 2026-12-08 by the maintainer: no macOS job; the BusyBox comparison of T-9 covers the portability that matters.
