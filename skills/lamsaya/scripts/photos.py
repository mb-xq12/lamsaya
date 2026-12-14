"""Find real photos that are free to use, on Wikimedia Commons, and keep the credit for each one.

usage: python photos.py find "potter hands" "kiln fire" [--free] [--out FOLDER]
       python photos.py get 3 11 14 [--wide 1920] [--out FOLDER]

  find     one search per quoted phrase. Saves small versions and sheet.png, one picture with all of them, numbered
  get      downloads the numbers you chose, large, and writes their credits to credits.txt
  --free   only public domain and CC0, where no credit is required
  --out    the folder (default: photos, where you are)

It needs Python, and a browser for the sheet (see look.py). Nothing to install.
Short searches of one or two words work best. It goes slowly on purpose and waits when the site is busy. It stops
by itself after about four minutes and says what is left. The sheet is saved after every phrase.
"""
import argparse
import html
import json
import pathlib
import re
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

sys.dont_write_bytecode = True
from look import find_browser  # noqa: E402  the script next to this one

API = "https://commons.wikimedia.org/w/api.php?"
GOOD = re.compile(r"^(cc0|public domain|pd|cc by(-sa)? \d)", re.I)      # these allow use in a design, also a paid one

REVIEWED = "haswbstatement:P6731=Q63348069|P6731=Q63348049"             # marked as a quality image or a featured picture


def fetch(url):
    for wait in (1, 15, 40):
        time.sleep(wait)
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "photo-search-script/1.0 (one person, by hand)"})
            return urllib.request.urlopen(req, timeout=60).read()
        except urllib.error.HTTPError as e:
            if e.code != 429 or wait == 40:
                raise
            print("  the site asked to slow down, waiting")


def plain(text):
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", text or "")).split())


def search(words):
    """Ask once, and again if the search is busy. Returns None when it stays busy."""
    ask = dict(action="query", format="json", generator="search", gsrnamespace=6, gsrlimit=24, prop="imageinfo",
               gsrsearch=words, iiprop="url|size|extmetadata", iiurlwidth=330)
    for wait in (10, 25, 35, 0):
        reply = json.loads(fetch(API + urllib.parse.urlencode(ask)))
        if "error" not in reply:
            return sorted(reply.get("query", {}).get("pages", {}).values(), key=lambda p: p["index"])
        if wait:
            print("  the search is busy, trying again")
            time.sleep(wait)


def sheet(found, new, out):
    if not new:
        return
    cells = "".join(f'<figure><img src="small-{f["n"]}.jpg"><figcaption><b>{f["n"]}</b> {f["w"]}x{f["h"]} {html.escape(f["licence"])}</figcaption></figure>'
                    for f in found if f["n"] in new)
    page = out / "sheet.html"
    page.write_text('<meta charset="utf-8"><style>body{margin:8px;display:grid;grid-template-columns:repeat(6,1fr);gap:8px;font:13px sans-serif;background:#ddd}'
                    f'figure{{margin:0}}img{{width:100%;height:190px;object-fit:contain;background:#bbb}}b{{font-size:20px}}</style>{cells}', encoding="utf-8")
    exe = find_browser()
    if exe:
        subprocess.run([exe, "--headless=new", "--hide-scrollbars", "--disable-gpu", f"--screenshot={(out / 'sheet.png').resolve()}",
                        f"--window-size=1500,{16 + 228 * -(-len(new) // 6)}", page.resolve().as_uri()], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=90)
    else:
        print(f"no browser found for the picture, open {page}")


def find(words, free, out):
    out.mkdir(parents=True, exist_ok=True)
    book = out / "found.json"
    found = json.loads(book.read_text(encoding="utf-8")) if book.exists() else []
    seen, new = {f["title"] for f in found}, []
    start = time.time()
    for at, phrase in enumerate(words):
        if time.time() - start > 170:
            print("Time is up. Not searched yet: " + ", ".join(words[at:]) + ". Look at the sheet first, it may be enough")
            break
        base = f"{phrase} filetype:bitmap filew:>1800" + (" incategory:CC-Zero" if free else "")
        best = search(base + " " + REVIEWED)               # photos that people on the site checked and found good
        rest = search(base) if best is not None and len(best) < 12 else []
        if best is None or rest is None and not best:
            print(f"{phrase}: not searched, the site is too busy. Try again in a few minutes")
            continue
        got = 0
        for p in best + (rest or []):
            info = p["imageinfo"][0]
            meta = info.get("extmetadata", {})
            licence = plain(meta.get("LicenseShortName", {}).get("value"))
            if p["title"] in seen or not GOOD.match(licence) or got == 10:
                continue
            n = len(found) + 1
            try:
                (out / f"small-{n}.jpg").write_bytes(fetch(info["thumburl"]))
            except (urllib.error.URLError, TimeoutError):
                continue
            seen.add(p["title"])
            got += 1
            new.append(n)
            found.append(dict(n=n, title=p["title"], by=plain(meta.get("Artist", {}).get("value"))[:80] or "unknown", licence=licence,
                              page=info["descriptionurl"], small=info["thumburl"], full=info["url"], w=info["width"], h=info["height"], search=phrase))
            book.write_text(json.dumps(found, indent=1, ensure_ascii=False), encoding="utf-8")
        print(f"{phrase}: {got} photos" + ("" if got else ". Try one simpler word"))
        sheet(found, new, out)          # after every phrase, so nothing is lost if the command is stopped
    if new:
        print(f"\nLook at {out / 'sheet.png'}, then: python photos.py get <numbers>")


def get(numbers, wide, out):
    found = {f["n"]: f for f in json.loads((out / "found.json").read_text(encoding="utf-8"))}
    for n in numbers:
        f = found[n]
        name = re.sub(r"[^a-z0-9]+", "-", pathlib.Path(f["title"][5:]).stem.lower()).strip("-")[:40] or str(n)
        url = (f["small"].replace("/330px-", f"/{wide}px-") if f["w"] > wide else f["full"]).split("?")[0]
        file = out / f"{n}-{name}{pathlib.Path(url).suffix.lower()}"
        file.write_bytes(fetch(url))
        line = f"{file.name}: {f['title'][5:]}, by {f['by']}, {f['licence']}, {f['page']}"
        book = out / "credits.txt"
        old = book.read_text(encoding="utf-8") if book.exists() else ""
        if line not in old:
            book.write_text(old + line + "\n", encoding="utf-8")
        print(line)


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace", line_buffering=True)
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("do", choices=["find", "get"])
    ap.add_argument("what", nargs="+")
    ap.add_argument("--free", action="store_true")
    ap.add_argument("--wide", type=int, default=1920, choices=[960, 1280, 1920, 3840])
    ap.add_argument("--out", default="photos", type=pathlib.Path)
    a = ap.parse_args()
    if a.do == "find":
        find(a.what, a.free, a.out)
    else:
        get([int(n) for n in a.what], a.wide, a.out)
