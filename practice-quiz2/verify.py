#!/usr/bin/env python3
"""Verify a practice-quiz2 version end to end, locally.

For one version (for example laundry) this generates the student repo into a
work folder, then runs the REAL Maven tests against several variants and scores
the groups exactly as the GitHub workflow would (a group earns its points only
when every test in its class passes):

  stub          the repo as students get it         -> no group may pass
  reference     the reference solution              -> must score 100
  alternatives  other valid solutions               -> must score 100
  mutants       solutions with one typical mistake  -> must lose exactly the
                groups listed in the mutant's expect.json
  progress      realistic partial work (files left as stubs or missing) ->
                must score the "score" in its expect.json

Reference solutions and mutants live in solutions/<slug>/ and are git-ignored
(the repo is public, so answers must never be committed).

Usage:
    python3 -I verify.py laundry --work /path/to/scratch
"""
import argparse
import json
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import generate  # noqa: E402


def run_variant(base, work, name, overlays, cfg, omit=()):
    target = work / name
    if target.exists():
        shutil.rmtree(target)
    shutil.copytree(base, target, ignore=shutil.ignore_patterns(".git", "target"))
    src = target / "src/main/java" / cfg["PKG_PATH"]
    for overlay in overlays:
        for f in sorted(Path(overlay).glob("*.java")):
            if f.name in omit:
                continue
            shutil.copy(f, src / f.name)
    proc = subprocess.run(
        ["mvn", "-q", "-o", "test", "-Dsurefire.failIfNoSpecifiedTests=false"],
        cwd=target,
        capture_output=True,
        text=True,
    )
    compiled = "COMPILATION ERROR" not in proc.stdout + proc.stderr
    return target, compiled


def group_results(target, groups, cfg, compiled):
    results = {}
    reports = target / "target/surefire-reports"
    for g in groups:
        ok = False
        detail = "no report"
        report = reports / f"TEST-{cfg['PKG']}.{g['class']}.xml"
        if compiled and report.exists():
            root = ET.parse(report).getroot()
            tests = int(root.get("tests", 0))
            bad = int(root.get("failures", 0)) + int(root.get("errors", 0)) + int(root.get("skipped", 0))
            ok = tests > 0 and bad == 0
            detail = f"{tests - bad}/{tests} tests"
        elif not compiled:
            detail = "compile error"
        results[g["class"]] = (ok, detail)
    return results


def score(groups, results):
    return sum(g["points"] for g in groups if results[g["class"]][0])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("slug")
    parser.add_argument("--work", required=True, help="scratch folder for generated copies")
    parser.add_argument("--only", help="run only this variant name")
    args = parser.parse_args()

    work = Path(args.work).resolve()
    work.mkdir(parents=True, exist_ok=True)
    base = work / "base"
    cfg, groups = generate.generate(args.slug, base)

    sol = HERE / "solutions" / args.slug
    reference = sol / "reference"
    if not reference.is_dir():
        print(f"No reference solution at {reference}")
        return 2

    variants = [("stub", [], "stub"), ("reference", [reference], "reference")]
    for kind in ("alternatives", "mutants", "progress"):
        d = sol / kind
        if d.is_dir():
            for sub in sorted(p for p in d.iterdir() if p.is_dir()):
                prefix = {"alternatives": "alternative", "mutants": "mutant", "progress": "progress"}[kind]
                variants.append((f"{prefix}-{sub.name}", [reference, sub], f"{prefix}:{sub.name}"))

    failures = 0
    for name, overlays, label in variants:
        if args.only and name != args.only:
            continue
        omit = ()
        if name.startswith("progress-"):
            expect_file = overlays[1] / "expect.json"
            omit = tuple(json.loads(expect_file.read_text(encoding="utf-8")).get("omit", []))
        target, compiled = run_variant(base, work, name, overlays, cfg, omit)
        results = group_results(target, groups, cfg, compiled)
        total = score(groups, results)
        lost = [g["class"] for g in groups if not results[g["class"]][0]]
        print(f"\n== {name}: {total}/100 " + ("" if compiled else "(COMPILE ERROR)"))
        if name == "stub":
            passing = [c for c in results if results[c][0]]
            print("   groups passing at stub:", passing or "none")
            if passing:
                failures += 1
                print("   FAIL: no group may pass on the unmodified stub")
        elif name == "reference" or name.startswith("alternative-"):
            if total != 100:
                failures += 1
                print("   FAIL: must score 100. Lost:", lost)
                for c in lost:
                    print("     ", c, results[c][1])
        elif name.startswith("progress-"):
            expect = json.loads((overlays[1] / "expect.json").read_text(encoding="utf-8"))
            print("   lost groups:", lost)
            if total != expect["score"]:
                failures += 1
                print(f"   FAIL: expected {expect['score']}/100")
        else:
            expect_file = overlays[1] / "expect.json"
            expect = json.loads(expect_file.read_text(encoding="utf-8")) if expect_file.exists() else {}
            want = sorted(expect.get("loses", []))
            got = sorted(lost)
            print("   lost groups:", got)
            if want != got:
                failures += 1
                print("   FAIL: expected to lose exactly:", want)

    print("\nRESULT:", "all checks passed" if failures == 0 else f"{failures} check(s) failed")
    return 0 if failures == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
