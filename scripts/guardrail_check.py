#!/usr/bin/env python3
"""Fail if any repository file contains a blocked brand, price, phone, or method term.

Scans every tracked-style file under the repository root except this script and .git.
Exit code 0 = clean, 1 = at least one hit.
"""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
SELF = pathlib.Path(__file__).resolve()
SKIP_DIRS = {".git", "__pycache__", ".venv"}

PATTERNS = [
    ("brand", re.compile(r"knock[\s_-]*fiber", re.I)),
    ("brand", re.compile(r"\brclx\b", re.I)),
    ("brand", re.compile(r"\bzito\b", re.I)),
    ("brand", re.compile(r"fiber[\s_-]*pitch", re.I)),
    ("price symbol", re.compile(r"\$")),
    ("phone", re.compile(r"850[\s.\-]*688[\s.\-]*4479")),
    ("method term", re.compile(r"geo[\s_-]*optimi[sz]ation", re.I)),
    ("method term", re.compile(r"llms(\.|-|_)?(full\.)?txt", re.I)),
    ("method term", re.compile(r"seo[\s_-]*playbook", re.I)),
    ("person", re.compile(r"grayson", re.I)),
]

def files():
    for p in sorted(ROOT.rglob("*")):
        if not p.is_file() or p.resolve() == SELF:
            continue
        if any(part in SKIP_DIRS for part in p.relative_to(ROOT).parts):
            continue
        yield p

def main():
    hits, scanned = [], 0
    for p in files():
        scanned += 1
        try:
            text = p.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            text = p.read_bytes().decode("latin-1")
        for n, line in enumerate(text.splitlines(), 1):
            for label, rx in PATTERNS:
                for m in rx.finditer(line):
                    hits.append(f"{p.relative_to(ROOT)}:{n}: {label}: {m.group(0)!r}")
    if hits:
        print("Guardrail check FAILED:")
        print("\n".join(hits))
        return 1
    print(f"Guardrail check passed: {scanned} files scanned, 0 hits.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
