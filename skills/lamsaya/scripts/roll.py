"""Deal three random directions, and a few display faces, so the first idea isn't always the same one."""
import pathlib
import random
import re

refs = pathlib.Path(__file__).resolve().parent.parent / "references"
text = (refs / "directions.md").read_text(encoding="utf-8")
items = re.findall(r"^## (\d+\. .+)\n(.+(?:\n(?!- |#).+)*)", text, re.M)
print("Sketch each one in a line for this subject, then take the strongest first picture:\n")
for name, about in random.sample(items, 3):
    print(f"{name}\n   {' '.join(about.split())}\n")

rows = re.findall(r"^\| ([A-Z][^|*]+?) \| ([^|]+?) \|$", (refs / "build.md").read_text(encoding="utf-8").split("## 4. Type")[-1], re.M)
rows = [(kind[0].lower() + kind[1:], faces.split(", ")) for kind, faces in rows if faces.count(",") > 1]
print("Typefaces to try first. One plain family can carry the whole piece (the list is in build.md, part 4):\n")
print("   " + ", ".join(random.sample(rows[0][1], 3)) + f"  ({rows[0][0]})")
for kind, faces in random.sample(rows[1:], 2):
    print(f"   {random.choice(faces)}  ({kind})")
