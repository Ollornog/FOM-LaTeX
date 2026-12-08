#!/usr/bin/env bash
# Repository test suite (CI and pre-push): builds the template and runs all tests.
# Requires TeX Live 2026 (lualatex, biber, latexmk), Python 3, poppler-utils and BusyBox
# (POSIX tools for the macOS check of scripts/check-thesis.sh).
# Missing tools abort the run; nothing is skipped.
set -euo pipefail

cd "$(dirname "$0")/.."

# Text-only changes (decided by the kit's scripts/_nur_text.sh) run only the hygiene suite,
# which includes the text checks.
if grund="$(scripts/_nur_text.sh)"; then
  echo "$grund"
  python3 tests/test_repo.py
  exit 0
fi
echo "$grund"

for tool in lualatex biber latexmk python3 pdftotext pdffonts pdfinfo pdfimages busybox; do
  command -v "$tool" >/dev/null || { echo "✗ $tool not found" >&2; exit 1; }
done

before="$(mktemp)"
trap 'rm -f "$before"' EXIT
scripts/_residue_check.sh snapshot > "$before"
python3 tests/run_all.py
scripts/_residue_check.sh check --seit "$before"
