"""Flag common signs of an AI generated web page.

Hits are candidates, not verdicts: judge each one. A page that declares its style
(<meta name="lamsaya-style" content="y2k">, see references/styles.md) is not flagged for
what that style uses on purpose.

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
TEXT_ONLY = {".md", ".json"}           # words people read; code inside them is an example, not a page
STYLE = {"uppercase text", "pill radius", "gradient", "pulsing animation"}
# a round photo, an avatar, a dot or a switch is meant to be round
ROUND_THING = re.compile(r"avatar|<img|\bimg\b|photo|profile|icon|\bdot\b|circle|spinner|radio|toggle|switch|knob|thumb|badge-dot|status", re.I)
RANGE_WORD = re.compile(r"(?:mon|tues|wednes|thurs|fri|satur|sun)day\s*$|(?:jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.?\s*$", re.I)
HINT = {"pill radius": "fine on avatars, round photos and dots",
        "gradient": "fine for shadows, fades over photos and stripes; not on buttons, boxes or text",
        "cliche word": "fine when it is the plain word for the thing",
        "uppercase text": "fine for short codes and real abbreviations"}
MAX_BYTES = 3_000_000
DECLARED = re.compile(r"<meta[^>]+name\s*=\s*[\"']lamsaya-style[\"'][^>]*content\s*=\s*[\"'](\w+)", re.I)
# what each style in references/styles.md uses on purpose
ALLOWED = {"y2k": {"gradient", "pill radius"},
           "pixel": {"uppercase text"},
           "zine": {"uppercase text"},
           "blueprint": {"uppercase text"}}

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
# a page in Arabic or another right-to-left script, not a page with one Arabic word on it
RTL_HINT = re.compile(r"<html[^>]*(?:dir\s*=\s*[\"']?rtl|lang\s*=\s*[\"']?(?:ar|fa|ur|he)\b)|\[dir=[\"']?rtl|:lang\((?:ar|fa|ur|he)\)", re.I)
RTL_CHARS = re.compile(r"[\u0590-\u08ff\ufb1d-\ufdff\ufe70-\ufeff]")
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
    rtl = (bool(RTL_HINT.search(text)) or len(RTL_CHARS.findall(text)) >= 200) and not RTL_RESET.search(text)
    words_only = os.path.splitext(path)[1].lower() in TEXT_ONLY
    style = DECLARED.search(text)
    allowed = ALLOWED.get(style.group(1).lower(), set()) if style else set()
    hits = []
    for n, line in enumerate(text.splitlines(), 1):
        for name, rx in CHECKS:
            if (words_only and name in STYLE) or name in allowed:
                continue
            found = list(rx.finditer(line))
            if name == "pill radius":       # look only at the rule or the tag this match is in
                found = [m for m in found if not ROUND_THING.search(re.split(r"[}<]", line[max(0, m.start() - 160):m.start()])[-1])]
            if name == "spaced en dash":    # Monday – Friday, June – August
                found = [m for m in found if not RANGE_WORD.search(line[max(0, m.start() - 12):m.start()])]
            if found:                       # one hit per line and check, with how many
                m = found[0]
                more = f"  (x{len(found)})" if len(found) > 1 else ""
                hits.append((n, name, snippet(line, m.start(), m.end()) + more))
        if words_only:
            continue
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
        print(f"{c:5d}  {name}" + (f"   ({HINT[name]})" if name in HINT else ""))
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
