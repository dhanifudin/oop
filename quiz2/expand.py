#!/usr/bin/env python3
"""Expand <!--CODE:path--> and <!--CODEPLAIN:path--> placeholders in a quiz2
Markdown file into fenced Java blocks (CODE adds line numbers), reading the
source files from quiz2/. Usage: expand.py in.md out.md"""
import re
import sys
from pathlib import Path

base = Path(__file__).resolve().parent
src = Path(sys.argv[1]).read_text(encoding="utf-8")


def block(kind):
    def repl(match):
        code = (base / match.group(1)).read_text(encoding="utf-8").rstrip("\n")
        attrs = "{.java .numberLines}" if kind == "CODE" else "java"
        return f"```{attrs}\n{code}\n```"
    return repl


for kind in ("CODEPLAIN", "CODE"):
    src = re.sub(rf"<!--{kind}:([^>]+?)-->", block(kind), src)

Path(sys.argv[2]).write_text(src, encoding="utf-8")
