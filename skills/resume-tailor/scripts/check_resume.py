#!/usr/bin/env python3
"""Deterministic final check for a tailored resume.

Usage:
    python3 check_resume.py RESUME PROFILE [--pdf RESUME.pdf] [--allow TOKEN ...]

RESUME   .tex, .md or .txt. For .tex only the body (from \\begin{document}) is
         checked, without % comments.
PROFILE  career-profile.md, the single source of facts.

Checks
  1. facts   every number in the resume (dates, %, counts, versions) must also
             appear in the profile. Unmatched numbers fail the check.
  2. style   arrow chains, em/en dashes used as connectors, Chinese semicolons and
             leftover <<PLACEHOLDERS>> fail. Bold in running text is reported as
             a warning (template headings, school names and the author's own
             name in citations are allowed).
  3. pdf     optional: if --pdf is given and `pdftotext` is installed, print the
             extracted text layer so it can be read the way an ATS reads it.

Exit code 0 = pass, 1 = at least one failure. Warnings never fail.
"""
import argparse
import re
import shutil
import subprocess
import sys
from pathlib import Path

NUM = re.compile(r"\d+(?:\.\d+)?")
LATEX_NOISE = [
    re.compile(r"\\(?:fontsize|vspace|hspace|setlength|linespread|arraystretch)\s*(?:\{[^}]*\})+"),
    re.compile(r"\\renewcommand\{[^}]*\}\{[^}]*\}"),
    re.compile(r"\d+(?:\.\d+)?\s*(?:pt|cm|mm|em|ex|in|bp)\b"),
    re.compile(r"\d+(?:\.\d+)?\s*\\(?:textwidth|linewidth|columnwidth|baselineskip)"),
    re.compile(r"\{@\{\}[^\n]*\}"),          # tabular column specs
    re.compile(r"\\textsubscript\{[^}]*\}"),  # CO\textsubscript{2}
    re.compile(r"\\textsuperscript\{[^}]*\}"),
    re.compile(r"\\href\{[^}]*\}"),           # link targets
    re.compile(r"\\(?:IfFileExists|includegraphics)[^\n]*"),
]


def body_of(path: Path) -> list[tuple[int, str]]:
    text = path.read_text(encoding="utf-8")
    lines = text.split("\n")
    start = 0
    if path.suffix == ".tex":
        for i, line in enumerate(lines):
            if "\\begin{document}" in line:
                start = i + 1
                break
    out = []
    for i, line in enumerate(lines[start:], start=start + 1):
        if path.suffix == ".tex":
            line = re.sub(r"(?<!\\)%.*", "", line)  # drop comments, keep \%
        if line.strip():
            out.append((i, line))
    return out


def numbers_in(line: str, latex: bool) -> list[str]:
    if latex:
        for pat in LATEX_NOISE:
            line = pat.sub(" ", line)
    return NUM.findall(line)


def normalise(tok: str) -> str:
    if "." in tok:
        return tok
    return tok.lstrip("0") or "0"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("resume", type=Path)
    ap.add_argument("profile", type=Path)
    ap.add_argument("--pdf", type=Path)
    ap.add_argument("--allow", nargs="*", default=[], help="numbers to accept without a profile match")
    a = ap.parse_args()

    latex = a.resume.suffix == ".tex"
    body = body_of(a.resume)
    profile_text = a.profile.read_text(encoding="utf-8")
    profile_nums = {normalise(t) for t in NUM.findall(profile_text)}
    allowed = {normalise(t) for t in a.allow}

    failures, warnings = [], []

    # 1. facts: numbers
    for ln, line in body:
        for tok in numbers_in(line, latex):
            if normalise(tok) not in profile_nums and normalise(tok) not in allowed:
                failures.append(f"line {ln}: number '{tok}' not found in profile  | {line.strip()[:90]}")

    # 2. style
    rules = [
        ("→", "arrow chain"),
        ("——", "em dash"),
        ("—", "dash used as connector"),
        ("；", "Chinese semicolon"),
        ("<<", "leftover placeholder"),
    ]
    for ln, line in body:
        for mark, name in rules:
            if mark in line and not (mark == "—" and "——" in line):
                failures.append(f"line {ln}: {name} '{mark}'  | {line.strip()[:90]}")
        if not latex and "**" in line:
            warnings.append(f"line {ln}: bold in Markdown text  | {line.strip()[:90]}")
        if latex and "\\textbf{" in line:
            allowed_bold = re.search(r"\\textbf\{[^}]*\}\s*&", line) or re.search(r"\\textbf\{[A-Z][\w\-]*, [A-Z]\.(?: ?[A-Z]\.)*\}", line)
            if not allowed_bold:
                warnings.append(f"line {ln}: \\textbf in running text  | {line.strip()[:90]}")

    # 3. optional text layer
    if a.pdf:
        if shutil.which("pdftotext"):
            txt = subprocess.run(["pdftotext", "-layout", str(a.pdf), "-"], capture_output=True, text=True).stdout
            print("---- PDF text layer (read it the way an ATS would) ----")
            print(txt[:3000])
        else:
            warnings.append("pdftotext not installed: text-layer check skipped (macOS: brew install poppler)")

    for w in warnings:
        print("WARN ", w)
    for f in failures:
        print("FAIL ", f)
    print(f"\n{len(failures)} failure(s), {len(warnings)} warning(s)")
    if failures:
        print("Fix each failure, or if a number is a true fact missing from the profile, add it to the profile first.")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
