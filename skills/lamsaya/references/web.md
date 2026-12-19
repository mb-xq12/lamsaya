# Websites, landing pages and HTML pages

For slides use `slides.md`. For photos, cut-outs and blends use `pictures.md`.

## The first screen

It decides everything. In two seconds someone should see what this is about without reading.

- A real photo or a real object leads. The words are as big as their job. On most sites a short title and one line
  beside the picture are enough: the sites people use every day (Apple, Samsung, a clinic, a parts shop) put a normal
  title next to a real picture, with one button. Very large words are one choice among many, for a page people come to
  look at, when the word itself is the idea. Then the subject can stand in front of them: the jug covers the end of the
  name, the word passes behind a person, the small line sits in the calm corner of the photo.
- The title, the line and the button fit on the first screen, at 1280 x 720 too. Large words are sized by height as
  well as width: `font-size: min(24vw, 46vh)`. Nothing is cut by accident.
- One line says what it is in plain words: "Evening pottery classes". One main action is enough.
- The rest is placed at the edges of the grid: the menu on one side, the short line and the button on the other.
- No dark layer over the photo to save the text. Choose another photo or move the words.
- A caption box on a picture is only as big as its words, and it stays off the subject. An empty corner in it means it is
  too big.
- On a phone, recompose it and bring the button into view. A large word with a subject in front of it breaks over
  lines, and the subject stands under it and overlaps its feet: no empty band of colour between them.

## What finished looks like

The distance between a nice page and a finished one is in these. They are things to check, not a look to copy.

**Movement**
- One thing moves at a time. While the object changes, the words only fade in place. Then everything stops and can be read.
- The main object stays on the screen from one section to the next and turns into what that section is about. A section
  that starts from nothing every time, with each block sliding up, is the habit.
- The ground, the light and the accent change with it, during the move and not after it.
- It follows the scroll both ways, and every stop on the way is a good picture. Springs are for small things under the finger.

**Objects and 3D**
- Two or three materials for everything on the site, one light, one camera height. That makes ten objects one family.
- Real thickness, rounded edges that catch the light, seams, something engraved or printed on the surface. A bare
  primitive has none of these, and that is what people recognise.
- A still picture of it is there first, and it is good enough to stay.

**Icons**
- One family: one grid, one line weight, two or three sizes. Never a mix of sets, never emoji as icons.
- Small and at the edges, beside a word when the meaning isn't obvious. In a menu, a small picture of the real thing
  beats an icon.

**Layout**
- The same skeleton for items of the same kind, so the eye learns it once and only the content changes: the thing on
  one side, something to try on the other, the name and the facts on one line at the bottom.
- Outer margins are the same from the menu to the footer. Few type sizes: one for headings, one for reading, one small. The
  headings are as large as the page needs, and on a shop, a clinic or a tool that is not very.
- On a phone each item is rebuilt to fit one screen, in the order of use, and the menu moves to where the thumb is.

**One small signature** repeated in unlikely places (a texture in the headline, the button and the background; the
full stop in the accent colour; the same corner on a menu and a card). One is enough.

## The main button

One action, made for this subject. In this order:

1. **Size and place.** A target is reached faster when it is big and close (Fitts's law). On a page that sells, it is
   big and right beside the line that gives the reason to press it. On a quiet page it can be an underlined
   sentence. Either way at least 44 px to tap, and on a phone low on the screen.
2. **The only one of its kind.** The odd one out is noticed and remembered (the isolation effect). It looks pressable in a
   way nothing else on the screen does: its colour, its shape or its place. Everything else people can press is
   plain text.
3. **Shape.** From the style first (styles.md, Buttons): a link, a paper strip, an ink shape, a pixel step, a gloss
   pill. When the subject has a simple outline, borrow it: a bowl for a pottery, a ticket for a cinema, a paper tag
   for a second-hand shop. A plain square-cornered rectangle is the fallback, not the default: on every page it
   is a habit of its own. Draw it as a mask on `::before`, so the text and the focus ring stay whole.
4. **Press.** Down in under 100 ms, then back on a spring (build.md, 3). A soft thing gets wider as it gets lower
   and keeps its area: `scale(1.07, .935)`. A hard thing only moves.
5. **Label.** What happens next: "Ask for a place", not "Learn more".

This makes it easy to find and good to press. It doesn't prove that more people will, so don't promise that.

## The rest of the page

- The footer, the 404 page, the empty state and the loading state get the same care as the first screen. They
  are where a site shows somebody made it.

- Plan five to seven sections as one line each: what it says, **which photo** and **what shape it has**. If
  two neighbours have the same shape, change one.
- Shapes to mix: a photo edge to edge, one sentence alone and very large, a small photo in a lot of space, two
  unequal columns at different heights, a shelf of things people can drag, hard cuts in one frame, something
  to use, a sticky stage (build.md, 2), a dense useful part.
- Flat backgrounds: white, the one colour, and the photos themselves. The change from one to the next is a
  clean edge. No waves, no torn paper, no texture.
- Square corners on photos. No frame, no shadow and no rotation around them.
- A small photo still has to read: at least a quarter of the width on a desktop and most of the width on a phone.
  A photo of a small detail (a worn part, a stitch, a ring) goes big, or nobody sees the detail.
- On a phone, a landscape photo in a full-height box becomes a thin strip zoomed until it blurs. Give it its own
  shape there (its own ratio, about square), set `object-position` on the subject, and leave out
  `background-attachment: fixed`.
- Give photos their own rhythm of size: 100%, then 20%, then 60% off the edge. Their tops and bottoms line up with
  something: a line of text, another photo, the grid. A hole under the small ones reads as a picture that is missing:
  put the words there, or let the next photo move up.
- A section with only a heading, a paragraph and rows needs a photo, or it needs to be one very good sentence.
- **The footer is for people who are looking for something**: a link, a way to reach you, the next thing to do. So the links
  come first: big enough, 4.5:1 (dark grey on dark is the usual fault down here), in groups with plain names, on the same
  margins and the same columns as the page above it (the product grid, not a grid of its own), with no half of a row
  left empty. All of it fits on about one screen.
- **Then an ending, from the page's one real thing**: the rest of the photo it opened with, the same place in the evening,
  the thing finished or packed. If the bottle lies on the sand at the top, the page can end in the water. A short footer
  that simply stops is fine too. The name blown up across the bottom is the stock ending ("What comes back by itself" in
  SKILL.md): use it when the user asks for it, not as the way out when there is no photo.

## Dividers

How one section ends and the next begins. A page can use one kind all the way through, thin rules included,
when that is its theme. What matters is that the kind comes from the theme and stays the same on the whole page,
like its buttons and corners. Mixing three kinds on one page is the habit to avoid.

1. **Hairline rule.** A 1 px line. Exact, editorial: Swiss, newspaper, technical sheets, a price list.
2. **Heavy and thin rules.** A thick line with a thin one under it (an Oxford rule), or a double rule. A
   newspaper masthead, a certificate, anything with print history.
3. **Space alone.** No mark, only a larger gap than anywhere else on the page. Calm: book pages, a gallery, a
   quiet brand. Needs a strict rhythm, or it reads as missing.
4. **Colour field change.** The ground switches colour with a hard edge. Bold and flat: posters, a shop, a
   campaign. One colour per section, from the pictures or the palette.
5. **Full-bleed photo.** A photo across the whole width is the break. Photo-led pages; the photo has to earn its
   place, not fill a gap.
6. **Angled cut.** The section ends on a slant (`clip-path: polygon(...)`). Speed and energy: sport, a skate
   shop, events. Keep one angle for the whole page.
7. **Wave or curve.** An SVG curve as the edge. Soft: water, a pool, children, Y2K. The stock wave pasted
   between every section is a template habit; draw it for this subject (the real shoreline, the rim of a bowl).
8. **Torn paper.** A rough, jagged edge as a mask. Handmade and loud: zine, music, a local scene.
9. **Pinked edge.** A zigzag, like pinking shears or bakery paper (`mask` with a repeating triangle). Fabric,
   sewing, a bakery, a picnic.
10. **Perforation.** A row of small half circles cut out, like a ticket stub. Cinemas, events, coupons, travel.
11. **Stitch line.** A dashed line with longer dashes, like thread. Leather, denim, bags, upholstery.
12. **Ornament.** A small centred mark between sections: a fleuron (❦), an asterism (⁂), three spaced dots. Book
    pages, letters, weddings, anything with old print manners. One kind of mark, used every time.
13. **Drawn line.** A hand-drawn SVG stroke with a little wobble. Children's work, notebooks, a café menu. Drawn
    once and reused, not a random squiggle each time.
14. **Overlap.** The next section slides over the last one as you scroll (`position: sticky` with a stacked
    card). A story told in chapters. Content stays readable without the motion.
15. **Overprint edge.** Two ink fields cross and the overlap makes a third colour. The risograph style's own.
16. **Pixel step or tile row.** The ground steps down in whole pixels, or a row of tiles closes the section. Pixel
    art's own.
17. **Level step.** The isometric ground drops or rises a level between sections. The isometric style's own.
18. **Sheet frame.** The drawing border, title block lines and view labels ("View A") split the page. The
    blueprint style's own.
19. **Marquee band.** A slow strip of moving words between sections. Loud: events, music, a sale that is real.
    Easy to overuse; one per page is plenty, and it stands still when reduced motion is on.

A soft gradient fade from one section into the next is the generic one. It reads as no decision.

## Where pictures come from, in order

1. The user's own photos. Ask what they have.
2. Open collections, with credit (`pictures.md`). Never shown as the user's own place, people or work.
3. An image tool, only if the user wants it. Never for people, places or products that are supposed to be real.

Not in code. A drawn or 3D stand-in for a photo is the fastest way to look generated. Say clearly what is a
stand-in and what kind of photo should replace it.

## Structure

- Navigation is a plain horizontal top bar, part of the picture, and not a floating rounded capsule.
- A bar that stays on top passes over every section, the pale photos too. Glass takes the colour of what is under it: cream
  letters that were fine on a dark first screen fell to 1.4:1 over a photo of a dessert. Give it a ground of its own that is
  nearly solid, or change its letters with the section, and look at it over each one. Its logo starts on the same line
  as the content.
- Links and buttons next to each other (menu links, tabs, a list stacked below each other) touch: the space
  between them is padding inside each one, not a `gap` or margin between them. Then a hover glow, underline or
  highlight goes straight from one to the next, with no dead strip where it switches off and on again.
- Badge corners about 4px on a square page. Even `rounded-md` reads as a pill at badge size, and
  `border-radius: 999px` or `rounded-full` is one. On a page that is round all through, follow its shape.
- Buttons: shaped by the style, plain sentence-case text. The main one is described above.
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
5. Body lines about 65ch, rarely longer. `text-wrap: balance` on headings.
6. `tabular-nums` on prices, tables, timers and counters.
7. Every async action has loading, empty and error states.
8. Interface motion 150 to 300 ms, eased, and `prefers-reduced-motion` respected. The showpiece may be
   slower.
9. Inputs accept phone numbers and digits in any common form.
10. Keyboard works: visible focus, Escape closes what opened.
11. It scrolls smoothly. Heavy canvases stop when they are off screen.
