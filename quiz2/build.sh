#!/usr/bin/env bash
# Render every quiz2/<version>.md (question sheet) and quiz2/<version>-key.md
# (answer key) into an A4 PDF under quiz2/build/, with the same pandoc options
# as jobsheets/build.sh. Placeholders like <!--CODE:a/Parking.java--> are
# expanded into numbered code blocks first (see expand.py).
#
# Usage: ./build.sh            (build all)
#        ./build.sh a.md       (build one file)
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
  --include-in-header=../jobsheets/assets/header.tex
  --include-in-header=code-font.tex
)

build_one() {
  local src="$1"
  local name="${src%.md}"
  echo "==> ${name}"
  python3 -I expand.py "$src" "build/${name}.md"
  pandoc "build/${name}.md" -o "build/${name}.pdf" "${PANDOC_OPTS[@]}"
}

if [ "$#" -gt 0 ]; then
  build_one "$1"
else
  for f in *.md; do
    build_one "$f"
  done
fi
