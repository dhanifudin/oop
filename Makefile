# Build entry point for RTI253007/RTI253008 course materials.
#
# Usage:
#   make            build everything (diagrams, illustrations, code images, all PDFs)
#   make pdf        same as above
#   make slides     just rebuild slide decks (PDF + navigable web/HTML)
#   make jobsheets  just rebuild jobsheet PDFs
#   make diagrams   just re-render UML diagrams + SVG illustrations
#   make swing-shots  repaint the Swing component pictures for Meetings 13-14 (needs java)
#   make images     just regenerate jobsheet code-snippet images
#   make checkpoints  regenerate code/bank-mini/pertemuan-NN/ snapshots
#   make zips       zip each checkpoint's PREVIOUS meeting as a starter into
#                   code/bank-mini-zips/pertemuan-NN-starter.zip
#   make setup      create the Python venv used by the image-rendering scripts
#   make clean      remove build/ output directories (source files untouched)
#
# See CLAUDE.md for the full asset pipeline and conventions.

.PHONY: all pdf slides jobsheets diagrams swing-shots images checkpoints zips setup clean

all: pdf

pdf:
	./scripts/render-all.sh

slides:
	./slides/build.sh

jobsheets:
	./jobsheets/build.sh

diagrams:
	./scripts/render-uml.sh
	./scripts/render-illustrations.sh
	./scripts/render-screenshots.sh

swing-shots:
	./scripts/render-swing.sh

images: diagrams
	./scripts/.venv/bin/python scripts/gen-manifest.py
	./scripts/.venv/bin/python scripts/render-code.py jobsheets/assets/code/manifest.tsv

checkpoints:
	./scripts/.venv/bin/python scripts/build-checkpoints.py

zips: checkpoints
	python3 scripts/gen-checkpoint-zips.py

setup:
	./scripts/setup.sh

clean:
	rm -rf slides/build slides/build-html jobsheets/build
	rm -rf code/bank-mini code/bank-mini-zips
