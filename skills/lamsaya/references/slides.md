# Slides and presentations

A deck is one story told with pictures, with a person talking next to it. The beginner version is a title,
a small diagram and a list, six times. Don't make that.

## Plan it

1. **What should they remember tomorrow?** One sentence. Every slide helps it or goes.
2. **One set of photos.** Find them first (`pictures.md`): one per slide or close to it, from the same world and
   in the same kind of light. The last slide can come back to the first picture, and now they understand it.
3. **One idea per slide, and the title says it.** "The arch pushes sideways", not "Forces". Reading only
   the titles should tell the story.
4. Write the line for each slide and what the picture does there, before any code.

## Each slide

- The photo leads: half the slide or more, often all of it, on two slides out of three. When an idea needs a
  diagram, make one clear diagram that fills the slide, with the real names on it. Don't decorate with it.
- Few words. About 25 if someone will speak, up to 60 if the deck is sent to be read. The rest goes in
  speaker notes.
- Sizes on a 1280 x 720 slide: titles 56 to 110 px, text 24 or more, labels on pictures 18 or more.
- Labels sit on the thing they name, with the same word the text uses.
- Keep words inside one calm area. Never across an edge where the background changes.
- Change the shape from slide to slide: one photo edge to edge with a short line, a word as wide as the slide
  behind a person, one huge number, a very close crop, a small photo alone in space, two states side by side, a
  question with nothing else.
- Words on the left and the picture on the right on every slide is a list with pictures. Put the
  words where the photo is calm: top, bottom, right, or across it.
- Use the whole slide. Small things floating in empty space are the usual problem.
- No agenda slide, no "Thank you" slide, no list by default, no row of three cards.
- Facts are checked. If a picture isn't to scale, the slide says so.

**For a class**: ask before you explain. Put the question on the slide with the picture, then answer it on
the next one. Give them one thing to try or guess, like a slider the teacher can drag.
**For a pitch**: the first slide shows the thing working, and the last one shows what happens next.

## The opening slide

Recipe 1 in `posters.md` works as well on a slide as on a poster: one word as wide as the slide, the person or
thing standing in front of it, and the photo's background in the same colour as the word. Use it for the title
and for one or two chapter slides. Each one gets its own blend and its own colour, and the slides between
them stay calm. On every slide it turns into wallpaper.

On a wide slide the word is about half the height. Put the small line in a calm corner of the photo.

## A PowerPoint file

The opening slide is three layers, so the title stays real text that anyone can change:

1. the paper and the blended photo as one picture, made with the engine in `pictures.md` (hide the title and the
   cut-out, then `look.py page.html --save back.png --size 1600x900 --scale 1.6`)
2. the title in a text box
3. the cut-out subject as a PNG with a transparent background, in front

```python file=opening
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Emu, Pt

deck = Presentation()
deck.slide_width, deck.slide_height = Emu(12192000), Emu(6858000)      # 16:9
px = 12192000 / 1600                                                    # one pixel of a 1600 x 900 design
slide = deck.slides.add_slide(deck.slide_layouts[6])

def words(text, x, y, w, h, size, colour, font, bold=False, centre=False):
    box = slide.shapes.add_textbox(*[Emu(int(v * px)) for v in (x, y, w, h)])
    box.name, f = text[:24], box.text_frame
    f.margin_left = f.margin_right = f.margin_top = f.margin_bottom = 0
    f.word_wrap, f.vertical_anchor = False, MSO_ANCHOR.MIDDLE
    p = f.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER if centre else PP_ALIGN.LEFT
    r = p.add_run()
    r.text, r.font.size, r.font.bold, r.font.name = text, Pt(size * .6), bold, font
    r.font.color.rgb = RGBColor.from_string(colour)

slide.shapes.add_picture("back.png", 0, 0, deck.slide_width)
words("LATE", 0, 80, 1600, 500, 590, "1C5A3C", "Arial", True, True)
slide.shapes.add_picture("cut.png", 0, Emu(int(96 * px)), deck.slide_width)      # same place and size as in back.png
words("The studio opens when the day ends.", 52, 806, 600, 40, 24, "E7EADF", "Arial")
deck.save("deck.pptx")
```

- Someone without code can do the same: duplicate the photo, Remove Background on the copy, send the title
  between the two, and set the lower photo to one colour under Picture Format, Color.
- Fonts must exist on the computer that shows it. Use one that is surely there, or tell the user which one to
  install or embed.
- Place photos edge to edge, at least 1920 px wide. All words stay real, editable text.
- The Morph transition can move or grow a photo when two slides have it under the same name.
- Turn the finished file into pictures (LibreOffice: `soffice --headless --convert-to pdf`) and look at
  every slide.

## An HTML deck

The photos stay on one stage behind all slides and the words change on top. It fills any screen, and on a
phone held upright the words move under the picture. `setStage` gets a number that runs from slide to slide, so
it can move or scale a photo, grow a small one until it fills the screen, or drive a diagram. For a hard cut from
photo to photo, use `Math.round(v)`.

```html file=deck
<div class="stage" aria-hidden="true"><!-- your photos or a diagram. This one is a placeholder that reads setStage(v) -->
  <svg viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice" width="100%" height="100%"><rect width="1600" height="900" fill="#e8c58f"/><circle id="demo" cx="1100" cy="450" r="260" fill="#a13d21"/></svg>
</div>
<main class="deck">
  <section class="slide"><h1>The title says the point</h1><p>One short line under it.</p></section>
  <section class="slide right"><h2>Then look closer</h2><p>The picture has moved, so this can be short.</p></section>
  <section class="slide low"><h2>And back again</h2></section>
</main>
<nav class="go"><button data-go="-1" aria-label="Back">←</button><button data-go="1" aria-label="Next">→</button></nav>
<style>
html, body { margin: 0; height: 100%; overflow: hidden; }
.stage { position: fixed; inset: 0; }
.deck { position: fixed; left: 50%; top: 50%; width: 1280px; height: 720px; transform: translate(-50%, -50%) scale(var(--s, 1)); }
.slide { position: absolute; inset: 0; padding: 56px 64px; display: flex; flex-direction: column; justify-content: center; align-items: flex-start;
  opacity: 0; visibility: hidden; transition: opacity .25s, visibility 0s .25s; }
.slide.now { opacity: 1; visibility: visible; transition: opacity .45s .3s; }
.slide.right { align-items: flex-end; } .slide.low { justify-content: flex-end; }
.slide > * { max-width: 560px; margin: 0; }
.slide h1 { font-size: 104px; line-height: .92; } .slide h2 { font-size: 68px; line-height: 1; } .slide p { font-size: 27px; line-height: 1.45; margin-top: 22px; }
.go { position: fixed; right: 20px; bottom: 16px; opacity: 0; transition: opacity .2s; } body:hover .go, .go:focus-within { opacity: .75; }
.go button { width: 48px; height: 48px; font-size: 20px; }
@media (max-aspect-ratio: 1/1) {
  .stage { bottom: 38%; } .deck { inset: auto 0 0; width: auto; height: 42%; transform: none; background: var(--paper, #fff); }
  .slide { padding: 22px 22px 70px; align-items: flex-start !important; justify-content: flex-start !important; }
  .slide h1, .slide h2 { font-size: 34px; } .slide p { font-size: 18px; margin-top: 10px; } .go { opacity: 1; }
}
</style>
<script>
const slides = [...document.querySelectorAll('.slide')], calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
let now = Math.min(slides.length - 1, Math.max(0, (parseInt(location.hash.slice(1)) || 1) - 1)), shown = now;
const fit = () => document.documentElement.style.setProperty('--s', Math.min(innerWidth / 1280, innerHeight / 720));
function go(n) { now = Math.max(0, Math.min(slides.length - 1, n)); slides.forEach((s, i) => { s.classList.toggle('now', i === now); s.inert = i !== now; }); history.replaceState(null, '', '#' + (now + 1)); }
addEventListener('resize', fit); fit(); go(now);
addEventListener('keydown', e => {
  if (e.target.matches?.('input, textarea, select')) return;
  if (['ArrowRight', 'ArrowDown', 'PageDown', ' '].includes(e.key)) { e.preventDefault(); go(now + 1); }
  if (['ArrowLeft', 'ArrowUp', 'PageUp'].includes(e.key)) { e.preventDefault(); go(now - 1); }
  if (e.key === 'Home') go(0); if (e.key === 'End') go(slides.length - 1);
  if (e.key === 'f') document.documentElement.requestFullscreen?.();
});
document.querySelectorAll('[data-go]').forEach(b => b.onclick = () => go(now + +b.dataset.go));
let x0 = null; addEventListener('touchstart', e => x0 = e.touches[0].clientX, { passive: true });
addEventListener('touchend', e => { const d = e.changedTouches[0].clientX - x0; if (Math.abs(d) > 50 && !e.target.closest('input')) go(now - Math.sign(d)); });

// The picture: one set of numbers per slide. Anything between two slides is a mix of both.
const states = [{ x: 1100, y: 450, r: 260 }, { x: 420, y: 520, r: 560 }, { x: 1100, y: 380, r: 260 }];
function setStage(v) {
  const i = Math.min(states.length - 2, Math.floor(v)), t = v - i, m = k => states[i][k] + (states[i + 1][k] - states[i][k]) * t;
  const c = document.getElementById('demo'); c.setAttribute('cx', m('x')); c.setAttribute('cy', m('y')); c.setAttribute('r', m('r'));
}
(function tick() { shown = calm || Math.abs(now - shown) < .001 ? now : shown + (now - shown) * .085; setStage(shown); requestAnimationFrame(tick); })();
</script>
```

Parts that only belong to some slides get their own strength: `strength = Math.max(0, 1 - Math.abs(v - 3))`
is full on the fourth slide and gone on the next. On a phone the stage is tall and narrow, so check that the
important part is still in view.

## Check

1. `python <this skill folder>/scripts/look.py deck.html --deck <number of slides>`. Look at each slide,
   on the desktop and phone sheets.
2. Read only the titles. Is that the story?
3. Stand three metres away, or shrink the slide to a quarter. Is the point still clear?
4. Nothing cut off, no words over a busy part, no label far from its thing.
5. Keys, buttons and swipe work, and pressing fast doesn't break it.
