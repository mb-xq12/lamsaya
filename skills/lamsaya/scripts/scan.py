"""Flag common signs of an AI generated web page.

Hits are candidates, not verdicts: judge each one.

usage: python -I scan.py <file or folder> [<file or folder> ...]
exit code: 0 when clean, 1 when anything was flagged
"""
import os
import re
import sys

EXTS = {".html", ".htm", ".css", ".scss", ".js", ".jsx", ".ts", ".tsx",
        ".vue", ".svelte", ".astro", ".j2", ".jinja", ".md", ".json"}
SKIP_DIRS = {"node_modules", ".git", ".venv", "venv", "__pycache__", ".next",
             ".vercel", ".firebase"}
SKIP_FILES = {"package-lock.json", "yarn.lock", "pnpm-lock.yaml"}
MAX_BYTES = 3_000_000

CHECKS = [
    ("em dash", re.compile(r"\u2014|&mdash;|&#8212;|&#x2014;", re.I)),
    # a range like "9 am \u2013 6 pm" is correct use, so a digit after the dash is skipped
    ("spaced en dash", re.compile(r"\s(?:\u2013|&ndash;)\s(?!\d)")),
    ("uppercase text", re.compile(
        r"text-transform\s*:\s*uppercase"
        r"|class(?:Name)?\s*=\s*[\"'][^\"']*\buppercase\b", re.I)),
    ("pill radius", re.compile(
        r"border-radius\s*:\s*(?:[4-9]\d|\d{3,})px"
        r"|border-radius\s*:\s*\d{2,}r?em|\brounded-full\b", re.I)),
    ("gradient", re.compile(
        r"\b(?:repeating-)?(?:linear|radial|conic)-gradient\("
        r"|\bbg-gradient-to-|\bbg-linear-to-", re.I)),
    ("pulsing animation", re.compile(
        r"@keyframes\s+[\w-]*(?:pulse|ping|blink)|\banimate-(?:pulse|ping)\b",
        re.I)),
    ("numbered dot label", re.compile(
        r"\b0\d\s*[\u00b7\u2022]\s*\w|\b[A-Z]{2,}\s*\u00b7\s*[A-Z0-9]{2,}\b")),
    ("cliche word", re.compile(
        r"\b(?:dive into|delve|unlock|unleash|seamless(?:ly)?|elevate|empower"
        r"|cutting[- ]edge|robust|innovative|game[- ]changer|revolutionary"
        r"|crafted with)\b", re.I)),
]

LETTER_SPACING = re.compile(r"letter-spacing\s*:\s*(-?[0-9.]+)\s*(em|rem|px)", re.I)
TW_TRACKING = re.compile(r"\btracking-(?:wide|wider|widest|\[[^\]]+\])")
RTL_HINT = re.compile(r"dir\s*=\s*[\"']?rtl|\[dir=[\"']?rtl|lang\s*=\s*[\"']?ar\b"
                      r"|:lang\(ar\)|[\u0600-\u06ff]")
# an RTL rule that resets tracking means Arabic text is already covered
RTL_RESET = re.compile(r"(?:dir=[\"']?rtl|:lang\(ar\))[^{]*\{[^}]*"
                       r"letter-spacing\s*:\s*(?:0[a-z]*|normal)\s*[;}!]", re.I)


def files_under(path):
    if os.path.isfile(path):
        yield path
        return
    for root, dirs, names in os.walk(path):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for name in names:
            if name in SKIP_FILES or ".min." in name:
                continue
            if os.path.splitext(name)[1].lower() in EXTS:
                yield os.path.join(root, name)


def snippet(line, start, end):
    a, b = max(0, start - 40), min(len(line), end + 40)
    text = line[a:b].strip()
    return ("..." if a else "") + text + ("..." if b < len(line) else "")


def scan_file(path):
    if os.path.getsize(path) > MAX_BYTES:
        return []
    with open(path, encoding="utf-8", errors="ignore") as f:
        text = f.read()
    rtl = bool(RTL_HINT.search(text)) and not RTL_RESET.search(text)
    hits = []
    for n, line in enumerate(text.splitlines(), 1):
        for name, rx in CHECKS:
            for m in rx.finditer(line):
                hits.append((n, name, snippet(line, m.start(), m.end())))
        for m in LETTER_SPACING.finditer(line):
            value, unit = float(m.group(1)), m.group(2).lower()
            if value == 0:
                continue
            wide = value >= (1 if unit == "px" else 0.04)
            if rtl:
                hits.append((n, "letter-spacing on RTL page",
                             snippet(line, m.start(), m.end())))
            elif wide:
                hits.append((n, "wide letter-spacing",
                             snippet(line, m.start(), m.end())))
        for m in TW_TRACKING.finditer(line):
            hits.append((n, "wide letter-spacing", snippet(line, m.start(), m.end())))
    return hits


def main(argv):
    if not argv:
        print(__doc__.strip())
        return 2
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    counts = {}
    for target in argv:
        if not os.path.exists(target):
            print(f"not found: {target}")
            continue
        for path in files_under(target):
            for n, name, text in scan_file(path):
                counts[name] = counts.get(name, 0) + 1
                print(f"{path}:{n}  [{name}]  {text}")
    if not counts:
        print("clean: nothing flagged")
        return 0
    print()
    for name, c in sorted(counts.items(), key=lambda kv: -kv[1]):
        print(f"{c:5d}  {name}")
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
