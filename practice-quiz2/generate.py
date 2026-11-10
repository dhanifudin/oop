#!/usr/bin/env python3
"""Generate a student template repo for the Kuis 2 practice quiz.

Reads versions/<slug>.json and the shared blueprint/ templates, and writes a
Maven + JUnit 5 + GitHub Classroom autograding repo (same mechanics as
../oop-quiz) to ../oop-quiz2-<slug>/ (or --out DIR).

Usage:
    python3 -I generate.py laundry
    python3 -I generate.py laundry --out /tmp/somewhere
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
BLUEPRINT = HERE / "blueprint"
PLACEHOLDER = re.compile(r"\{\{([A-Z0-9_]+)\}\}")

# blueprint/main template -> output file name template
MAIN_FILES = {
    "Entity.java.tmpl": "{{ENTITY}}.java",
    "Base.java.tmpl": "{{BASE}}.java",
    "Ability.java.tmpl": "{{ABILITY}}.java",
    "Exception.java.tmpl": "{{EXC}}.java",
    "Printer.java.tmpl": "{{PRINTER}}.java",
    "Console.java.tmpl": "{{CONSOLE}}.java",
    "Calculator.java.tmpl": "{{CALC}}.java",
    "Desk.java.tmpl": "{{DESK}}.java",
    "Main.java.tmpl": "Main.java",
}


def load_config(slug):
    cfg = json.loads((HERE / "versions" / f"{slug}.json").read_text(encoding="utf-8"))
    entity = cfg["ENTITY"]
    cfg["ENTITY_VAR"] = entity[0].lower() + entity[1:]
    cfg["PKG_PATH"] = cfg["PKG"].replace(".", "/")
    cfg["ARTIFACT"] = cfg["REPO"]
    return cfg


def render(text, cfg, where=""):
    def sub(match):
        key = match.group(1)
        if key not in cfg:
            raise KeyError(f"placeholder {{{{{key}}}}} has no value in the version config ({where})")
        return str(cfg[key])

    return PLACEHOLDER.sub(sub, text)


def kebab(class_name):
    name = re.sub(r"Test$", "", class_name)
    return re.sub(r"(?<!^)(?=[A-Z])", "-", name).lower()


def test_template_name(group_class_template):
    """CustomerConstructorGetterTest -> EntityConstructorGetterTest.java.tmpl"""
    name = group_class_template
    name = name.replace("{{ENTITY}}", "Entity").replace("{{SUB1}}", "Sub1").replace("{{SUB2}}", "Sub2")
    return f"{name}.java.tmpl"


def load_groups(cfg):
    raw = json.loads((BLUEPRINT / "groups.json").read_text(encoding="utf-8"))
    groups = []
    for item in raw:
        groups.append(
            {
                "stage": item["stage"],
                "class": render(item["class"], cfg, "groups.json"),
                "template": test_template_name(item["class"]),
                "name": render(item["name"], cfg, "groups.json"),
                "points": item["points"],
            }
        )
    for g in groups:
        g["id"] = "test-" + kebab(g["class"])
    ids = [g["id"] for g in groups]
    assert len(ids) == len(set(ids)), "duplicate workflow ids"
    assert sum(g["points"] for g in groups) == 100, "points must add up to 100"
    return groups


STAGE_NAMES = {
    "id": {
        1: "Pemanasan: class dan enkapsulasi",
        2: "Kelas abstrak dan interface (Pertemuan 9)",
        3: "Polimorfisme dan exception (Pertemuan 10)",
        4: "Collections (Pertemuan 11)",
        5: "SOLID (Pertemuan 11)",
    },
    "en": {
        1: "Warm-up: class and encapsulation",
        2: "Abstract class and interface (Meeting 9)",
        3: "Polymorphism and exceptions (Meeting 10)",
        4: "Collections (Meeting 11)",
        5: "SOLID (Meeting 11)",
    },
}


def add_readme_values(cfg, groups):
    """Values computed from the groups and rates, used by the README templates."""
    for lang in ("id", "en"):
        head = (
            "| # | Kelompok tes | Tahap | Poin |" if lang == "id" else "| # | Test group | Stage | Points |"
        )
        rows = [head, "|---|---|---|---:|"]
        for i, g in enumerate(groups, 1):
            rows.append(f"| {i} | {g['name']} | {g['stage']} | {g['points']} |")
        rows.append(f"| | **{'Total' if lang == 'id' else 'Total'}** | | **100** |")
        cfg[f"GRADING_TABLE_{lang.upper()}"] = "\n".join(rows)
        sub = []
        for n in range(1, 6):
            pts = sum(g["points"] for g in groups if g["stage"] == n)
            sub.append(f"| {n} | {STAGE_NAMES[lang][n]} | {pts} |")
        label = "| Tahap | Isi | Poin |" if lang == "id" else "| Stage | Topic | Points |"
        cfg[f"STAGE_TABLE_{lang.upper()}"] = "\n".join([label, "|---|---|---:|"] + sub)
    for n in range(1, 6):
        classes = ",".join(g["class"] for g in groups if g["stage"] == n)
        cfg[f"STAGE{n}_CMD"] = f'mvn test -Dtest="{classes}"'
        cfg[f"STAGE{n}_POINTS"] = str(sum(g["points"] for g in groups if g["stage"] == n))
    p1 = 5 * float(cfg["RATE1"])
    p2 = 5 * float(cfg["RATE2"])
    cfg["DEMO_PRICE1"] = str(p1)
    cfg["DEMO_PRICE2"] = str(p2)
    cfg["DEMO_FEE"] = str(float(cfg["ABILITY_FEE"]))
    cfg["DEMO_TOTAL"] = str(p1 + p2)
    cfg["DEMO_LINE"] = f"{cfg['PRINT_LABEL']} L1: Rp {p1}"
    cfg["GROUP_COUNT"] = str(len(groups))
    cfg["OVER_VALUE"] = str(int(cfg["MAXV"]) + 5)
    cfg["EXC_EXAMPLE"] = f"{cfg['EXC_MSG']}{cfg['OVER_VALUE']}.0"
    cfg["LOWER_TARGET"] = str(sum(g["points"] for g in groups if g["stage"] <= 3))


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def make_workflow(groups):
    lines = [
        "name: Autograding Tests",
        "",
        "on:",
        "  push:",
        "  workflow_dispatch:",
        "",
        "permissions:",
        "  checks: write",
        "  actions: read",
        "  contents: read",
        "",
        "jobs:",
        "  run-autograding-tests:",
        "    runs-on: ubuntu-latest",
        "    steps:",
        "      - uses: actions/checkout@v4",
        "",
        "      - uses: actions/setup-java@v4",
        "        with:",
        "          distribution: temurin",
        "          java-version: '17'",
        "          cache: maven",
        "",
    ]
    for g in groups:
        lines += [
            f"      - name: {g['name']}",
            f"        id: {g['id']}",
            "        uses: classroom-resources/autograding-command-grader@v1",
            "        with:",
            f"          test-name: {g['name']}",
            f"          command: mvn -q test -Dtest={g['class']} -DfailIfNoTests=true",
            "          timeout: 10",
            f"          max-score: {g['points']}",
            "",
        ]
    lines += [
        "      - name: Autograding Reporter",
        "        uses: classroom-resources/autograding-grading-reporter@v1",
        "        env:",
    ]
    for g in groups:
        lines.append(f"          {g['id'].upper()}_RESULTS: \"${{{{ steps.{g['id']}.outputs.result }}}}\"")
    lines += [
        "        with:",
        "          runners: " + ",".join(g["id"] for g in groups),
        "",
    ]
    return "\n".join(lines)


def render_diagram(puml_path):
    """Render a .puml to a PNG next to it with plantuml (skipped if not installed)."""
    exe = shutil.which("plantuml")
    if not exe:
        print(f"  (plantuml not found, skipped {puml_path.name})")
        return
    subprocess.run(
        [exe, "-tpng", "-DPLANTUML_LIMIT_SIZE=8192", str(puml_path)],
        check=True,
        env={"JDK_JAVA_OPTIONS": "-DPLANTUML_LIMIT_SIZE=8192", "PATH": "/usr/bin:/bin:" + str(Path(exe).parent)},
    )


def generate(slug, out_dir):
    cfg = load_config(slug)
    groups = load_groups(cfg)
    add_readme_values(cfg, groups)
    out = out_dir

    # Remove generated paths only; keep .git so the repo history survives regeneration.
    for rel in ("src", "docs", ".github", "pom.xml", ".gitignore", "README.md", "README.id.md"):
        target = out / rel
        if target.is_dir():
            shutil.rmtree(target)
        elif target.exists():
            target.unlink()
    out.mkdir(parents=True, exist_ok=True)

    write(out / "pom.xml", render((BLUEPRINT / "pom.xml.tmpl").read_text(encoding="utf-8"), cfg, "pom"))
    write(out / ".gitignore", (BLUEPRINT / "gitignore.tmpl").read_text(encoding="utf-8"))

    main_dir = out / "src/main/java" / cfg["PKG_PATH"]
    for tmpl, name_tmpl in MAIN_FILES.items():
        text = render((BLUEPRINT / "main" / tmpl).read_text(encoding="utf-8"), cfg, tmpl)
        write(main_dir / render(name_tmpl, cfg), text)

    test_dir = out / "src/test/java" / cfg["PKG_PATH"]
    support = render((BLUEPRINT / "test" / "TestSupport.java.tmpl").read_text(encoding="utf-8"), cfg, "TestSupport")
    write(test_dir / "TestSupport.java", support)
    for g in groups:
        text = render((BLUEPRINT / "test" / g["template"]).read_text(encoding="utf-8"), cfg, g["template"])
        write(test_dir / f"{g['class']}.java", text)

    write(out / ".github/workflows/autograding.yml", make_workflow(groups))

    for tmpl in sorted((BLUEPRINT / "docs").glob("*.tmpl")):
        name = tmpl.name[: -len(".tmpl")]
        target = out / "docs" / name
        write(target, render(tmpl.read_text(encoding="utf-8"), cfg, tmpl.name))
        if name.endswith(".puml"):
            render_diagram(target)

    for readme in ("README.id.md", "README.md"):
        tmpl = BLUEPRINT / f"{readme}.tmpl"
        if tmpl.exists():
            write(out / readme, render(tmpl.read_text(encoding="utf-8"), cfg, readme))

    if not (out / ".git").exists():
        subprocess.run(["git", "init", "-q", "-b", "main"], cwd=out, check=True)

    (out / "docs").mkdir(exist_ok=True)
    return cfg, groups


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("slug", help="version name, for example laundry")
    parser.add_argument("--out", help="output directory (default: ../oop-quiz2-<slug>)")
    args = parser.parse_args()
    out_dir = Path(args.out) if args.out else HERE.parent.parent / f"oop-quiz2-{args.slug}"
    cfg, groups = generate(args.slug, out_dir.resolve())
    print(f"Generated {cfg['REPO']}: {len(groups)} test groups, {sum(g['points'] for g in groups)} points -> {out_dir}")


if __name__ == "__main__":
    sys.exit(main())
