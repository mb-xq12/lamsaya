# Styles: ten complete looks

A style is a whole package: type, colour, grid, pictures and motion that belong together. It counts only when it
was **chosen for this subject and carried all the way through**: every screen, every button, the footer and the
phone. A style laid over an ordinary page as decoration is a costume, and a costume is a tell.

## How to choose

1. Start from the answers (who it is for, how it should feel) and from what only this subject has.
2. List every style that fits, two or more. A style fits when both lines match: its Fits line matches the subject,
   and its Feels line matches the person you wrote down (who opens it, in what state). A word match alone is not a
   fit: a skate shop repairs boards, but blueprint feels calm and exact and skaters don't. Photo-led fits any
   subject with real things to see. Then `python "<this skill folder>/scripts/roll.py" --fit swiss,newspaper,book`
   picks one of them at random, with a variant. Add `--photos` when the user gave you their own photos. Don't
   pick by hand: the safe pick wins every time then.
3. Write it down in one line: **"Style: Risograph, teal and yellow. It fits because ... . Rejected: Swiss grid,
   because ... ."** The rejected one should be a real option, not a straw man.
4. Declare it in the page: `<meta name="lamsaya-style" content="riso">`. Then `scan.py` knows which of its hits are
   the style on purpose.
5. The user's brand wins over the variant: keep their colours and fonts and take the rest of the style.
6. One style per piece. Two styles mixed is where costumes start. Don't use the style of your last piece in this
   folder again.

## What no style changes

The floor in SKILL.md holds in every style: facts, contrast, tap targets, reading text in a readable face, a still
version for reduced motion, content without JavaScript, the script rules, no em dashes.

The principles in `principles.md` are weighed for every piece. An "Overrides" line below names the ones this
style turns around on purpose, and the tells it is allowed to use.

## 1. Photo-led `photo`
Real photos, type sized for the job (very large only where a word is the idea), one typeface chosen for the subject, flat colour taken out of the photo,
a strict grid.

- **Feels:** whatever the photos feel like: warm bread, cold steel, a crowd. The photos set it.
- **Fits:** anything with real things to photograph: makers, food, places, people at work, events, sport. Also
  when the user has no photos yet: credited stand-ins from open collections show the kind of thing, and they swap
  in their own later. A bakery with no bread on the page has lost its best asset.
- **Wrong for:** subjects with nothing real to photograph (software, insurance, advice), where only stock photos
  exist. Take another style or let the words be the picture.
- **The look:** directions.md has twelve ways to build it, pictures.md has finding, cutting out and blending,
  posters.md has the poster recipe. Read all three.
- **One subject, in front.** When a screen has a cut-out, it has one thing to look at first, and a front, a middle
  and a back: the subject, then the words, then the ground. The subject covers a small part of the word, stands
  on something, casts one believable shadow there, and shares its colour with the page. Several small cut-outs
  scattered over the letters look pasted on.
- **First screen:** the photo, filling most of it; directions.md decides how the words meet it.
- **Buttons:** in a colour taken from the photo, shaped by the subject (web.md, the main button).
- **Voice:** short lines that point at what is in the picture.
- **Shapes and dividers:** square photo corners; sections change by a hard cut to the next photo, not by lines.
- **Variants:** the twelve directions. roll.py deals three of them when this style comes up.
- **Overrides:** none. This style takes the principles as they are.
- **The slop version:** the same cut-out in front of a huge word on every project. That is direction 1, one of
  twelve. If your last piece used it, take another direction.
- **Carried through:** every screen has a photo, something to use or one very good sentence.

## 2. Swiss grid `swiss`
The International Typographic Style: a visible grid, large grotesk type set flush left, balance without symmetry,
and information as the only decoration.

- **Feels:** confident, exact, cool, public.
- **Fits:** architects, engineering, museums, conferences, transport, public offices, design studios, pages with
  a lot of real numbers. Confident and public.
- **Wrong for:** food, children, anything warm and handmade, and a service people come to worried (a lawyer for
  tenants, a doctor, debt advice), where its confidence reads cold.
- **Type:** one grotesk in three sizes only: huge, reading, small. Flush left, ragged right, tight leading on the
  big lines. Real numbers (dates, hours, case counts the user gave you) set large as part of the layout.
- **Colour:** paper, black and one signal colour. No tints, no second accent.
- **Grid:** 6 or 12 columns with real gutters, drawn first. Every block hangs from a shared top line. Big empty
  fields are part of the composition. Thin rules only between real groups.
- **Pictures:** photos cropped hard into grid cells, black and white or one colour; or none, type only.
- **Motion:** little. Blocks move exactly one grid step, photos change with a hard cut. Nothing bounces.
- **First screen:** the grid, visible: what, where and when set in columns along the top, and one huge real
  number or word placed off centre on a grid line. Not the name alone.
- **Buttons:** no box. A text link in the signal colour with an arrow, or a whole grid cell that turns the signal
  colour on hover.
- **Voice:** facts. Headings are the nouns people look for (Tenancy, Fees, Hours), not commands.
- **Shapes and dividers:** square everywhere. Thin rules on grid lines between real groups, and empty grid
  cells; not a rule under every list item.
- **Variants:**
  - **Red:** white #ffffff, black #111111, red #e30613; Hanken Grotesk 800 and 400.
  - **Ink blue:** paper #f4f2ee, black #0b0b0b, blue #1f3fbf; Schibsted Grotesk 800 and 400.
  - **Orange on grey:** grey #e9e9e6, black #1a1a1a, orange #ff5a1f; Archivo 800 and 400.
- **Overrides:** none.
- **The slop version:** "minimal": a centred hero in a thin font, grey space with no grid under it, three equal
  cards. Swiss is not empty, it is strict. Draw the grid first, then put every edge on it, off centre.
- **Carried through:** the grid holds on every screen and on the phone (fewer columns, the same logic). The
  footer is set like a page of the same book.

## 3. Newspaper `newspaper`
The page is an edition: a masthead, columns, headlines with a line under them, photos with captions, rules
between stories.

- **Feels:** talkative, local, trustworthy, a little old.
- **Fits:** bakeries and cafés with a daily list, local shops with real news, advice services (each kind of
  problem is a story), schools, city events, campaigns, anything with a lot to say or that changes often.
- **Wrong for:** a one-product app, anything with little text.
- **Type:** a serif for reading, a headline face with a different voice. Body justified with `hyphens: auto`,
  a drop cap on the lead story only.
- **Colour:** newsprint, ink black, one spot colour for the masthead or one stamp.
- **Grid:** 5 or 6 columns with column rules on a desktop, stories of different lengths, one lead photo across
  three columns. On a phone one column, with the same rules, heads and captions.
- **Pictures:** real photos with a caption saying who and what. Black and white with a halftone is an option:
  `filter: grayscale(1) contrast(1.3)` and a dot pattern multiplied over it.
- **Motion:** almost none. A page-turn effect is a costume.
- **First screen:** the masthead and the lead story (headline, deck, lead photo), with two or three shorter
  stories beside it. A front page, not a hero.
- **Buttons:** underlined links in the text; the main action as a small boxed notice, like a classified ad.
- **Voice:** headlines in news register that say what happened ("First loaves out at 6:00"), each with a deck.
- **Shapes and dividers:** square. Column rules, a heavy rule under the masthead and a thin one between
  stories: the lines are the language here.
- **Variants:**
  - **Broadsheet:** newsprint #f4f1e8, black #161616; Newsreader for heads, Source Serif 4 for text.
  - **Tabloid:** white #fbfaf7, black #111111, red #d0021b; Anton for heads, Libre Franklin for decks, Source
    Serif 4 for text.
  - **Pink paper:** #fbe9dc, black #1b1b1b; Old Standard TT for heads, Source Serif 4 for text.
- **Overrides:** "Few typefaces" stays, but the two are a headline face and a text serif,
  because a paper speaks in two voices. Justified columns are allowed.
- **The slop version:** a fake masthead like "THE DAILY ___" in Playfair Display, invented headlines and quotes,
  "Vol. 1, No. 1 · Est. 2024". Every story is real content: what they sell, real news, real hours. The date line
  is the real date of the page or of a real event. No issue numbers nobody printed.
- **Carried through:** every section is a story with a headline. The footer is the back page: address, hours,
  and the photo credits as small print.

## 4. Risograph `riso`
Two or three inks printed over each other on uncoated paper: flat spot colours, a third colour where two cross,
halftone photos, a slight misregistration.

- **Feels:** handmade, warm, playful, local.
- **Fits:** bakeries, bookshops, record shops, festivals, community groups, studios, skate, children's events,
  anything local and run by hand.
- **Wrong for:** law, medicine, money, where it reads as not serious.
- **Type:** a slab or a grotesk with character at large sizes, one plain face for reading.
- **Colour:** only real riso inks, two or three of them: Fluorescent Pink #FF48B0, Blue #0078BF, Yellow
  #FFE800, Teal #00838A, Federal Blue #3D5588, Red #FF665E, Green #00A95C, Orange #FF6C2F, Burgundy #914E72.
  Paper #f3efe6 or white. Where two inks cross, `mix-blend-mode: multiply` makes the third colour.
- **Pictures:** photos as halftones in one ink (grayscale, high contrast, a dot pattern), or the photo in ink 1
  with a copy in ink 2 offset by 2 to 4 px.
- **Motion:** on load the ink layers slide into register and stop 1 or 2 px off. Little else.
- **First screen:** a poster: two overprinted ink shapes or a halftone photo across the screen, the name
  printed in one ink over the other.
- **Buttons:** a flat ink shape with its copy in the second ink 2 px off, closing into register on press.
- **Voice:** a flyer: what, when, where, in a few words.
- **Shapes and dividers:** cut ink shapes, round or square from the subject; sections change ink field, and
  the edge where two inks cross does the dividing.
- **Variants:**
  - **Pink and blue:** Fluorescent Pink and Blue on #f3efe6; Bricolage Grotesque 800 and Bricolage Grotesque 400.
  - **Teal and yellow:** Teal and Yellow on white; Zilla Slab 700 and Zilla Slab 400.
  - **Red and federal blue:** Red and Federal Blue on #f3efe6; Alfa Slab One and Archivo 400.
- **Overrides:** "Quiet behind text": ink grain and halftone are allowed on pictures and
  colour fields, because that is the print. Reading text still sits on clean paper. "Colour from the pictures":
  the colour comes from the inks, and the photos are turned into the inks.
- **The slop version:** a grain layer over the whole page and random pastel colours. Real riso has only its
  inks. Check every colour on the page: an ink, or two inks overprinted.
- **Carried through:** every colour, including buttons, links and the focus ring, is an ink or an overprint.

## 5. Blueprint `blueprint`
The thing is shown as a technical drawing: real outlines, labels on leader lines, and a title block. Dimensions
only where they are known; without them the drawing carries names, not numbers.

- **Feels:** calm, exact, technical, careful. Not loud and not warm.
- **Fits:** labs, engineering, makers, repair shops, architects, a real product with parts, workshops.
- **Wrong for:** food, fashion, anything about feeling.
- **Type:** a condensed engineering sans for titles and labels, in capitals like drawing lettering; a readable
  sans for text; a mono only for numbers inside the drawing.
- **Colour:** one ground, one line colour, one colour for dimensions.
- **Pictures:** the drawing is the picture: an SVG line drawing traced from a real photo or from real
  dimensions (pictures.md for the photo). Real photos sit in frames as detail views.
- **Motion:** lines draw themselves once with `stroke-dashoffset`, the dimensions appear after the outline. An
  exploded view on scroll (effects.md) if the object really has parts.
- **First screen:** the drawing of the thing, large, with its labels. The name sits in the title block in a
  corner, small, as on a real sheet.
- **Buttons:** a callout box in the dimension colour, 1 px line and square corners, joined to what it is about
  by a leader line where that makes sense.
- **Voice:** labels and plain part names. Short notes, as written on a drawing.
- **Shapes and dividers:** square, 1 px lines; the sheet frame, the title block and view labels ("View A")
  divide the page like a drawing.
- **Variants:**
  - **Blueprint:** ground #10357a, lines #e9f1ff, dimensions #ffd24a; Barlow Condensed 600, Barlow 400, B612 Mono.
  - **Spec sheet:** white, lines #111111, dimensions #e0301e; Barlow Condensed 600, B612 400, B612 Mono.
  - **Pencil:** paper #f5f3ee, graphite #3a3a3a, dimensions #2a62c9; Barlow Condensed 500, Barlow 400, B612 Mono.
- **Overrides:** "don't draw the main picture in code": the drawing is drawn in SVG, from a real reference.
  "Technical marks a normal reader doesn't know": dimension lines and callouts are allowed when each one carries
  a real number or a plain name. Capitals are allowed for drawing lettering.
- **The slop version:** graph paper behind an ordinary page, monospace everywhere, invented readouts like
  "SYS.STATUS: ONLINE", coordinates and version numbers. Every number in the drawing is real or it is left out.
- **Carried through:** every section is a view of the same object or place. The footer is the title block: name,
  address and the date of the drawing.

## 6. Pixel art `pixel`
A small world drawn on a coarse pixel grid with a fixed palette, like an old game.

- **Feels:** playful and nostalgic. PICO-8 is bright for children; Game Boy green reads as nostalgia for adults.
- **Fits:** children's apps, games, gaming cafés, coding clubs, retro shops, events for young people, anything
  playful that has a world in it.
- **Wrong for:** law, health, money. Food turns to plastic.
- **Type:** a pixel face for headings, buttons and numbers only, never for paragraphs. Reading text in a clear
  sans at 18 px.
- **Colour:** one fixed palette and nothing outside it.
- **Pictures:** sprites and scenes drawn in code, on a canvas or as SVG `<rect>`s, one cell per pixel, scaled by
  whole numbers, `image-rendering: pixelated`. Draw the real things of the subject: the real map shapes, the real
  board, the real shop front. Photos only pixelated themselves (scale down to about 64 px wide, map to the
  palette, scale up pixelated) or inside a frame as a window.
- **Motion:** frame by frame with `steps()`, 4 to 8 frames. Buttons press down one pixel step.
- **First screen:** a start screen: the world, the title as a game's title, one "Start" button.
- **Buttons:** stepped pixel edges, a hard offset shadow, pressed down one pixel step.
- **Voice:** the words of a game where they fit (start, level, find), plain words everywhere else.
- **Shapes and dividers:** stepped corners everywhere; sections end on a row of tiles or a pixel step in the
  ground.
- **Variants:**
  - **PICO-8:** #000000 #1D2B53 #7E2553 #008751 #AB5236 #5F574F #C2C3C7 #FFF1E8 #FF004D #FFA300 #FFEC27 #00E436
    #29ADFF #83769C #FF77A8 #FFCCAA; Silkscreen for heads, Golos Text for text.
  - **Game Boy:** #0f380f #306230 #8bac0f #9bbc0f; Jersey 10 for heads, Golos Text for text.
  - **Subject palette:** six colours taken from the subject; Pixelify Sans for heads, Lexend for text.
- **Overrides:** "don't draw the main picture in code": it is drawn, on the pixel grid. "Few typefaces":
  a pixel face for display plus a readable face for text.
- **The slop version:** a pixel font on top of a normal modern page with rounded cards, soft shadows and smooth
  curves. Every edge is on the pixel grid: stepped corners with `clip-path`, shadows as hard offsets, no blur,
  no anti-aliased curves.
- **Carried through:** one unit (4 or 8 px) sets the spacing, borders, icons, focus ring and cursor states.

## 7. Isometric `isometric`
A small world drawn at 30 degrees, three tones on every surface, that the page moves through.

- **Feels:** curious, friendly, orderly, like a toy world.
- **Fits:** children's apps, maps and geography, logistics, labs and factories, a shop floor, how a thing with
  several parts works, games.
- **Wrong for:** subjects about people (faces don't go isometric), law, food close up.
- **Type:** a round geometric sans; for children a rounder display face for headings.
- **Colour:** four to six materials, each in three tones: the top lightest, the left side middle, the right side
  darkest, light from the top left. One flat background.
- **Pictures:** the world is SVG on the isometric grid (lines at 30 degrees, a 2:1 slope), built from the real
  parts of the subject: the real shelves, the real bench, the real continent shapes. Photos appear as screens or
  windows inside the world.
- **Motion:** the scroll travels across the world, parts lift on hover, an exploded view where it explains
  something.
- **First screen:** the world itself, big, with the name as a sign inside it or right beside it.
- **Buttons:** blocks in the world's three tones that sink into the surface when pressed.
- **Voice:** friendly, and it points at parts: "This is the reef."
- **Shapes and dividers:** blocks and slabs at 30 degrees; the ground steps up or down a level between
  sections.
- **Variants:**
  - **Day:** ground #cfe8ff, warm materials (#f2c14e, #e07a5f, #81b29a); Lexend 700 and 400.
  - **Paper:** ground #f6f1e7, three inks (#2b2d42, #ef8354, #4f5d75); Golos Text 700 and 400.
  - **Night:** ground #14213d, lit windows #fca311, walls #e5e5e5; Lexend 700, Golos Text 400.
- **Overrides:** "don't draw the main picture in code": the world is drawn on the grid from the real parts.
- **The slop version:** stock isometric scenes: floating phones, cubes with gradients, faceless people at laptops,
  purple everywhere. Draw only what this subject has.
- **Carried through:** every drawing on the page uses the same angle, the same light and the same three tones,
  icons too.

## 8. Zine `zine`
Photocopied and cut: black and white photos with cut edges, one spot colour, words on strips of paper, a few
small hand-placed angles.

- **Feels:** loud, rough, rebellious, made by the people who use it.
- **Fits:** skate shops, music, campaigns, youth groups, art spaces, second-hand shops, a local scene.
- **Wrong for:** law, medicine, anything that has to look calm and exact.
- **Type:** one heavy condensed face cut into blocks, one typewriter or plain grotesk for reading. Words sit on
  strips of paper, the strips at small angles, the reading text itself straight.
- **Colour:** black, paper white #f2f0eb and one highlighter colour.
- **Pictures:** real photos in black and white with photocopy contrast
  (`filter: grayscale(1) contrast(1.6) brightness(1.05)`), cut out with rough polygon edges (`clip-path`), layered
  so that one overlaps the next.
- **Motion:** pieces drop and land with a small bounce. Little else.
- **First screen:** a collage of cut photos with the name on paper strips across it.
- **Buttons:** strips of paper with a cut edge, at a small angle.
- **Voice:** loud and first person, the way the scene talks.
- **Shapes and dividers:** torn and cut; a torn paper edge or a strip of tape between sections, not a clean
  line.
- **Variants:**
  - **Yellow:** highlighter #fff200; Anton for heads, Courier Prime for text.
  - **Pink:** highlighter #ff3ea5; Archivo Black for heads, Courier Prime for text.
  - **Green:** highlighter #2bd47d; Anton for heads, Archivo 400 for text.
- **Overrides:** "no rotation around photos": small rotations, about 3 degrees, as a hand would place them.
  "Decoration on images": tape is allowed where it holds a cut-out, not as a sticker. "Quiet behind text":
  photocopy grain on the paper is allowed; reading text sits on clean strips.
- **The slop version:** everything rotated, marker fonts and ransom-note letters, a grunge texture over the whole
  page. Keep the reading text straight and the angles few and small.
- **Carried through:** every picture is cut, not a clean rectangle. The buttons are strips of paper too.

## 9. Y2K `y2k`
The glossy optimism of the early 2000s: aqua buttons with a highlight, glass, chrome, water, sky and grass.

- **Feels:** bright, glossy, optimistic, a bit silly.
- **Fits:** children's apps, music, games, swimming pools, beauty, events for teenagers, tech nostalgia.
- **Wrong for:** law, money, anything that must look current and serious.
- **Type:** a humanist sans for reading, a wide or rounded display face for headings.
- **Colour:** sky and water blues, grass green and white, or silver chrome with one electric colour.
- **Pictures:** real photos of sky, water, bubbles, grass and fish; products as glossy objects. Photos in
  rounded glass frames with a highlight along the top.
- **Buttons:** gradient from light at the top to saturated at the bottom, a white highlight band on the upper
  half (`::before`), a soft inner shadow. Round ends are right here.
- **Motion:** bubbles rise slowly, a shine sweeps across a button on hover, a soft bounce.
- **First screen:** a sky or water photo with one glossy object, the name in a wide or rounded face.
- **Voice:** bright and upbeat, short.
- **Shapes and dividers:** round and glossy, pills included; a horizon of sky and water or a glossy bar
  between sections.
- **Variants:**
  - **Aero:** sky #4fb3ff to #e6f6ff, grass #6cc24a, white; Source Sans 3 700 and 400.
  - **Chrome:** silver #f5f5f5 to #9aa3ad, electric blue #1e6bff; Unbounded 700, Source Sans 3 400.
  - **Bubblegum:** pink #ff7ac6, aqua #38d6e8, white; Syncopate 700, PT Sans 400.
- **Overrides:** gradients on buttons, boxes and text, gloss and soft shadows are the style. Round buttons too.
  `scan.py` skips the gradient and pill checks on a page that declares `y2k`.
- **The slop version:** today's AI default, a purple-to-pink gradient with frosted glass cards and blur. That is
  not Y2K. Real Aero has one light source, real water and sky, and highlights with a hard edge.
- **Carried through:** every control has the same gloss and the same light direction. The photos are real sky
  and water, not abstract blobs.

## 10. Book page `book`
Set like a good book or a careful letter: a serif at a generous reading size, wide margins, small headings, one
dark colour, and the space doing the work.

- **Feels:** calm, careful, quiet, personal.
- **Fits:** law and advice, doctors and therapists, funeral homes, financial advisers, writers and translators,
  small hotels, anything that has to feel calm and trustworthy, and anything people read slowly.
- **Wrong for:** children, skate, loud events, a product that has to be seen in use.
- **Type:** one serif family with real italics and small caps. Reading text 18 to 21 px. Headings no more than
  about twice the reading size, often in italic. The name may be in small caps; nothing else is. Letter-spaced
  caps on labels, notes and buttons are the eyebrow tell, so a margin note starts with a word in italic or bold.
- **Colour:** paper, ink and one quiet colour for links. No colour bands.
- **Grid:** one text column of about 34em, set off centre, with a wide margin beside it for side notes (fees, the
  hours, a short definition), the way a book has notes in the margin. Each note starts on the line it is about.
- **Pictures:** one real document or object of the subject, set large and calm, is the thing to look at: a
  sample notice with margin notes pointing at the parts that matter, a contract page, a menu card, a prescription,
  a letter. Mark it as an example and invent nothing on it. A real photo of the people or the place, when there
  is one, set inside the column with a caption.
- **Motion:** none, or a plain fade. Calm is the point.
- **First screen:** the name small at the top, one sentence in large italic that says what they do and for whom,
  and the document or object beside or below it. No hero banner.
- **Buttons:** an underlined link in the text, the main one in the link colour. Where a box is needed, a thin
  outline with the label in normal sentence case. Still 44 px to tap.
- **Voice:** full sentences that explain. Headings are the questions people come with: "If your landlord keeps
  the deposit".
- **Shapes and dividers:** square and thin; space between sections and a small ornament where a book would put
  one; a short rule only above footnotes.
- **Variants:**
  - **Letter:** white #ffffff, ink #1d2433, links #1f5c4a; EB Garamond 400 and 500, italic for headings.
  - **Stone:** grey #e8e6e1, ink #222222, links #6b1f24; Spectral 400 and 500, Spectral italic for headings.
  - **Night:** ground #20262b, text #ece9e2, links #a8c3b0; Libre Caslon Text 400 and 700.
- **Overrides:** "Big and small, little in between": skipped, the steps of size are small on purpose. "Pictures in
  different sizes": skipped. "One brave colour on large flat areas": skipped.
- **The slop version:** a "luxury" page: Playfair Display hero, gold on black, everything centred, a thin line under
  each heading, "Excellence since 1998". A book page is set flush left in one column and promises nothing.
- **Carried through:** every section reads like the next page of the same book: the same column, the same margin
  notes, the facts as footnotes or margin notes. The footer is the colophon: address, hours, credits.
