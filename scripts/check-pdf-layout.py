#!/usr/bin/env python3
"""Fail if a rendered PDF has overlapping content or content outside its margins.

Measures every page instead of relying on eyeballing:
  - text or images that leave the page margins (the usual cause is a long
    monospace identifier running into the right margin or off the page),
  - words drawn on top of other words,
  - words drawn on top of images, and images on top of images.

Usage: check-pdf-layout.py [--margin-cm 2] FILE.pdf [FILE.pdf ...]
Exit status 1 if any issue is found. Needs pymupdf (scripts/setup.sh).
"""
import argparse
import sys
from pathlib import Path

import pymupdf

TOL = 2.0  # points; rounding noise
TOL_RIGHT = 6.0  # punctuation may hang about 3 pt into the margin (microtype)
TOL_BOTTOM = 4.0  # descenders of the last line


def overlap(a, b):
    """Width and height of the intersection of two (x0, y0, x1, y1) boxes."""
    return min(a[2], b[2]) - max(a[0], b[0]), min(a[3], b[3]) - max(a[1], b[1])


def check_page(page, margin):
    width, height = page.rect.width, page.rect.height
    words = page.get_text("words")
    images = [tuple(info["bbox"]) for info in page.get_image_info()]

    for w in words:
        if w[2] > width - margin + TOL_RIGHT or w[0] < margin - TOL:
            yield f"text outside the side margin: {w[4]!r} (x {w[0]:.0f} to {w[2]:.0f} pt)"
        # the page number sits below the text block on purpose
        if w[3] > height - margin + TOL_BOTTOM and not w[4].isdigit():
            yield f"text below the bottom margin: {w[4]!r}"

    by_top = sorted(words, key=lambda w: w[1])
    for i, a in enumerate(by_top):
        for b in by_top[i + 1:]:
            if b[1] > a[3]:
                break
            x, y = overlap(a, b)
            if x > 1.0 and y > 0.45 * min(a[3] - a[1], b[3] - b[1]):
                yield f"text overlaps text: {a[4]!r} and {b[4]!r}"

    for i, img in enumerate(images):
        if (img[2] > width - margin + TOL or img[0] < margin - TOL
                or img[3] > height - margin + TOL or img[1] < margin - TOL):
            yield f"image outside the margins at {[round(v) for v in img]}"
        for w in words:
            x, y = overlap(img, w)
            if x > 1.0 and y > 1.5:
                yield f"text overlaps an image: {w[4]!r}"
        for other in images[i + 1:]:
            x, y = overlap(img, other)
            if x > 1.0 and y > 1.0:
                yield "image overlaps another image"


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--margin-cm", type=float, default=2.0)
    parser.add_argument("files", nargs="+")
    args = parser.parse_args()
    margin = args.margin_cm / 2.54 * 72

    total = 0
    for name in args.files:
        with pymupdf.open(name) as doc:
            for number, page in enumerate(doc, 1):
                for issue in check_page(page, margin):
                    print(f"{Path(name).name} p{number}: {issue}")
                    total += 1
    if total:
        print(f"PDF layout check: {total} issue(s) in {len(args.files)} file(s)")
        return 1
    print(f"PDF layout check: {len(args.files)} file(s), no overlap or overflow")
    return 0


if __name__ == "__main__":
    sys.exit(main())
