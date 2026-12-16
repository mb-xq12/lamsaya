# Build: things that move, turn or get used

Tested engines. Keep the mechanics and replace the object, the colours and the light with the subject's own.

**Read this first.** Code is for things people turn, use or watch change. It is not for making the main
picture: a still 3D object or a drawn scene in place of a photo looks generated, however well it is lit. For
pictures go to `pictures.md`.

| You need | Recipe |
|---|---|
| A product people can turn around, from its real shape | 1. 3D stage |
| One picture that changes while the words scroll | 2. Sticky stage |
| Opening, appearing, answering | 3. Motion |
| Letters | 4. Type |

## 1. 3D stage

One real object on the page's own background, lit like a product photo. Let the canvas cover the whole
first screen and move the object sideways with `cam.setViewOffset` or its position. If the canvas is only
as wide as a column, the floor and the shadow end in a straight cut.

```html file=stage
<canvas id="stage" role="img" aria-label="A brass hand bell. Push it and it swings."></canvas>
<script type="importmap">{"imports":{
"three":"https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.js",
"three/addons/":"https://cdn.jsdelivr.net/npm/three@0.170.0/examples/jsm/"}}</script>
<script type="module">
import * as THREE from 'three';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';

const canvas = document.getElementById('stage');
const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
const gl = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true });
gl.setPixelRatio(Math.min(devicePixelRatio, 2));
gl.toneMapping = THREE.ACESFilmicToneMapping;
gl.shadowMap.enabled = true;
gl.shadowMap.type = THREE.VSMShadowMap;                   // the only type with a really soft edge

const scene = new THREE.Scene();
scene.environment = new THREE.PMREMGenerator(gl).fromScene(new RoomEnvironment(), 0.04).texture;
scene.environmentIntensity = 0.45;                        // low, so the key light gives the shape
const cam = new THREE.PerspectiveCamera(24, 1, 0.1, 60);  // 20 to 30 looks like a photo, 50 like a game
cam.position.set(0, 3.4, 12.5); cam.lookAt(0, 1.75, 0);

const key = new THREE.DirectionalLight('#ffe2bd', 3);     // warm key from one side
key.position.set(-5, 7, 4); key.castShadow = true;
key.shadow.mapSize.set(1024, 1024); key.shadow.radius = 9; key.shadow.blurSamples = 25; key.shadow.bias = -0.0005;
Object.assign(key.shadow.camera, { left: -4, right: 4, top: 4, bottom: -4, far: 24 });
const rim = new THREE.DirectionalLight('#a9c8ff', 1.6);   // cool light from behind, draws the edge
rim.position.set(5, 4, -6);
scene.add(key, rim);

const floor = new THREE.Mesh(new THREE.PlaneGeometry(40, 40), new THREE.ShadowMaterial({ opacity: 0.38 }));
floor.rotation.x = -Math.PI / 2; floor.receiveShadow = true; scene.add(floor);

// A texture drawn in code: a perfectly even material looks fake.
function texture(w, h, draw, rx = 1, ry = 1) {
  const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h);
  const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(rx, ry); t.anisotropy = 8;
  return t;
}
const scratches = texture(512, 512, (g, w, h) => {
  g.fillStyle = '#808080'; g.fillRect(0, 0, w, h);
  for (let i = 0; i < 1600; i++) {
    const v = 90 + Math.random() * 90 | 0; g.strokeStyle = `rgba(${v},${v},${v},.35)`; g.lineWidth = Math.random() * 1.4;
    const x = Math.random() * w, y = Math.random() * h; g.beginPath(); g.moveTo(x, y); g.lineTo(x + 30 + Math.random() * 90, y + Math.random() * 4); g.stroke();
  }
}, 3, 1);

const brass = new THREE.MeshPhysicalMaterial({ color: '#c8963e', metalness: 1, roughness: 0.34, roughnessMap: scratches, bumpMap: scratches, bumpScale: 0.6 });
const wood = new THREE.MeshPhysicalMaterial({ color: '#4b2415', roughness: 0.45, clearcoat: 0.6, clearcoatRoughness: 0.25 });
const turned = (points, mat) => new THREE.Mesh(new THREE.LatheGeometry(new THREE.SplineCurve(points.map(p => new THREE.Vector2(...p))).getPoints(90), 128), mat);

const thing = new THREE.Group();
// The profile goes up the outside and back down the inside, so the wall has thickness and a lip.
thing.add(turned([[1.12, -2.1], [1.17, -2.04], [1.1, -1.9], [0.84, -1.5], [0.72, -0.9], [0.6, -0.35], [0.3, -0.1], [0.02, -0.06]], brass));
thing.add(turned([[0.02, -0.16], [0.28, -0.2], [0.52, -0.45], [0.64, -0.95], [0.77, -1.5], [1.04, -1.93], [1.08, -2.06], [1.12, -2.1]], brass));
thing.add(turned([[0.02, 1.16], [0.2, 1.1], [0.23, 0.9], [0.13, 0.6], [0.2, 0.25], [0.24, 0.02], [0.14, -0.06], [0.02, -0.07]], wood));
thing.traverse(m => { if (m.isMesh) { m.castShadow = true; m.material.side = THREE.DoubleSide; } });
thing.position.y = 2.35; scene.add(thing);

// Pointer moves it like a weight on a spring, a push gives it speed. It settles by itself.
let tx = 0, ax = -0.18, vx = 0, spin = 0.5, turn = 0;
addEventListener('pointermove', e => { const b = canvas.getBoundingClientRect(); tx = Math.max(-1, Math.min(1, (e.clientX - b.left) / b.width * 2 - 1)) * 0.22; });
canvas.addEventListener('pointerdown', e => { vx += e.offsetX < canvas.clientWidth / 2 ? 2.4 : -2.4; });

function size() {
  const w = canvas.clientWidth, h = canvas.clientHeight; if (!w || !h) return;
  gl.setSize(w, h, false); cam.aspect = w / h; cam.fov = w < h ? 34 : 24; cam.updateProjectionMatrix();
}
new ResizeObserver(() => { size(); gl.render(scene, cam); }).observe(canvas); size();

let on = true, last = 0;
new IntersectionObserver(([e]) => { on = e.isIntersecting; }).observe(canvas);   // no work when off screen
gl.setAnimationLoop(now => {
  const dt = Math.min(0.033, (now - last) / 1000); last = now;
  if (!on || document.hidden) return;
  vx += ((tx - ax) * 26 - vx * 1.9) * dt; ax += vx * dt; turn += calm ? 0 : dt * spin * 0.25;
  thing.rotation.set(0, turn, calm ? 0 : ax);
  gl.render(scene, cam);
});
</script>
```

**Making it look real.** This is where most 3D pages fail.

- Sharp edges give it away. Use `RoundedBoxGeometry` (three/addons), `ExtrudeGeometry` with a bevel, or a
  lathe profile with a curve at every corner. A real edge catches a thin line of light.
- Build with parts: the body, the rim, the handle, the screw, the label, the cable. Eight small parts beat
  one smooth shape. Give walls thickness.
- Nothing is perfectly even. Vary colour, roughness and size a little, and turn repeated things a few
  degrees. For something made by hand, push the vertices with low noise, then `computeVertexNormals()`.
- Put it in its world: something under it, something beside it, something out of frame.
- Many copies: `InstancedMesh`. Glass: `transmission: 1, thickness: 0.5, roughness: 0.05`. Cloth:
  `sheen: 1`. Skin, wax, fruit: a warm `emissive` at very low strength fakes light passing through.
- A strong side light, a weak fill and a cool edge light. If everything is equally bright, it's flat again.
- Keep the still picture: save one frame and put it behind the canvas as a background image, so the page
  is fine if WebGL or the library doesn't load.

## 2. Sticky stage

One picture stays while the words scroll past, and the scroll moves the picture from state to state.

```html file=story
<section class="story">
  <div class="stick"><div class="stage" aria-hidden="true"><!-- photos, a drawing or recipe 1 goes here and reads the number below --></div></div>
  <ol>
    <li><h2>First state</h2><p>What you are looking at, in two lines.</p></li>
    <li><h2>Second state</h2><p>What changed, and why it matters.</p></li>
    <li><h2>Third state</h2><p>How it ends.</p></li>
  </ol>
</section>
<style>
.story { position: relative; }                                  /* no overflow: hidden on any parent, it breaks sticky. Use clip */
.stick { position: sticky; top: 0; height: 100svh; }
.stage { position: absolute; inset: 0; }
.story ol { position: relative; margin: -100svh 0 0; padding: 0; list-style: none; pointer-events: none; }
.story li { min-height: 100svh; display: grid; align-content: center; justify-items: start; padding: 0 6vw; }
.story li > * { max-width: 24ch; pointer-events: auto; }
.story li:nth-child(even) { justify-items: end; }
@media (max-width: 700px) { .story li { align-content: end; padding-bottom: 9vh; } }
</style>
<script>
const story = document.querySelector('.story'), steps = story.querySelectorAll('li').length;
const ease = t => t * t * (3 - 2 * t);
let shown = 0;
(function tick() {
  const b = story.getBoundingClientRect();
  const raw = Math.max(0, Math.min(steps - 1, -b.top / innerHeight));      // 0, 1, 2 ... one per step
  const goal = Math.floor(raw) + ease(Math.min(1, Math.max(0, (raw % 1 - .2) / .6)));   // rests on each state
  shown += (goal - shown) * (matchMedia('(prefers-reduced-motion: reduce)').matches ? 1 : .12);
  if (b.bottom > 0 && b.top < innerHeight) window.setStage?.(shown);       // your drawing: setStage(0 to steps - 1)
  requestAnimationFrame(tick);
})();
</script>
```

`setStage` moves real values: a camera, a colour of light, a shape between two outlines, parts along an
axis. Write each state as a small object of numbers and mix the two nearest ones.

## 3. Motion

- **Opening, under 1.4 s in total.** The light or the scene first, the object second, the heading third,
  the rest together. Only one of them is the main moment. Never hide the page behind a loader for this.
- **Appearing on scroll.** Only for pictures and large things, each in a way that suits it: the drawer
  slides, the paper unrolls, the lamp switches on. Not the same fade-up on every block.
- **Answering.** Things people can press react within 100 ms, in the way that object would.
- **Changing one thing for the next** (a product, a photo, the whole colour). Ask what changes this thing in real
  life and use that: glaze covers a pot, a shutter closes, a page turns, a number flips on a board, a train
  passes the window. Recipe below. A hard cut is a good answer too. A cross-fade is the one nobody remembers.
- **Alive while still.** One slow thing in the background, like steam, light or a swinging sign, at a
  speed you notice only after a while.
- **Small things that make it feel right:**
  - A dialog or popover enters from `scale(.97)` with the fade, not from 0: 250 ms,
    `cubic-bezier(.32,.72,0,1)`. From 0 it looks like it came from nowhere.
  - A pressed button goes to `scale(.97)` in about 150 ms and springs back.
  - A wrong field shakes once (x: 0, -10, 10, -6, 6, -3, 0 over 360 ms), with the written message beside it.
  - A stepper slides the next step in from the right and Back from the left (`translate` 100%, 350 ms,
    `cubic-bezier(.77,0,.175,1)`). A fade loses the direction.
  - An accordion opens smoothly to its real height: `:root { interpolate-size: allow-keywords }`, then
    `transition: height` from 0 to `auto` with `overflow: clip`.
  - Move things with `transform` and `opacity`. Animating `left`, `top`, `width` or `height` repaints every
    frame and stutters.
  - Switching light and dark: add `.theme-switching * { transition: none !important }` for that one frame,
    or every element fades at its own speed and it looks broken.
  - Tooltips: the first one waits about 600 ms; once one is open, the next opens at once for about 300 ms.
  - When a drag ends, the spring starts at the speed of the hand (its velocity), not from zero, so it carries on
    the movement instead of restarting it.
  - Dragging past the end of a carousel or list moves less and less (`64 * over / (over + 150)`) and springs
    back on release. A hard stop feels broken.
- Content must be visible without JavaScript. Add a class from a script before hiding anything:

```html file=reveal
<script>document.documentElement.classList.add('js')</script>
<style>
.js [data-in] { opacity: 0; transform: translateY(28px) rotate(-1.2deg); transition: opacity .7s, transform .9s cubic-bezier(.2,.8,.2,1); transition-delay: calc(var(--i, 0) * 90ms); }
.js [data-in].in { opacity: 1; transform: none; }
@media (prefers-reduced-motion: reduce) { .js [data-in] { transform: none; transition-duration: .2s; } }
</style>
<script>
const seen = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); seen.unobserve(e.target); } }), { threshold: .2 });
addEventListener('DOMContentLoaded', () => document.querySelectorAll('[data-in]').forEach(e => seen.observe(e)));
</script>
```

**Cover, swap, uncover.** The new colour covers the screen, the content is swapped while nobody can see it, and the
cover leaves. Here it is a liquid: it rises evenly and drains like a tank, fast and then slower, `(1 - t)²`. That
belongs to glaze, paint or the sea. For your subject write another `shape()`: two shutter halves, a sheet of
paper, a row of tiles. Curves stay wide and soft, about two waves per screen, because many small ones look like grass.

```html file=cover
<section class="swap"><h1></h1><svg aria-hidden="true"><path/></svg><button class="next">Next</button></section>
<style>
.swap { position: relative; height: 100svh; overflow: clip; color: var(--c); background: var(--paper); }
.swap svg { position: absolute; inset: 0; width: 100%; height: 100%; pointer-events: none; }
.next { position: absolute; left: 24px; bottom: 24px; height: 72px; padding: 0 40px; border: 0; background: #fff; color: #111; font: inherit; font-size: 22px; font-weight: 700; transform-origin: 50% 100%; transition: transform .6s var(--spring, ease-out); }
.next:active { transform: scale(1.07, .935); transition: transform .09s ease-out; }
</style>
<script>
const items = [['One', '#a3481d', '#f4e4d6'], ['Two', '#1f46a3', '#dde6f1'], ['Three', '#56641f', '#e9ecd6']];   // your photos and their colours
const box = document.querySelector('.swap'), path = box.querySelector('path'), still = matchMedia('(prefers-reduced-motion: reduce)').matches;
let at = 0, busy = false;
const put = () => { const [name, c, paper] = items[at]; box.querySelector('h1').textContent = name; box.style.setProperty('--c', c); box.style.setProperty('--paper', paper); };
const shape = (y, amp, t) => {                                    // a surface at height y
  const W = box.clientWidth, H = box.clientHeight, P = [];
  for (let i = 0; i <= 48; i++) { const x = i / 48; P.push([x * W, y + amp * (Math.sin(x * 7.5 + t * 4.2) * .6 + Math.sin(x * 3.1 - t * 2.7) * .4)]); }
  let d = `M0 ${H + 9}L0 ${P[0][1]}`;
  for (let i = 1; i < 48; i++) d += `Q${P[i]} ${(P[i][0] + P[i + 1][0]) / 2} ${(P[i][1] + P[i + 1][1]) / 2}`;
  return d + `L${W} ${P[48][1]}L${W} ${H + 9}Z`;
};
function change() {
  if (busy) return;                                               // a press in the middle is ignored, it never restarts halfway
  at = (at + 1) % items.length;
  if (still) return put();
  busy = true; path.style.fill = items[at][1];
  const H = box.clientHeight, up = 900, down = 1900, t0 = performance.now(); let swapped = false;
  requestAnimationFrame(function step(now) {
    const t = Math.max(0, now - t0);
    if (t < up) { const u = t / up; path.setAttribute('d', shape(H + 40 - (1 - Math.cos(Math.PI * u)) / 2 * (H + 80), 30 * Math.sin(Math.PI * u), t / 1000)); }
    else {
      if (!swapped) { swapped = true; put(); }
      const u = Math.min(1, (t - up) / down);
      path.setAttribute('d', shape(H + 40 - (1 - u) ** 2 * (H + 80), 26 * Math.exp(-2 * u), t / 1000));
      if (u === 1) { path.removeAttribute('d'); busy = false; return; }
    }
    requestAnimationFrame(step);
  });
}
// A real spring for CSS: z is how fast it calms down (.3 bouncy, .7 firm), w how quick it is.
const spring = (z, w, n = 36) => { const q = Math.sqrt(1 - z * z); return `linear(${Array.from({ length: n + 1 }, (_, i) => { const t = i / n; return i === n ? 1 : (1 - Math.exp(-z * w * t) * (Math.cos(w * q * t) + z / q * Math.sin(w * q * t))).toFixed(3); })})`; };
document.documentElement.style.setProperty('--spring', spring(.33, 19));
put(); box.querySelector('.next').onclick = change;
</script>
```

Words people need stay readable the whole time. If it runs by itself, let it go round once and then rest, and not
while the pointer is on a button. Then film it: `look.py <page> --film ".next"`.

## 4. Type

Most good pages use one plain, strong family for everything, from 14 px to 400 px. Start there. Take a display
face when the subject already has its own lettering, like a painted sign, a stamp or a ticket, or for one
huge word on a poster.

| What it does | Look at (all on Google Fonts) |
|---|---|
| Plain, does everything | Host Grotesk, Hanken Grotesk, Schibsted Grotesk, Familjen Grotesk, Onest, Geologica, Funnel Display, Rethink Sans, Radio Canada Big, Special Gothic, Albert Sans |
| Plain and very wide | Special Gothic Expanded One, Zalando Sans Expanded, Unbounded, Krona One |
| Narrow, so a word can be very tall | League Gothic, Big Shoulders, Antonio, Sofia Sans Extra Condensed, Special Gothic Condensed One, Saira Extra Condensed, Barlow Condensed |
| Heavy serif for one huge word | DM Serif Display, Abril Fatface, Bodoni Moda, Rozha One, Chonburi, Libre Caslon Condensed |
| Painted on shop signs | Chango, Shrikhand, Lilita One, Londrina Solid, Caveat Brush, Yatra One |
| Stamped, cut, industrial | Big Shoulders Stencil, Saira Stencil One, Stick No Bills, Staatliches |
| Wood type, old printing | Rye, Bevan, Ultra, Holtwood One SC, IM Fell Double Pica, Goudy Bookletter 1911 |
| Brush and ink | Reggae One, Potta One, Yuji Boku, Dela Gothic One |
| Typewriter, for small notes on a poster | Courier Prime, Cutive Mono, Special Elite |
| Arabic and Latin in one family | Alexandria, Cairo, Readex Pro, Rubik, El Messiri, Lalezar, Rakkas |
| **Long text**, with a serif | Literata, Newsreader, Source Serif 4, Spectral, Alegreya, Vollkorn |

Try three with the real words before choosing, and don't take the first one in the row.

Worn out by generated work, so only with a reason: Inter, Poppins, Montserrat, Space Grotesk, DM Sans,
Playfair Display, Fraunces, Instrument Serif, Bebas Neue, Syne, Figtree.

Load with `<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>` and one Google Fonts
stylesheet with only the weights you use and `display=swap`. Set large text tight (`line-height: .85` to
`1`, small negative letter spacing) and body text open (`1.45` to `1.6`). Check the result in `look.py`: it
says which fonts really arrived.
