# Pictures: find them, cut them out, blend them

Real photos are what separates good work from generated work more than anything else. A page for a small
business often has twenty. This file is how to get them and what to do with them.

## Find

The user's own photos come first. Ask in one line what they have, and look in the folder. For stand-ins:

```
python <this skill folder>/scripts/photos.py find "potter hands" "kiln" "studio pottery"
python <this skill folder>/scripts/photos.py get 3 11 14
```

`find` searches Wikimedia Commons and makes `photos/sheet.png`, one picture with everything numbered. Open it.
`get` downloads the ones you chose in large and writes `credits.txt`. Add `--free` for photos that need no credit.

- It is slow when the site is busy. Give the command five minutes, or run it in the background while you plan.
- It opens the album people on the site keep for that thing, and falls back to a text search. So **search for a
  subject, not for a scene**, by its own name: "swimmer", "heron", "dung beetle", "serrano pepper". "Pool lights
  night" brings back bridges and city halls. No album? Try the plural, the wider thing, or the Latin name.
- **The photo doesn't have to show the event.** Light, season and mood come from the one colour you put on it: a
  swimmer at noon becomes a night swim in deep blue. So look for a strong shape you can cut out.
- **One weak sheet is not a reason to give up.** Do three rounds with other subjects before you decide: the person
  doing it, the object they hold, an animal or plant that stands for it, the thing very close, the thing from above.
  Words only (directions.md, 10) is a choice you make because it is the better idea, not because a search failed.
- Choose hard. Look for one clear subject, good light, a calm area, and an unusual angle or distance. Skip
  tourist snaps, watermarks, dates in the corner, and anything with another shop's logo or name on it.
- Museums are full of cut-out-ready objects on plain backgrounds. Search the name of the museum with the thing.
- Photos of real people: no words in their mouths, and never as "our team" or a customer.
- Put the credits on the page, small, at the end: who took it, the licence, and a link. "CC BY-SA" also
  means the changed photo is shared under the same licence, so tell the user. For print or an advert prefer
  `--free` or their own photos.
- Other stock sites often block scripts. Don't work around that. Ask the user to download from there.

## Crop and size

- Crop to the part that tells the story. Hands instead of the whole room. Fill the frame.
- A licence covers the photo, not the person in it. On a poster or an advert a face looks like that person supports
  it. So for stand-ins take hands, backs and people who can't be recognised, or say clearly that it needs a swap
  before it is published.
- Remove what dates or distracts by cropping it out: tape, plastic, signs, a half person at the edge.
- Give every photo its own size and shape. Save at twice the size it is shown, as WebP or JPEG, about 80%.
- A photo with a white background leaves a white box on a coloured page. Make that section white, cut the object
  out, or use `mix-blend-mode: multiply` on a light colour.
- Where words sit on a photo, use its calm part. If there is none, the words go beside it.

## Cut out

A subject without its background can stand on a letter, in front of a title, on a shelf or on flat colour.

- Automatic: `pip install "rembg[cpu,cli]"`, then `rembg i -m birefnet-general-lite photo.jpg cut.png`. Ask
  before installing it. The first run downloads a model of about 200 MB.
- By hand: PowerPoint and Keynote have Remove Background, and so do Photoshop, Canva and the phone's photo app.
- Before using it, put it on magenta at full size and look at every edge:
  `python -c "from PIL import Image as I;c=I.open('cut.png').convert('RGBA');b=I.new('RGBA',c.size,'#f0f');b.alpha_composite(c);b.save('check.png')"`
  - **A bite**: part of the object is missing, often a shiny or pale part the tool took for background. Never use
    it. Cut again with another model (`birefnet-general`, `isnet-general-use`) or by hand.
  - **Background left in holes and gaps**: inside a chain, a handle, between fingers. Real holes show the page.
  - **A grey or coloured line** around the edge: bring the mask in by a pixel or two.
- A product on pure white needs no cutting on a light flat colour: `mix-blend-mode: multiply`.

### Set it down

A cut-out looks pasted until it belongs to the place it stands in. In this order:

1. **A floor.** A solid band in the page's one colour, a little darker towards the viewer. The object's base goes
   on the band, lower than the feet of the letters, so it is clearly closer than they are.
2. **Contact.** A small, very dark, soft ellipse right under the base, then a wide faint one falling to one side.
   Without the small one it floats.
3. **Light from one side.** A soft shadow on the words behind it, on the same side as the one on the floor.
4. **Colour coming back.** The floor colours the lower half of the object. Multiply the floor's colour over it
   from nothing at the middle to about 60% at the base, inside its own outline, and save that into the file.
5. **A clean edge.** Bring the outline in by two or three pixels, so no line of the old background is left.

```css
.floor  { position: absolute; inset: auto 0 0; height: 25svh; background: linear-gradient(#0000 25%, #0000002e 62%, #0000006b), var(--c); }
.object::before { content: ""; position: absolute; left: -38%; right: 2%; bottom: -5.5%; height: 15%; filter: blur(5px);
  background: radial-gradient(27% 26% at 64% 56%, #000000d9, #0000 100%), radial-gradient(closest-side, #0000008c, #00000040 50%, #0000 100%); }
.object img { position: relative; filter: drop-shadow(-20px 10px 24px #00000059); }
```

## One colour

This is what makes a photo and a layout belong together. Take **one colour out of the photo** (the clay, the
comb, the water, the hat) and use it for everything: the title, the small text, and the photo's own background.
Only the cut-out subject keeps its real colours, so it jumps forward.

1. Paper: a flat tint. Cream is only one option, and the most used one.
2. The photo without its colours, with the one colour multiplied over it.
3. At the edge where it meets the paper, the photo is nothing but that flat colour. It comes through lower down.
   Without this a dark photo looks like smoke on the paper.
4. The title in the same colour, so its feet melt into the photo. Then the subject on top, in full colour.

## Blend: how the photo meets the page

Choose it from the subject, by asking what this thing does at its own edge. **The same blend twice in one set
looks like a template, and so does the one you used last time.**

| Blend | Looks like | Suits |
|---|---|---|
| `smudge` | Colour rubbed into the paper, soft and uneven | Clay, skin, flowers, make-up, food |
| `brush` | Dry horizontal strokes | Water, roads, speed, paint, wind |
| `spray` | Fine grains that get thinner | Dust, sand, spices, concrete, smoke |
| `dots` | Printed halftone | Newspapers, comics, music, old print |
| `cut` | One straight line, and the letters grow out of the block | Buildings, machines, night, anything strict |
| no edge | The whole page is the photo's colour (`cut`, with the paper in the same colour) | One loud subject, sport, animals, sale |

The engine below does all of them. Photo and cut-out must be the same file size, so that they line up.

```html file=blend
<div class="poster">
  <canvas data-photo="photo.jpg" data-blend="smudge" data-colour="#b23a17" data-x="-128" data-y="474" data-w="1540" data-from="520" data-to="840"></canvas>
  <h1 data-fit="30">CLAY</h1>
  <img class="cut" src="cut.png" alt="Two hands around a lump of clay">
</div>
<style>
body { margin: 0; }
.poster { position: relative; overflow: hidden; width: 1080px; height: 1440px; background: #f1ece1; color: #b23a17; }
.poster h1 { position: absolute; left: 0; right: 0; top: 440px; margin: 0; text-align: center; white-space: nowrap; font: 400 478px/.72 'DM Serif Display', serif; }
.poster .cut { position: absolute; left: -128px; top: 474px; width: 1540px; max-width: none; }   /* same x, y and w as the canvas */
</style>
<script>
/* data-x, y, w: where the photo sits. data-from, to: where the blend starts and ends, in px from the top.
   data-light: brighter for dark photos, 1.6 to 2.8. data-wash: how far down the flat colour reaches. */
const rnd = (x, y) => { const n = Math.sin(x * 127.1 + y * 311.7) * 43758.5453; return n - Math.floor(n); };
const soft = (x, y) => { const i = Math.floor(x), j = Math.floor(y), f = x - i, g = y - j, u = f * f * (3 - 2 * f), v = g * g * (3 - 2 * g);
  return (rnd(i, j) * (1 - u) + rnd(i + 1, j) * u) * (1 - v) + (rnd(i, j + 1) * (1 - u) + rnd(i + 1, j + 1) * u) * v; };
const cloud = (x, y) => soft(x, y) * .55 + soft(x * 2.1 + 9, y * 2.1) * .28 + soft(x * 4.3, y * 4.3 + 5) * .17;
const ease = t => { t = Math.min(1, Math.max(0, t)); return t * t * (3 - 2 * t); };
// how much photo is left at x, y. t goes from 0 (paper) to 1 (photo) inside the band
const kinds = {
  smudge: (x, y, t) => { const a = ease(t * 1.3 - .15 + (cloud(x / 150, y / 95) - .5) * .85 * (1 - t * t)); return a + (rnd(x, y) - .5) * 1.5 * a * (1 - a); },
  brush: (x, y, t) => ease((t * 1.25 - .05 + (cloud(x / 520 + 3, y / 5.5) - .5) * 1.25 + (soft(x / 60, y / 2.2) - .5) * .35 - .42) * 7),
  spray: (x, y, t) => rnd(Math.floor(x / 1.5), Math.floor(y / 1.5)) < Math.pow(ease(t + (cloud(x / 150, y / 120) - .5) * .5), 1.6) ? 1 : 0,
  dots: (x, y, t) => { const s = 9, j = Math.round(y / (s * .866)), o = (j & 1) * s / 2, dx = x - (Math.round((x - o) / s) * s + o), dy = y - j * s * .866; return ease((s * .75 * Math.pow(Math.max(0, t), .75) - Math.hypot(dx, dy)) * 1.4 + .5); },
  cut: (x, y, t) => t >= 1 ? 1 : 0
};
async function blend(c) {
  const d = c.dataset, n = k => +d[k], box = c.parentElement.getBoundingClientRect(), W = Math.round(box.width), H = Math.round(box.height), k = 2, y0 = n('from'), y1 = n('to');
  const im = new Image(); im.src = d.photo; await im.decode();
  c.width = W * k; c.height = H * k; c.style.cssText = 'position:absolute;inset:0;width:100%;height:100%';
  const g = c.getContext('2d'), w = n('w') * k, h = w * im.height / im.width, x = n('x') * k, y = n('y') * k;
  // one colour: the photo without colour, then the title's colour multiplied over it
  if (d.colour) g.filter = `grayscale(1) brightness(${d.light || 1.6}) contrast(${d.contrast || 1})`;
  g.drawImage(im, x, y, w, h); g.filter = 'none';
  if (d.colour) { g.globalCompositeOperation = 'multiply'; g.fillStyle = d.colour; g.fillRect(0, 0, W * k, H * k); g.globalCompositeOperation = 'source-over';
    // at the edge there is only the flat colour. The photo comes through below it
    const e = g.createLinearGradient(0, y1 * k, 0, (y1 + (n('wash') || 260)) * k), [R, G, B] = [1, 3, 5].map(i => parseInt(d.colour.slice(i, i + 2), 16));
    for (let i = 0; i <= 8; i++) e.addColorStop(i / 8, `rgba(${R},${G},${B},${1 - ease(i / 8)})`);
    g.fillStyle = e; g.fillRect(0, 0, W * k, H * k); }
  const m = document.createElement('canvas'); m.width = W * k; m.height = H * k; const q = m.getContext('2d'), top = Math.round(y0 * k), hh = Math.round((y1 - y0) * k), f = kinds[d.blend];
  q.fillRect(0, y1 * k, W * k, H * k);
  if (f && hh > 0) { const p = q.createImageData(W * k, hh); for (let j = 0; j < hh; j++) for (let i = 0; i < W * k; i++) p.data[(j * W * k + i) * 4 + 3] = 255 * Math.min(1, Math.max(0, f(i / k, j / k + y0, j / hh))); q.putImageData(p, 0, top); }
  g.globalCompositeOperation = 'destination-in'; g.drawImage(m, 0, 0);
}
// the title as wide as the page, with a margin on both sides
const fit = h => { const r = document.createRange(), box = h.parentElement.clientWidth - 2 * h.dataset.fit; r.selectNodeContents(h); for (let i = 0; i < 2; i++) h.style.fontSize = parseFloat(getComputedStyle(h).fontSize) * box / r.getBoundingClientRect().width + 'px'; };
document.fonts.ready.then(async () => { document.querySelectorAll('h1[data-fit]').forEach(fit); await Promise.all([...document.querySelectorAll('canvas[data-photo]')].map(blend)); document.documentElement.dataset.ready = 1; });
</script>
```

- Start the blend at the middle of the title and end it just under its feet. Tune `data-light` until the
  background is the title's colour and not black.
- For `cut`, start and end are the same number, a few pixels above the feet of the letters, so they sink into it.
- Opened from disk this works. Save it as a picture with
  `python <this skill folder>/scripts/look.py poster.html --save poster.png --size 1080x1440`, and add `--scale 2` for print.
- On a web page, save the finished blend as one WebP and use that. Don't make visitors compute it.
