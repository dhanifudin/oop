#!/usr/bin/env bash
# Render every jobsheets/{id,en}/pertemuan-*.md into an A4 PDF under jobsheets/build/.
#
# Usage: ./build.sh              (build all)
#        ./build.sh id/FILE.md   (build a single file, path relative to jobsheets/)
#
# After building, scripts/check-pdf-layout.py verifies that no content
# overlaps or leaves the margins, and the build fails if it does. It needs
# pymupdf (scripts/setup.sh, or uv); without it the check is skipped with a
# warning, except in CI where that is an error.
set -euo pipefail

cd "$(dirname "${BASH_SOURCE[0]}")"
mkdir -p build

PANDOC_OPTS=(
  --pdf-engine=lualatex
  -V papersize=a4
  -V geometry:margin=2cm
  -V mainfont="DejaVu Sans"
  -V monofont="DejaVu Sans Mono"
  -V fontsize=10pt
  -V colorlinks
  --include-in-header=assets/header.tex
  --include-in-header=assets/layout.tex
)

build_one() {
  local src="$1"
  local lang
  local name
  lang="$(basename "$(dirname "$src")")"
  name="$(basename "${src%.md}")"
  echo "==> ${lang}-${name}"
  # --resource-path lets pandoc resolve the markdown's "../assets/..." image
  # references (relative to id/ or en/) even though pandoc itself runs from
  # jobsheets/ so that -o and --include-in-header paths stay simple.
  pandoc "$src" -o "build/${lang}-${name}.pdf" --resource-path=".:$(dirname "$src")" "${PANDOC_OPTS[@]}"
}

check_layout() {
  local venv="../scripts/.venv/bin/python"
  if [ -x "$venv" ] && "$venv" -c "import pymupdf" 2>/dev/null; then
    "$venv" ../scripts/check-pdf-layout.py "$@"
  elif command -v uv >/dev/null 2>&1; then
    uv run --quiet --with pymupdf python3 ../scripts/check-pdf-layout.py "$@"
  elif [ -n "${CI:-}" ]; then
    echo "PDF layout check cannot run: pymupdf is not installed" >&2
    return 1
  else
    echo "WARNING: PDF layout check skipped (run scripts/setup.sh to install pymupdf)" >&2
  fi
}

built=()
if [ "$#" -gt 0 ]; then
  build_one "$1"
  built+=("build/$(basename "$(dirname "$1")")-$(basename "${1%.md}").pdf")
else
  shopt -s nullglob
  for f in id/pertemuan-*.md en/pertemuan-*.md; do
    build_one "$f"
    built+=("build/$(basename "$(dirname "$f")")-$(basename "${f%.md}").pdf")
  done
fi

check_layout "${built[@]}"
