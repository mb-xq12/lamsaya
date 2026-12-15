# Websites, landing pages and HTML pages

For slides use `slides.md`. For photos, cut-outs and blends use `pictures.md`.

## The first screen

It decides everything. In two seconds someone should see what this is about without reading.

- A real photo or a real object leads, together with very large words. There is one subject, and it
  stands in front of the words: the jug covers the end of the name, the word passes behind a person, the
  small line sits in the calm corner of the photo.
- All of the big words, the line and the button fit on the first screen, at 1280 x 720 too. Size the words by
  height as well as width: `font-size: min(24vw, 46vh)`. Nothing is cut by accident.
- One line says what it is in plain words: "Evening pottery classes". One main action is enough.
- The rest is placed at the edges of the grid: the menu on one side, the short line and the button on the other.
- No dark layer over the photo to save the text. Choose another photo or move the words.
- On a phone, recompose it. Break the big word over lines, let the subject stand under it and overlap its feet, and
  bring the button into view. The subject still touches or crosses the words there: no empty band of colour
  between them.

## The main button

One action, made for this subject. In this order:

1. **Size and place.** A target is reached faster when it is big and close (Fitts's law). On a page that sells, 60 to
   80 px high, right beside the line that gives the reason to press it. On a phone, low on the screen.
2. **The only one of its kind.** The odd one out is noticed and remembered (the isolation effect). One solid block
   in a colour that nothing else on the screen has. Everything else people can press is plain text.
3. **Shape.** A square-cornered rectangle with a good label is always fine. When the subject has a simple outline,
   borrow it: a bowl for a pottery, a ticket for a cinema, a paper tag for a second-hand shop. If it needs
   explaining, go back to the rectangle. Draw it as a mask on `::before`, so the text and the focus ring stay whole.
4. **Press.** Down in under 100 ms, then back on a spring (build.md, 3). A soft thing gets wider as it gets lower
   and keeps its area: `scale(1.07, .935)`. A hard thing only moves.
5. **Label.** What happens next: "Ask for a place", not "Learn more".

This makes it easy to find and good to press. It doesn't prove that more people will, so don't promise that.

## The rest of the page

- Plan five to seven sections as one line each: what it says, **which photo** and **what shape it has**. If
  two neighbours have the same shape, change one.
- Shapes to mix: a photo edge to edge, one sentence alone and very large, a small photo in a lot of space, two
  unequal columns at different heights, a shelf of things people can drag, hard cuts in one frame, something
  to use, a sticky stage (build.md, 2), a dense useful part.
- Flat backgrounds: white, the one colour, and the photos themselves. The change from one to the next is a
  clean edge. No waves, no torn paper, no texture.
- Square corners on photos. No frame, no shadow and no rotation around them.
- A small photo still has to read: at least a quarter of the width on a desktop and most of the width on a phone.
  A photo of a small detail (a worn part, a stitch, a ring) always goes big.
- On a phone, a landscape photo in a full-height box becomes a thin strip zoomed until it blurs. Give it its own
  shape there (its own ratio, square at most), set `object-position` on the subject, and leave out
  `background-attachment: fixed`.
- Give photos their own rhythm of size: 100%, then 20%, then 60% off the edge. Their tops and bottoms line up with
  something: a line of text, another photo, the grid.
- A section with only a heading, a paragraph and rows needs a photo, or it needs to be one very good sentence.
- The footer is the last thing people see. Give it an ending: a large photo, the name once more, the button.

## Where pictures come from, in order

1. The user's own photos. Ask what they have.
2. Open collections, with credit (`pictures.md`). Never shown as the user's own place, people or work.
3. An image tool, only if the user wants it. Never for people, places or products that are supposed to be real.

Not in code. A drawn or 3D stand-in for a photo is the fastest way to look generated. Say clearly what is a
stand-in and what kind of photo should replace it.

## Structure

- Navigation is a plain horizontal top bar, part of the picture, and not a floating rounded capsule.
- Badge corners about 4px. Even `rounded-md` reads as a pill at badge size, and
  `border-radius: 999px` or `rounded-full` always does.
- Buttons: solid fill, plain sentence-case text. The main one is described above.
- Long explanations go in captions or a details view.
- One file when the user asked for one file. Libraries from a CDN with a fixed version number.

## Diagrams and SVG

- Text inside a drawn box sits at the box centre (`text-anchor="middle"` at the centre x, vertically
  centred too). Off-centre labels read as sloppy.
- Long explanations go in the HTML caption, never in SVG `<text>`. SVG text can't wrap and overflows on
  phones.
- If a drawing is too dense for a phone, simplify it: show one branch in full and the rest reduced.
  Don't make people pan sideways to find content.

## Check

1. `python <this skill folder>/scripts/look.py <page>`: look at both sheets, fix the weakest parts, look
   again.
2. Run the scan on the source or the built output:
   `python -I <this skill folder>/scripts/scan.py <folder or files>`.
   Hits are candidates, not verdicts: light on a surface, a sky or a round lamp is fine. Judge each hit
   and fix the real ones.
3. At 390px and 360px wide: no horizontal scroll, nothing cut, nothing hidden behind panning. On the phone sheet,
   every photo shows its subject (no blurred strip, no stamp) and the first screen has no empty band.
4. Tap targets at least 44 to 48 px, even when the icon is drawn smaller.
5. Body lines about 65ch at most. `text-wrap: balance` on headings.
6. `tabular-nums` on prices, tables, timers and counters.
7. Every async action has loading, empty and error states.
8. Interface motion 150 to 300 ms, eased, and `prefers-reduced-motion` respected. The showpiece may be
   slower.
9. Inputs accept phone numbers and digits in any common form.
10. Keyboard works: visible focus, Escape closes what opened.
11. It scrolls smoothly. Heavy canvases stop when they are off screen.
