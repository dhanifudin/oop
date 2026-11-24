#!/usr/bin/env bash
# Build the Kuis 2 practice rubric outputs under practice-quiz2/rubric/build/:
#   rubrik.pdf            rubric (RPS style), safe to share
#   panduan-penguji.pdf   examiner guide with expected answers (keep private)
#   nilai-kuis2.xlsx      grading sheet (formulas)
#
# Usage: ./build.sh
#        ROSTER=/path/to/class-list.xlsx ./build.sh   (fills NIM and Nama; names stay in build/, git-ignored)
# Needs: pandoc, lualatex, and uv (openpyxl is fetched on the fly, not installed).
set -euo pipefail

cd "$(dirname "${BASH_SOURCE[0]}")"
mkdir -p build

PANDOC_OPTS=(
  --pdf-engine=lualatex
  -V papersize=a4
  -V geometry:margin=1.8cm
  -V mainfont="DejaVu Sans"
  -V monofont="DejaVu Sans Mono"
  -V fontsize=10pt
  -V colorlinks
  --include-in-header=../../jobsheets/assets/header.tex
)

echo "==> alignment check"
python3 -I check_alignment.py | tail -1

echo "==> rubrik.pdf"
pandoc rubrik.md -o build/rubrik.pdf "${PANDOC_OPTS[@]}" -V geometry:landscape

echo "==> panduan-penguji.pdf"
python3 -I build_guide.py
pandoc panduan-penguji.md -o build/panduan-penguji.pdf "${PANDOC_OPTS[@]}"

echo "==> nilai-kuis2.xlsx"
uv run --quiet --with openpyxl python3 -I build_sheet.py --out build/nilai-kuis2.xlsx ${ROSTER:+--roster "$ROSTER"}
