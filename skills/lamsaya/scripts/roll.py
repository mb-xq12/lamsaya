"""Pick a style at random among the ones that fit, with one variant, so the same subject doesn't always get the
same look and two different subjects don't get the same one.

usage: python roll.py --fit swiss,newspaper,book   one of these at random (list every style that fits, two or more)
       python roll.py --fit book,riso --photos     the same, with the photo style added because they gave photos
       python roll.py                              three styles at random, to look around when unsure
"""
import pathlib
import random
import re
import sys

refs = pathlib.Path(__file__).resolve().parent.parent / "references"


def styles():
    text = (refs / "styles.md").read_text(encoding="utf-8")
    out = []
    for block in re.split(r"^## ", text, flags=re.M)[1:]:
        head, _, body = block.partition("\n")
        m = re.match(r"(\d+)\. (.+?) `(\w+)`", head)
        if not m:
            continue
        about = " ".join(body.strip().split("\n\n")[0].split())
        part = body.split("- **Variants:**", 1)
        variants = re.findall(r"^  - \*\*(.+?):\*\* (.+(?:\n {4}\S.*)*)", part[1], re.M) if len(part) > 1 else []
        out.append((int(m.group(1)), m.group(2), m.group(3), about, [(n, " ".join(v.split())) for n, v in variants]))
    return out


def directions():
    text = (refs / "directions.md").read_text(encoding="utf-8")
    return re.findall(r"^## (\d+\. .+)\n(.+(?:\n(?!- |#).+)*)", text, re.M)


def typefaces():
    rows = re.findall(r"^\| ([A-Z][^|*]+?) \| ([^|]+?) \|$",
                      (refs / "build.md").read_text(encoding="utf-8").split("## 4. Type")[-1], re.M)
    return [(kind[0].lower() + kind[1:], faces.split(", ")) for kind, faces in rows if faces.count(",") > 1]


def show(style):
    num, name, key, about, variants = style
    print(f"{num}. {name}  (`{key}`)\n   {about}")
    if key == "photo":
        print("   Directions for it (directions.md):")
        for d, text in random.sample(directions(), 3):
            print(f"     {d}: {' '.join(text.split())}")
        rows = typefaces()
        if rows:
            print("   Typefaces to try (build.md, part 4): " + ", ".join(random.sample(rows[0][1], 3)))
    elif variants:
        v, spec = random.choice(variants)
        print(f"   Variant: {v}. {spec}")
    print()


def main(argv):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    every = styles()
    keys = {s[2]: s for s in every}
    fit = []
    for i, a in enumerate(argv):
        if a == "--fit" and i + 1 < len(argv):
            fit = [k.strip() for k in argv[i + 1].replace(" ", ",").split(",") if k.strip()]
    if "--photos" in argv and "photo" not in fit and fit:
        fit.append("photo")
    unknown = [k for k in fit if k not in keys]
    if unknown:
        print("Unknown style: " + ", ".join(unknown) + ". The keys are: " + ", ".join(keys))
        return 1
    if fit:
        if len(set(fit)) < 2:
            print("List at least two styles that fit, from the Fits and Wrong for lines in styles.md.")
            return 1
        pick = keys[random.choice(sorted(set(fit)))]
        print("Your style, picked at random among the ones that fit:\n")
        show(pick)
        rest = [keys[k][1] for k in sorted(set(fit)) if k != pick[2]]
        print("The others you listed: " + ", ".join(rest) + ". Name one as the style you rejected, and why.")
        print("Only roll again if this one turns out wrong for the subject once you look closer, and say why.")
    else:
        photo = [s for s in every if s[2] == "photo"]
        if "--photos" in argv and photo:
            dealt = photo + random.sample([s for s in every if s[2] != "photo"], 2)
            random.shuffle(dealt)
        else:
            dealt = random.sample(every, 3)
        print("Three styles to look around. To choose, list the ones that fit and run roll.py --fit with them.\n")
        for s in dealt:
            show(s)
    print('Then write one line: "Style: ..., variant ... . It fits because ... . Rejected: ..., because ... ."')
    print('Declare it in the page: <meta name="lamsaya-style" content="<key>">')


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
