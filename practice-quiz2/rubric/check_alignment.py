#!/usr/bin/env python3
"""Check that the oral questions match the case study students actually get.

For laundry and ride:
  1. Every identifier in backticks in a question, follow-up or answer must exist
     in the generated student repo (src/main) or be a Java keyword/API word.
     Names that the questions say are absent (the id setter) must really be
     absent, and a class that only exists in the tests (the extra subclass)
     must be flagged "belum ada di kodemu".
  2. Every autograder group in blueprint/groups.json must be probed by at least
     one oral question (the map below), and the question text must contain the
     keyword that proves it.

Needs the generated repos (python3 -I generate.py <slug>) and soal_data.py.

Usage: python3 -I rubric/check_alignment.py
"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import soal_data  # noqa: E402

REPOS = HERE.parent.parent.parent  # .../polinema
TOKEN = re.compile(r"[A-Za-z_][A-Za-z0-9_]*")
BACKTICK = re.compile(r"`([^`]+)`")
ALLOW = {
    "private", "final", "abstract", "new", "extends", "implements", "instanceof", "throw", "throws",
    "catch", "try", "if", "else", "for", "null", "true", "false", "get", "put", "List", "Map",
    "ArrayList", "HashMap", "NullPointerException", "double", "String", "int", "class", "interface",
    "void", "return", "public",
}

# raw group class (from groups.json) -> [(concept, variant, keyword template)]
COVERAGE = {
    "{{ENTITY}}ConstructorGetterTest": [(1, "B", "constructor")],
    "{{ENTITY}}EncapsulationTest": [(1, "A", "private")],
    "SubclassStructureTest": [(2, "A", "{{SUB1}}")],
    "{{SUB1}}PriceTest": [(2, "A", "{{PRICE_METHOD}}")],
    "{{SUB2}}PriceTest": [(2, "A", "{{SUB2}}")],
    "AbilityInterfaceTest": [(2, "B", "{{ABILITY}}")],
    "AbstractAndInterfaceRulesTest": [(2, "A", "abstract"), (2, "B", "implements")],
    "TotalPriceTest": [(3, "A", "{{TOTAL_PRICE}}")],
    "TotalAbilityTest": [(3, "A", "instanceof")],
    "ValidateTest": [(3, "B", "validate")],
    "IsAcceptableTest": [(3, "B", "isAcceptable")],
    "DeskAddCountTest": [(4, "A", "List")],
    "DeskFindByIdTest": [(4, "B", "findById")],
    "DeskFindMissingTest": [(4, "A", "null")],
    "DeskOrderTest": [(4, "A", "urutan")],
    "DeskCollectionsTest": [(4, "A", "Map"), (4, "B", "Map")],
    "DeskInterfaceTest": [(5, "A", "{{PRINTER}}")],
    "CheckoutUsesPrinterTest": [(5, "A", "{{PRINTER}}")],
    "DeskPrintsNothingTest": [(5, "B", "SRP")],
    "NewSubclassNoChangeTest": [(5, "B", "OCP")],
    "SubstitutionTest": [(5, "B", "LSP")],
    "NoConcretePrinterTest": [(5, "A", "{{CONSOLE}}")],
}


def main():
    groups = json.loads((HERE.parent / "blueprint" / "groups.json").read_text(encoding="utf-8"))
    problems = []

    raw_names = {g["class"] for g in groups}
    for missing in sorted(raw_names - set(COVERAGE)):
        problems.append(f"autograder group {missing} has no oral question in COVERAGE")
    for extra in sorted(set(COVERAGE) - raw_names):
        problems.append(f"COVERAGE lists {extra}, which is not in groups.json")

    for slug in ("laundry", "ride"):
        cfg = soal_data.load_config(slug)
        repo = REPOS / f"oop-quiz2-{slug}"
        main_dir = repo / "src" / "main" / "java"
        if not main_dir.exists():
            problems.append(f"{slug}: generated repo not found at {repo} (run generate.py {slug})")
            continue
        corpus = "\n".join(p.read_text(encoding="utf-8") for p in main_dir.rglob("*.java"))
        known = set(TOKEN.findall(corpus))
        tests = "\n".join(p.read_text(encoding="utf-8") for p in (repo / "src" / "test").rglob("*.java"))
        absent = {cfg["ENTITY_ID_SETTER"]}
        test_only = {cfg["EXTRA_SUB"]}
        for name in absent:
            if name in known:
                problems.append(f"{slug}: {name} is said to be absent but exists in src/main")
        for name in test_only:
            if name in known or name not in tests:
                problems.append(f"{slug}: {name} should exist only in the tests")

        texts = {}
        for n, (code, _title) in enumerate(soal_data.CONCEPTS, 1):
            for variant in ("A", "B"):
                q = soal_data.question(slug, n, variant, cfg)
                texts[(n, variant)] = " ".join(q.values())
                for field, text in q.items():
                    for chunk in BACKTICK.findall(text):
                        for token in TOKEN.findall(chunk):
                            if token in known or token in ALLOW or token in absent:
                                continue
                            if token in test_only and "belum ada" in texts[(n, variant)]:
                                continue
                            problems.append(f"{slug} K{n}{variant} {field}: `{token}` is not in the case study")

        for raw, claims in COVERAGE.items():
            for n, variant, keyword in claims:
                kw = soal_data.render(keyword, cfg)
                if kw not in texts[(n, variant)]:
                    problems.append(f"{slug}: {raw} claims K{n}{variant}, but the text lacks '{kw}'")

        print(f"{slug}: checked {len(texts)} question variants against {len(known)} names in src/main")

    print("\nOral question coverage of the 22 autograder groups:")
    print(f"{'group':36} questions")
    for g in groups:
        claims = ", ".join(f"K{n}{v}" for n, v, _ in COVERAGE.get(g["class"], []))
        label = g["class"].replace("{{ENTITY}}", "Entity").replace("{{SUB1}}", "Sub1").replace("{{SUB2}}", "Sub2")
        print(f"{label:36} {claims or 'NONE'}")

    if problems:
        print("\nPROBLEMS:")
        for p in problems:
            print(" -", p)
        return 1
    print("\nRESULT: questions align with the case study")
    return 0


if __name__ == "__main__":
    sys.exit(main())
