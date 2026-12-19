"""Look at a page the way a visitor does: pictures of every screen, plus a list of what seems flat or broken.

usage: python look.py <page.html or URL> [--deck N] [--out FOLDER] [--wait MS] [--clean]
       python look.py poster.html --save poster.png --size 1080x1440 [--scale 2]
       python look.py page.html --film ".next" [--for 2400] [--size 390x844]

  --deck N     the page is a slide deck with N slides, moved with the right arrow key
  --out        where the pictures go (default: a .look folder next to the page)
  --wait       the longest wait for a screen to stop moving before its picture, in milliseconds (default 4000)
  --clean      only delete the pictures, when the work is finished
  --save FILE  only save one finished picture of the page, in the exact --size (and --scale times sharper)
  --film CSS   press the element that this selector finds, and put 12 moments of what happens next on one sheet
  --for MS     how long the film is (default 2400)

Pictures are taken once a screen has stopped moving, with every animation paused for that moment, so an intro,
a reveal or a slideshow is not caught halfway. A screen that never stops (a loop, a video) is named in the notes.

It needs Python and any Chrome, Edge, Brave or Chromium. Nothing to install.
The notes are hints, not a score. Open the pictures and judge for yourself.
"""
import argparse
import base64
import glob
import json
import os
import pathlib
import shutil
import socket
import struct
import subprocess
import sys
import tempfile
import time
import urllib.request

HOME = os.path.expanduser("~")


def find_browser():
    if os.environ.get("LOOK_BROWSER"):
        return os.environ["LOOK_BROWSER"]
    for name in ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "chrome",
                 "microsoft-edge", "brave-browser", "brave"):
        if shutil.which(name):
            return shutil.which(name)
    spots = []
    for root in (os.environ.get("PROGRAMFILES"), os.environ.get("PROGRAMFILES(X86)"), os.environ.get("LOCALAPPDATA")):
        if root:
            spots += [root + r"\Google\Chrome\Application\chrome.exe",
                      root + r"\Microsoft\Edge\Application\msedge.exe",
                      root + r"\BraveSoftware\Brave-Browser\Application\brave.exe"]
    spots += ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
              "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
              "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser",
              "/Applications/Chromium.app/Contents/MacOS/Chromium"]
    for base in (os.environ.get("LOCALAPPDATA", "") + r"\ms-playwright", HOME + "/.cache/ms-playwright",
                 HOME + "/Library/Caches/ms-playwright"):
        for tail in ("chrome-win*/chrome.exe", "chrome-linux*/chrome", "chrome-mac*/Chromium.app/Contents/MacOS/Chromium"):
            spots += sorted(glob.glob(f"{base}/chromium-*/{tail}"), reverse=True)
    return next((s for s in spots if os.path.isfile(s)), None)


class Tab:
    """The smallest client that can talk to a browser tab."""

    def __init__(self, url):
        host, path = url[5:].split("/", 1)
        name, port = host.split(":")
        self.s = socket.create_connection((name, int(port)), timeout=60)
        key = base64.b64encode(os.urandom(16)).decode()
        self.s.sendall((f"GET /{path} HTTP/1.1\r\nHost: {host}\r\nUpgrade: websocket\r\nConnection: Upgrade\r\n"
                        f"Sec-WebSocket-Key: {key}\r\nSec-WebSocket-Version: 13\r\n\r\n").encode())
        head = b""
        while b"\r\n\r\n" not in head:
            head += self.s.recv(1)
        self.n, self.events = 0, []

    def _read(self, n):
        out = bytearray()
        while len(out) < n:
            part = self.s.recv(min(1 << 20, n - len(out)))
            if not part:
                raise ConnectionError("the browser closed")
            out += part
        return bytes(out)

    def _message(self):
        whole = b""
        while True:
            a, b = self._read(2)
            size = b & 127
            if size == 126:
                size = struct.unpack(">H", self._read(2))[0]
            elif size == 127:
                size = struct.unpack(">Q", self._read(8))[0]
            data = self._read(size)
            if a & 15 in (0, 1, 2):
                whole += data
                if a & 128:
                    return json.loads(whole)

    def call(self, method, **params):
        self.n += 1
        data = json.dumps({"id": self.n, "method": method, "params": params}).encode()
        mask = os.urandom(4)
        size = len(data)
        head = b"\x81" + (bytes([128 | size]) if size < 126 else
                          b"\xfe" + struct.pack(">H", size) if size < 65536 else b"\xff" + struct.pack(">Q", size))
        wide = (mask * (size // 4 + 1))[:size]
        self.s.sendall(head + mask + (int.from_bytes(data, "big") ^ int.from_bytes(wide, "big")).to_bytes(size, "big"))
        while True:
            msg = self._message()
            if msg.get("id") == self.n:
                if "error" in msg:
                    raise RuntimeError(f"{method}: {msg['error']['message']}")
                return msg["result"]
            self.events.append(msg)

    def js(self, code):
        out = self.call("Runtime.evaluate", expression=code, awaitPromise=True, returnByValue=True)
        if "exceptionDetails" in out:
            raise RuntimeError(out["exceptionDetails"].get("exception", {}).get("description", "script error"))
        return out["result"].get("value")

    def picture(self, full=False):
        return self.call("Page.captureScreenshot", format="png", captureBeyondViewport=full)["data"]


# What is on this screen: the biggest picture, the biggest words, words on top of words, words cut off.
SCREEN = r"""(() => {
  const W = innerWidth, H = innerHeight, area = r => Math.max(0, Math.min(r.right, W) - Math.max(r.left, 0)) * Math.max(0, Math.min(r.bottom, H) - Math.max(r.top, 0));
  const seen = e => e.checkVisibility ? e.checkVisibility({opacityProperty: true, visibilityProperty: true}) : true;
  let pic = 0;
  for (const e of document.querySelectorAll('body *')) {
    const media = /^(img|svg|canvas|video)$/i.test(e.tagName);
    const st = getComputedStyle(e);
    if (!media && !(st.backgroundImage.includes('url(') && (/no-repeat/.test(st.backgroundRepeat) || /cover|contain/.test(st.backgroundSize)))) continue;   // a tiled texture is a surface, not a picture
    if (e.ownerSVGElement || !seen(e)) continue;
    pic = Math.max(pic, area(e.getBoundingClientRect()) / (W * H));
  }
  const words = [], walk = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  while (walk.nextNode()) {
    const t = walk.currentNode, p = t.parentElement;
    if (!t.data.trim() || !p || /^(script|style|noscript|title|desc)$/i.test(p.tagName) || !seen(p)) continue;
    const range = document.createRange(); range.selectNodeContents(t);
    const size = parseFloat(getComputedStyle(p).fontSize);
    for (const r of range.getClientRects()) {
      if (r.width < 3 || r.height < 3 || area(r) < 9) continue;
      const x = Math.min(W - 1, Math.max(0, (r.left + r.right) / 2)), y = Math.min(H - 1, Math.max(0, (r.top + r.bottom) / 2));
      // Only something painted hides words. The empty box around a large name or a drawing doesn't.
      const over = document.elementsFromPoint(x, y); let shown = !over.length || getComputedStyle(p).pointerEvents === 'none';
      for (const e of over) {
        if (shown || e === p || p.contains(e) || e.contains(p)) { shown = true; break; }
        const c = getComputedStyle(e);
        if (seen(e) && (e.ownerSVGElement || /^(img|canvas|video|iframe)$/i.test(e.tagName) || c.backgroundImage !== 'none' || !/^transparent$|, 0\)$/.test(c.backgroundColor))) break;
      }
      words.push({n: t, t: t.data.trim().slice(0, 40), r, size, shown, cut: r.left < -4 || r.right > W + 4, low: r.bottom > H + 4 || r.top < -4, p});
    }
  }
  const clash = [], v = words.filter(w => w.shown);
  const lines = v.filter(w => w.r.height > 8).slice(0, 80).map(w => { const s = getComputedStyle(w.p); let o = 1; for (let e = w.p; e; e = e.parentElement) o *= +getComputedStyle(e).opacity;
    const svg = w.p.ownerSVGElement; return {t: w.t, x: w.r.left, y: w.r.top, w: w.r.width, h: w.r.height, size: w.size, bold: +s.fontWeight >= 600, color: svg ? s.fill : s.webkitTextFillColor || s.color, o}; });
  const stages = [...document.querySelectorAll('canvas')].filter(e => seen(e) && area(e.getBoundingClientRect()) > W * H * .08).map(e => { const r = e.getBoundingClientRect(); return {l: r.left, t: r.top, r: r.right, b: r.bottom}; });
  const cx = v.length ? v.reduce((m, w) => m + (w.r.left + w.r.right) / 2 * w.r.width * w.size, 0) / v.reduce((m, w) => m + w.r.width * w.size, 0) / W : null;
  // Large letters stick out of their line box (the dot of an i, a long tail), so measure the ink of each one.
  const pen = document.createElement('canvas').getContext('2d'), known = new Map();
  const ink = w => {
    if (w.size < 40) return [{left: w.r.left, right: w.r.right, top: w.r.top + w.r.height * .2, bottom: w.r.bottom - w.r.height * .2}];
    if (known.has(w.n)) return known.get(w.n);
    const s = getComputedStyle(w.p), out = []; pen.font = `${s.fontStyle} ${s.fontWeight} ${s.fontSize} ${s.fontFamily}`;
    const text = w.n.data, parts = text.matchAll(/[\u0590-\u08ff\u0900-\u0dff\ufb1d-\ufefc]/.test(text) ? /\S+/g : /\S/gu);      // joined scripts: whole words
    pen.textAlign = 'left';
    for (const part of parts) {
      if (out.length > 79) break;
      const g = document.createRange(); g.setStart(w.n, part.index); g.setEnd(w.n, part.index + part[0].length);
      if (s.textTransform === 'uppercase') part[0] = part[0].toUpperCase();
      const r = g.getBoundingClientRect(), m = pen.measureText(part[0]), z = r.height / (m.fontBoundingBoxAscent + m.fontBoundingBoxDescent);
      if (!r.width || s.writingMode !== 'horizontal-tb') { out.length = 0; break; }
      const base = r.top + m.fontBoundingBoxAscent * z;
      out.push({w: part[0], font: pen.font, x: r.left, base, z, left: r.left - m.actualBoundingBoxLeft * z, right: r.left + m.actualBoundingBoxRight * z, top: base - m.actualBoundingBoxAscent * z, bottom: base + m.actualBoundingBoxDescent * z});
    }
    if (!out.length) out.push(w.r);
    known.set(w.n, out); return out;
  };
  const turned = e => { for (; e; e = e.parentElement) { const s = getComputedStyle(e); if (s.rotate !== 'none') return true; if (s.transform === 'none') continue;
    const m = new DOMMatrix(s.transform); if (!m.is2D || Math.abs(m.b) > .01 || Math.abs(m.c) > .01 || m.a < 0 || m.d < 0) return true; } return false; };
  // Two boxes can cross while the letters don't, so draw both and count the pixels they share.
  const sheet = document.createElement('canvas').getContext('2d', {willReadFrequently: true});
  const alpha = (o, x, y, w, h) => {
    sheet.canvas.width = w; sheet.canvas.height = h;                                   // this also clears it
    if (!o.w) sheet.fillRect(o.left - x, o.top - y, o.right - o.left, o.bottom - o.top);
    else { sheet.setTransform(o.z, 0, 0, o.z, o.x - x, o.base - y); sheet.font = o.font; sheet.lineWidth = 3 / o.z; sheet.fillText(o.w, 0, 0); sheet.strokeText(o.w, 0, 0); }
    return sheet.getImageData(0, 0, w, h).data;
  };
  const touch = (a, b) => ink(a).some(p => ink(b).some(q => {
    const x = Math.max(p.left, q.left), y = Math.max(p.top, q.top), w = Math.ceil(Math.min(p.right, q.right) - x), h = Math.ceil(Math.min(p.bottom, q.bottom) - y);
    if (w < 2 || h < 2) return false;
    const one = alpha(p, x, y, w, h), two = alpha(q, x, y, w, h); let n = 0;
    for (let k = 3; k < one.length; k += 4) if (one[k] > 127 && two[k] > 127) n++;
    return n > 8;
  }));
  for (let i = 0; i < v.length; i++) for (let j = i + 1; j < v.length; j++) {
    const a = v[i], b = v[j]; if (a.p === b.p || a.p.contains(b.p) && a.size > 60 || b.p.contains(a.p) && b.size > 60) continue;
    const w = Math.min(a.r.right, b.r.right) - Math.max(a.r.left, b.r.left), h = Math.min(a.r.bottom, b.r.bottom) - Math.max(a.r.top, b.r.top);
    const large = a.size >= 40 || b.size >= 40;
    if (large && w > 0 && (turned(a.p) || turned(b.p))) continue;                       // the box of a turned word says nothing: look at the picture
    if (large ? touch(a, b) : w > 6 && h > Math.min(a.r.height, b.r.height) * 0.45) clash.push(a.t + ' / ' + b.t);
  }
  return {pic, big: v.reduce((m, w) => Math.max(m, w.size), 0), small: v.reduce((m, w) => Math.min(m, w.size), 999),
          clash: [...new Set(clash)].slice(0, 3), cut: [...new Set(v.filter(w => w.cut).map(w => w.t))].slice(0, 3),
          lines, stages, cx, low: [...new Set(v.filter(w => w.low).map(w => w.t))].slice(0, 3), n: v.length};
})()"""

PAGE = r"""(() => {
  const generic = /^(system-ui|-apple-system|blinkmacsystemfont|segoe ui.*|arial.*|helvetica.*|impact|georgia|times.*|verdana|tahoma|trebuchet.*|courier.*|bahnschrift|sans-serif|serif|monospace|cursive|fantasy|ui-.*|cambria|calibri|candara|constantia|consolas|palatino.*|garamond|rockwell|franklin gothic.*|comic sans.*)$/i;
  const loaded = new Set([...document.fonts].filter(f => f.status === 'loaded').map(f => f.family.replace(/["']/g, '').toLowerCase()));
  const real = new Set(), system = new Set(), missing = new Set();
  const all = [...document.body.querySelectorAll('*')].filter(e => [...e.childNodes].some(n => n.nodeType === 3 && n.data.trim()) && !/^(script|style|noscript)$/i.test(e.tagName) && e.getClientRects().length);
  for (const e of all) {
    for (const raw of getComputedStyle(e).fontFamily.split(',')) {
      const f = raw.trim().replace(/["']/g, '');
      if (loaded.has(f.toLowerCase())) { real.add(f); break; }
      if (generic.test(f)) { system.add(f); break; }
      missing.add(f);
    }
  }
  const text = document.body.innerText;
  return {height: document.documentElement.scrollHeight, real: [...real], system: [...system], missing: [...missing],
    gaps: (text.match(/\[[^\[\]\n]{2,40}\]/g) || []), running: document.getAnimations().filter(a => a.playState === 'running').length,
    broken: [...document.images].filter(i => i.complete && !i.naturalWidth).map(i => i.src.slice(-60)),
    emdash: (text.match(/\u2014/g) || []).length,
    emoji: [...new Set(text.match(/\p{Extended_Pictographic}/gu) || [])].filter(c => !'©®™↗↔✓✕'.includes(c))};
})()"""

# Runs in a blank page: lays the pictures out on one sheet and measures how much of each is a single colour.
SHEET = r"""async (shots, cols, width) => {
  const ims = await Promise.all(shots.map(s => new Promise(ok => { const i = new Image(); i.onload = () => ok(i); i.src = 'data:image/png;base64,' + s; })));
  const gap = 10, h = Math.round(width * ims[0].height / ims[0].width), rows = Math.ceil(ims.length / cols);
  const c = document.createElement('canvas'); c.width = cols * width + (cols + 1) * gap; c.height = rows * h + (rows + 1) * gap;
  const x = c.getContext('2d'); x.fillStyle = '#8a8a8a'; x.fillRect(0, 0, c.width, c.height); x.imageSmoothingQuality = 'high';
  ims.forEach((im, i) => { const X = gap + (i % cols) * (width + gap), Y = gap + Math.floor(i / cols) * (h + gap); x.drawImage(im, X, Y, width, h);
    x.fillStyle = '#000'; x.fillRect(X, Y, 26, 20); x.fillStyle = '#fff'; x.font = 'bold 14px sans-serif'; x.fillText(i + 1, X + 7, Y + 15); });
  const flat = ims.map(im => { const s = document.createElement('canvas'); s.width = 96; s.height = 60; const g = s.getContext('2d'); g.imageSmoothingQuality = 'high'; g.drawImage(im, 0, 0, 96, 60);
    const d = g.getImageData(0, 0, 96, 60).data, n = {}; for (let i = 0; i < d.length; i += 4) { const k = [d[i], d[i + 1], d[i + 2]].map(v => Math.round(v / 12)).join(); n[k] = (n[k] || 0) + 1; }
    return Math.max(...Object.values(n)) / 5760; });
  return {sheet: c.toDataURL('image/png').split(',')[1], flat};
}"""

DIFF = r"""async (a, b) => { const px = async s => { const i = new Image(); i.src = 'data:image/' + (s.startsWith('/9j/') ? 'jpeg' : 'png') + ';base64,' + s; await i.decode(); const c = document.createElement('canvas'); c.width = 160; c.height = 100; const g = c.getContext('2d'); g.drawImage(i, 0, 0, 160, 100); return g.getImageData(0, 0, 160, 100).data; };
  const p = await px(a), q = await px(b); let n = 0; for (let i = 0; i < p.length; i += 4) if (Math.abs(p[i] - q[i]) + Math.abs(p[i + 1] - q[i + 1]) + Math.abs(p[i + 2] - q[i + 2]) > 14) n++; return n / 16000; }"""


# With the words hidden: can each line be read on what is behind it, and does a canvas stop in a straight cut?
BEHIND = r"""async (shot, lines, stages) => {
  const i = new Image(); i.src = 'data:image/png;base64,' + shot; await i.decode();
  const c = document.createElement('canvas'); c.width = i.width; c.height = i.height; const g = c.getContext('2d', {willReadFrequently: true}); g.drawImage(i, 0, 0);
  const one = document.createElement('canvas').getContext('2d', {willReadFrequently: true});
  const lin = v => (v /= 255) <= .04045 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4, lum = (r, g, b) => .2126 * lin(r) + .7152 * lin(g) + .0722 * lin(b), ratio = (a, b) => (Math.max(a, b) + .05) / (Math.min(a, b) + .05);
  const weak = [], cross = [], cut = [];
  for (const l of lines) {
    const x = Math.max(0, Math.round(l.x)), y = Math.max(0, Math.round(l.y + l.h * .2)), w = Math.min(c.width - x, Math.round(l.w)), h = Math.min(c.height - y, Math.round(l.h * .6)); if (w < 4 || h < 3) continue;
    one.clearRect(0, 0, 1, 1); one.fillStyle = l.color; one.fillRect(0, 0, 1, 1); const q = one.getImageData(0, 0, 1, 1).data, al = q[3] / 255 * l.o; if (al < .05) continue;
    const d = g.getImageData(x, y, w, h).data, bg = [], rs = [], step = 4 * Math.max(1, Math.floor(w * h / 1500));
    for (let k = 0; k < d.length; k += step) { const B = lum(d[k], d[k + 1], d[k + 2]); bg.push(B); rs.push(ratio(B, lum(q[0] * al + d[k] * (1 - al), q[1] * al + d[k + 1] * (1 - al), q[2] * al + d[k + 2] * (1 - al)))); }
    bg.sort((a, b) => a - b); rs.sort((a, b) => a - b); const low = rs[Math.floor(rs.length * .12)], need = l.size >= 24 || l.bold && l.size >= 18.6 ? 3 : 4.5;
    if (low < need - .15) weak.push([l.t, low.toFixed(1)]);
    else if (l.size < 60 && ratio(bg[Math.floor(bg.length * .08)], bg[Math.floor(bg.length * .92)]) > 2) cross.push(l.t);
  }
  for (const s of stages) for (const side of ['l', 't', 'r', 'b']) {
    const flat = side === 't' || side === 'b', at = Math.round(s[side]), end = flat ? c.height : c.width; if (at < 6 || at > end - 6) continue;
    const a = Math.max(0, Math.round(flat ? s.l : s.t)), z = Math.min(flat ? c.width : c.height, Math.round(flat ? s.r : s.b)); let n = 0, all = 0;
    for (let k = a; k < z; k += 3) { const p = flat ? g.getImageData(k, at - 4, 1, 9).data : g.getImageData(at - 4, k, 9, 1).data, df = (m, o) => Math.abs(p[m * 4] - p[o * 4]) + Math.abs(p[m * 4 + 1] - p[o * 4 + 1]) + Math.abs(p[m * 4 + 2] - p[o * 4 + 2]);
      all++; if (df(2, 6) > 60 && df(0, 2) < 30 && df(6, 8) < 30) n++; }
    if (n / all > .1) cut.push({l: 'left', t: 'top', r: 'right', b: 'bottom'}[side]);
  }
  return {weak, cross: [...new Set(cross)].slice(0, 3), cut};
}"""

# Hold every animation still for the moment of a picture: CSS and Web Animations by the browser, drawing loops here.
HOLD = "(() => { const w = window; if (w.__lookHeld) return; w.__lookHeld = []; w.__lookRaf = w.requestAnimationFrame; w.requestAnimationFrame = cb => (w.__lookHeld.push(cb), 0); try { w.gsap && w.gsap.ticker.sleep() } catch (e) {} })()"
LET_GO = "(() => { const w = window; if (!w.__lookHeld) return; const q = w.__lookHeld; w.requestAnimationFrame = w.__lookRaf; delete w.__lookHeld; for (const cb of q) w.requestAnimationFrame(cb); try { w.gsap && w.gsap.ticker.wake() } catch (e) {} })()"
HIDE = "*, *::before, *::after { color: transparent !important; -webkit-text-fill-color: transparent !important; text-shadow: none !important; transition-duration: 0s !important; transition-delay: 0s !important; caret-color: transparent !important } svg text { fill: transparent !important; stroke: transparent !important }"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("page")
    ap.add_argument("--deck", type=int, default=0)
    ap.add_argument("--out")
    ap.add_argument("--wait", type=int, default=4000)
    ap.add_argument("--clean", action="store_true")
    ap.add_argument("--save")
    ap.add_argument("--film")
    ap.add_argument("--for", dest="length", type=int, default=2400)
    ap.add_argument("--size", default="1280x800")
    ap.add_argument("--scale", type=float, default=1)
    a = ap.parse_args()

    remote = a.page.startswith(("http://", "https://"))
    file = None if remote else pathlib.Path(a.page).resolve()
    if file and not file.is_file():
        sys.exit(f"no such file: {file}")
    url = a.page if remote else file.as_uri()
    out = pathlib.Path(a.out) if a.out else (pathlib.Path.cwd() if remote else file.parent) / ".look"
    if a.clean:
        for f in [*out.glob("desktop*.png"), *out.glob("phone*.png"), *out.glob("film.png")]:
            f.unlink()
        if out.is_dir() and not any(out.iterdir()):
            out.rmdir()
        return print("pictures deleted")
    if not a.save:
        out.mkdir(parents=True, exist_ok=True)

    exe = find_browser()
    if not exe:
        sys.exit("No Chrome, Edge, Brave or Chromium found. Set LOOK_BROWSER to the path of one. "
                 "Without it, say in the handover that the page was not looked at.")
    profile = tempfile.mkdtemp(prefix="look-")
    proc = subprocess.Popen([exe, "--headless=new", "--remote-debugging-port=0", f"--user-data-dir={profile}",
                             "--remote-allow-origins=*", "--no-first-run", "--no-default-browser-check", "--hide-scrollbars",
                             "--mute-audio", "--enable-gpu", "--ignore-gpu-blocklist", "--enable-unsafe-swiftshader",
                             "--window-size=1280,800", "about:blank"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        port_file, end = pathlib.Path(profile, "DevToolsActivePort"), time.time() + 30
        while not (port_file.exists() and port_file.read_text().strip()):
            if time.time() > end:
                sys.exit(f"the browser did not start: {exe}")
            time.sleep(0.1)
        port = port_file.read_text().split()[0]

        def new_tab():
            req = urllib.request.Request(f"http://127.0.0.1:{port}/json/new?about:blank", method="PUT")
            return Tab(json.load(urllib.request.urlopen(req, timeout=20))["webSocketDebuggerUrl"])

        def save(name, data):
            (out / name).write_bytes(base64.b64decode(data))

        blank = new_tab()

        def glance(t):
            return t.call("Page.captureScreenshot", format="jpeg", quality=40)["data"]

        def settle(t, least, most):
            """Wait until the screen stops changing, up to `most` ms. Returns (it moved, it stopped)."""
            time.sleep(least / 1000)
            end, prev, calm, moved = time.time() + max(0, most - least) / 1000, glance(t), 0, False
            while time.time() < end:
                time.sleep(0.25)
                cur = glance(t)
                d, prev = blank.js(f"({DIFF})({json.dumps(prev)}, {json.dumps(cur)})"), cur
                if d < 0.002:
                    calm += 1
                    if calm == 2:
                        return moved, True
                else:
                    calm, moved = 0, True
            return moved, False

        def hold(t, on):
            try:
                t.call("Animation.setPlaybackRate", playbackRate=0 if on else 1)
            except RuntimeError:
                pass
            t.js(HOLD if on else LET_GO)

        def open_page(w, h, phone, scale=1):
            t = new_tab()
            for domain in ("Page", "Runtime", "Log", "Network"):
                t.call(domain + ".enable")
            t.call("Emulation.setDeviceMetricsOverride", width=w, height=h, deviceScaleFactor=scale, mobile=phone)
            if phone:
                t.call("Emulation.setTouchEmulationEnabled", enabled=True)
            t.call("Page.navigate", url=url)
            end = time.time() + 25
            while time.time() < end and t.js("document.readyState") != "complete":
                time.sleep(0.1)
            t.js("Promise.race([document.fonts.ready, new Promise(r => setTimeout(r, 6000))]).then(() => 1)")
            t.moved, t.still = settle(t, 800, max(a.wait, 1800))
            return t

        def walk(t, h, most):
            """Take a picture of each screen or slide, and measure it."""
            shots, info, t.restless, most = [], [], [], a.wait
            tall = t.js("document.documentElement.scrollHeight")
            n = a.deck or min(most, max(1, -(-tall // h)))
            for i in range(n):
                if a.deck and i:
                    for kind in ("keyDown", "keyUp"):
                        t.call("Input.dispatchKeyEvent", type=kind, key="ArrowRight", code="ArrowRight", windowsVirtualKeyCode=39)
                elif i:
                    # scroll in steps, so things that appear on scroll get their chance
                    to = i * (tall - h) / max(1, n - 1)
                    t.js(f"(async () => {{ const a = scrollY, b = {to}; for (let k = 1; k <= 8; k++) {{ scrollTo({{top: a + (b - a) * k / 8, behavior: 'instant'}}); await new Promise(r => setTimeout(r, 40)); }} }})()")
                moved, still = settle(t, 300, most)
                if not still:
                    t.restless.append(i + 1)
                    most = min(most, 1500)          # it loops: waiting longer on the next screens won't help
                if i == 0 and moved:
                    t.moved = True
                hold(t, True)
                try:
                    shots.append(t.picture())
                    info.append(t.js(SCREEN))
                    t.js(f"(() => {{ const s = document.createElement('style'); s.id = 'look-hide'; s.textContent = {json.dumps(HIDE)}; document.head.append(s); }})()")
                    bare = t.picture()
                    t.js("document.getElementById('look-hide').remove()")
                finally:
                    hold(t, False)
                info[-1]["behind"] = blank.js(f"({BEHIND})({json.dumps(bare)}, {json.dumps(info[-1]['lines'])}, {json.dumps(info[-1]['stages'])})")
            return shots, info

        if a.save:
            w, h = map(int, a.size.lower().split("x"))
            t = open_page(w, h, False, a.scale)
            settle(t, 300, a.wait)                           # a canvas may still be drawing
            hold(t, True)
            pathlib.Path(a.save).write_bytes(base64.b64decode(t.picture()))
            return print(f"saved {a.save}, {round(w * a.scale)} x {round(h * a.scale)}")

        if a.film:
            w, h = map(int, a.size.lower().split("x"))
            t = open_page(w, h, w < 600)
            shots, at = [t.picture()], [0]
            find = f"document.querySelector({json.dumps(a.film)})"
            if not t.js(f"!!{find}"):
                sys.exit(f"nothing on the page matches {a.film}")
            t.js(f"{find}.scrollIntoView({{block: 'nearest', behavior: 'instant'}}); {find}.click()")
            start = time.time()
            for k in range(1, 12):
                time.sleep(max(0, start + k * a.length / 11000 - time.time()))
                at.append(round((time.time() - start) * 1000))
                shots.append(t.picture())
            save("film.png", blank.js(f"({SHEET})({json.dumps(shots)}, {6 if h > w else 4}, {300 if h > w else 480})")["sheet"])
            return print(f"{out / 'film.png'}: before the press, then after {', '.join(map(str, at[1:]))} ms")

        desk = open_page(1280, 800, False)
        fps = desk.js("new Promise(r => { let n = 0; const s = performance.now(); const f = () => { n++; performance.now() - s < 500 ? requestAnimationFrame(f) : r(n * 2) }; requestAnimationFrame(f) })")
        first = desk.picture()
        time.sleep(0.9)
        second = desk.picture()
        page = desk.js(PAGE)
        shots, info = walk(desk, 800, 8)
        moves = blank.js(f"({DIFF})({json.dumps(first)}, {json.dumps(second)})")
        same = [i + 2 for i in range(len(shots) - 1) if blank.js(f"({DIFF})({json.dumps(shots[i])}, {json.dumps(shots[i + 1])})") < 0.01]
        made = blank.js(f"({SHEET})({json.dumps(shots)}, 2, 760)")
        save("desktop.png", made["sheet"])
        for i, s in enumerate(shots):
            save(f"desktop-{i + 1}.png", s)

        phone = open_page(390, 844, True)
        pshots, pinfo = walk(phone, 844, 8)
        wide = {390: phone.js("document.documentElement.scrollWidth")}
        phone.call("Emulation.setDeviceMetricsOverride", width=360, height=740, deviceScaleFactor=1, mobile=True)
        time.sleep(0.3)
        wide[360] = phone.js("document.documentElement.scrollWidth")
        save("phone.png", blank.js(f"({SHEET})({json.dumps(pshots)}, 4, 380)")["sheet"])

        # ---- the report
        word = "slide" if a.deck else "screen"
        print(f"\nPictures: {out / 'desktop.png'}\n          {out / 'phone.png'}\n          single ones: desktop-1.png to desktop-{len(shots)}.png\n")
        print(f"{word:>7}  picture  one flat colour  biggest text  smallest")
        for i, (s, f) in enumerate(zip(info, made["flat"])):
            print(f"{i + 1:>7}  {s['pic']:>6.0%}  {f:>14.0%}  {s['big']:>10.0f}px  {s['small'] if s['n'] else 0:>6.0f}px")
        notes = []
        if info[0]["pic"] < (0.02 if info[0]["big"] >= 160 else 0.3):      # a small object on huge letters is a picture too
            notes.append(f"The first {word} has no real picture (largest is {info[0]['pic']:.0%} of it).")
        plain = [str(i + 1) for i, (s, f) in enumerate(zip(info, made["flat"])) if s["pic"] < 0.15 and f > 0.55]
        if plain:
            notes.append(f"Mostly one flat colour with nothing to look at: {word} {', '.join(plain)}.")
        empty = [str(i + 1) for i, (s, f) in enumerate(zip(info, made["flat"])) if s["pic"] >= 0.15 and f > 0.8]
        if empty:
            notes.append(f"There is a picture, but most of the rest is empty: {word} {', '.join(empty)}. Fine on purpose, weak by accident.")
        if len(info) > 3 and sum(s["pic"] >= 0.2 for s in info) < len(info) / 2:
            notes.append(f"Fewer than half of the {word}s have a picture.")
        if not page["real"] and page["system"]:
            notes.append(f"No font was loaded. This is a system font: {', '.join(page['system'][:3])}.")
        if page["missing"]:
            notes.append(f"Asked for but not loaded: {', '.join(page['missing'][:4])}.")
        if moves < 0.002 and not page["running"] and not desk.moved:
            notes.append(f"Nothing moves on the first {word} once it has settled. Fine if scroll or touch does the work.")
        for tab, where in ((desk, ""), (phone, "phone ")):
            if tab.restless:
                notes.append(f"Still moving after the wait, {where}{word} {', '.join(map(str, tab.restless))}: a loop or a video. Those pictures are one moment of it, so judge them and their notes with care.")
        if fps < 30:
            notes.append(f"This browser drew only about {fps} frames a second here, so motion is slower than on a normal screen. The pictures waited for it; judge the motion itself on a real browser.")
        if a.deck and same:
            notes.append(f"Looks the same as the one before, the right arrow may not work: {word} {', '.join(map(str, same))}.")
        told = set()
        for where, items in (("", info), ("phone ", pinfo)):
            for i, s in enumerate(items):
                if s["clash"]:
                    notes.append(f"Words on top of words, {where}{word} {i + 1}: {' ; '.join(s['clash'])}")
                if s["cut"]:
                    notes.append(f"Words cut off at the side, {where}{word} {i + 1}: {' ; '.join(s['cut'])}")
                behind = s["behind"]
                if behind["cut"]:
                    notes.append(f"The canvas picture stops in a straight cut on its {' and '.join(behind['cut'])} edge, {where}{word} {i + 1}. Make the canvas reach the edge of the screen.")
                fresh = {t: c for t, c in behind["weak"] if t not in told}
                told.update(fresh)
                if fresh:
                    notes.append(f"Hard to read, {where}{word} {i + 1}: {' ; '.join(f'{t} ({c}:1)' for t, c in list(fresh.items())[:3])}")
                if behind["cross"]:
                    notes.append(f"Words run over an edge or a busy part, {where}{word} {i + 1}: {' ; '.join(behind['cross'])}")
                if a.deck and s["low"]:
                    notes.append(f"Words cut off at the top or bottom, {where}{word} {i + 1}: {' ; '.join(s['low'])}")
        if a.deck and min(s["small"] for s in info) < 18:
            notes.append(f"Smallest slide text is {min(s['small'] for s in info):.0f}px on a 1280px slide. People at the back can't read under 18px.")
        centres = [s["cx"] for s in info if s["cx"] is not None]
        if a.deck and len(centres) > 3 and max(centres) - min(centres) < 0.2:
            notes.append("The words sit in the same place on every slide. Change the composition of at least two.")
        for w, got in wide.items():
            if got > w + 1:
                notes.append(f"Scrolls sideways at {w}px wide (the page is {got}px).")
        if len(page["gaps"]) > 4:
            notes.append(f"{len(page['gaps'])} visible gaps like {page['gaps'][0]}. Collect them in one place, or leave those parts out.")
        if page["emoji"]:
            notes.append(f"Emoji used as pictures: {' '.join(page['emoji'][:6])}")
        if page["emdash"]:
            notes.append(f"{page['emdash']} em dashes in the text.")
        if page["broken"]:
            notes.append(f"Pictures that did not load: {', '.join(page['broken'][:3])}")
        seen = set()
        for tab, where in ((desk, ""), (phone, " (phone)")):
            for e in tab.events:
                p, text = e.get("params", {}), None
                if e.get("method") == "Runtime.exceptionThrown":
                    d = p["exceptionDetails"]
                    text = d.get("exception", {}).get("description") or d.get("text")
                elif e.get("method") == "Log.entryAdded" and p["entry"]["level"] == "error":
                    text = p["entry"]["text"] + " " + p["entry"].get("url", "")
                elif e.get("method") == "Runtime.consoleAPICalled" and p["type"] == "error":
                    text = " ".join(str(x.get("value", x.get("description", ""))) for x in p["args"])
                if text and "favicon" not in text and text[:90] not in seen and len(seen) < 6:
                    seen.add(text[:90])
                    notes.append(f"Error{where}: {' '.join(text.split())[:220]}")
        print("\nNotes:" if notes else "\nNo notes. Still open the pictures, this only catches simple things.")
        for n in notes:
            print(" -", n)
    finally:
        proc.terminate()
        try:
            proc.wait(10)
        except subprocess.TimeoutExpired:
            proc.kill()
        for _ in range(10):
            shutil.rmtree(profile, ignore_errors=True)
            if not os.path.exists(profile):
                break
            time.sleep(0.4)


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    main()
