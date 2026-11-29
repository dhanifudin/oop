#!/usr/bin/env bash
# Regenerate the Swing component pictures used by the Meeting 13 to 15 slides.
#
# 1. Compiles the registration-form sources (assets/swing-src/registration-v1
#    and registration-v2) so every snippet shown in the slides is known to
#    compile.
# 2. Runs assets/swing-src/ComponentShots.java, which paints real Swing
#    components into PNG files in headless mode (no X server needed), into
#    assets/screenshots/pertemuan-13/, pertemuan-14/ and pertemuan-15/ (only
#    the p15-reg-* files there; the Meeting 15 jobsheet images are left alone).
#    The Meeting 15 database snippets are checked separately in assets/jdbc-src/.
# 3. Run scripts/render-screenshots.sh (or `make diagrams`) afterwards to copy
#    them into slides/ and jobsheets/.
#
# Manual step on purpose: the PNGs are committed (like the other screenshots),
# so CI does not need a JDK. Needs `java` 17 or newer.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."

tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT

for v in v1 v2; do
  javac -d "$tmp/$v" "assets/swing-src/registration-$v/id/ac/polinema/RegistrationFrame.java"
  echo "==> registration-$v compiles"
done

java -Djava.awt.headless=true assets/swing-src/ComponentShots.java "$tmp/shots" 2>&1 | grep -v '^Fontconfig' || true

for dir in "$tmp"/shots/pertemuan-*/; do
  nn="$(basename "$dir")"
  mkdir -p "assets/screenshots/$nn"
  cp "$dir"*.png "assets/screenshots/$nn/"
done
