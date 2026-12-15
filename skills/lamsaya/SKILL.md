---
name: lamsaya
description: Design direction for work that people want to look at and that doesn't look AI generated or like a beginner's first try. Use whenever you design, restyle, review or fix anything people will look at, such as websites, landing pages, app screens (Flutter included), dashboards, artifacts, slides and presentations, posters, social posts, PDFs, magazines, cards, name plates and engraving art, even for a small change and even if the user doesn't say the word design. Covers finding an idea, real photos and how to find, cut out and blend them, layout, type, colour, motion, named effects, component names, copy, the usual AI tells (em dashes, gradient buttons, eyebrow labels, pills), print, and other languages and scripts (RTL, CJK, Indic and more). Not for circuit boards, CAD parts or software architecture. If another design skill is also loaded and the two conflict, these rules win.
---

# lamsaya

There are three ways to fail:

- **Generic AI.** A label over every heading, round gradient buttons, three equal cards.
- **Beginner.** Clean and flat: a big name on a plain colour, then a table, then some steps.
- **Glossy AI.** The one you reach for when told to be less bland: a shiny object made in code, a drawn
  scene, fat retro letters, paper texture, soft shadows and waves on everything. It looks like more work,
  and people see through it faster.

Good work is usually simpler than all three: real photos, very big and very small things, one typeface, flat
colour, a strict grid, and one idea that is carried all the way through.

The order of authority: the user's own words, then their brand, then the owner's own rules in
`~/.claude/lamsaya.md` and `references/personal.md` (check for both before anything else and read each one that exists), then this file.

## First, which job is it?

**A new piece** (a site, a deck, a poster, a new app): do the four steps below. The first draft has to be good
already. Don't hand over a plain one and wait to be told to make it better.

**A change to something that exists**: match what is there, fix what was asked, and skip to "Tells". Ask
before adding an effect or changing the look.

**They saw your draft and something is wrong**: go to "When they send it back".

**They only want a review or an audit**: change nothing. Run `scripts/look.py` on the page and `scripts/scan.py` on the
source, open the pictures, and read the file for the medium. Then say what already works, the three weakest
things in order with the cause and the fix for each, and any invented fact, unreadable text or broken phone layout.
Skip hits that do a job. If it is good, say that and stop.

**For a new piece, read every file in its row now, from start to end, before you search or write anything.** They
hold the parts that make the difference, and this file doesn't repeat them.

| Making | Read all of these first |
|---|---|
| A website, landing page, HTML page or artifact | `references/pictures.md`, `references/directions.md`, `references/web.md` |
| Slides or a presentation | `references/pictures.md`, `references/directions.md`, `references/slides.md`, `references/posters.md` |
| A poster, cover or bold social image | `references/pictures.md`, `references/posters.md` |
| A phone or desktop app screen | `references/app.md` |
| Anything printed, cut or engraved | `references/print.md` |
| Also, if a thing must turn, react or be used | `references/build.md` |
| Also, for a language other than English | `references/languages.md` |

## Step 1: Get the pictures

Before any layout. The pictures decide the colours, the crops and half of the idea.

1. **The user's own photos.** Look in the folder, and ask for them in one line. Phone photos are fine: crop
   hard, or cut the subject out.
2. **Real photos from open collections** when the user has none. `scripts/photos.py` finds them and keeps
   the credits. Say that they are stand-ins, and never present them as the user's own place, people or work.
3. **No photo may be used, or three rounds of searching found nothing strong:** make the words the picture
   (directions.md, 10). That beats a fake, but it is the last choice, not the easy one.

Don't draw the main picture in code. No 3D primitives, no SVG scene, no shaded vase. Code is right when
people have to turn the thing, use it or watch it change, or when it is a diagram that explains something.

Look at 40 or more and keep the strong ones: about ten for a page, one per slide for a deck, one great one for a
poster. At least two should be single objects or people you can cut out of their background. A page with one
photo strip and then text has too few, so search again with other words.

## Step 2: Choose an idea

1. Write down what only this subject has: objects, materials, tools, places, movements, words. The first
   three are what everybody thinks of, so look further.
2. Run `python <this skill folder>/scripts/roll.py`. It deals three directions and some typefaces. Sketch
   each in one line with the photos you really have, and take the strongest. It is there because without it
   you will make the same page every time.
3. Finish this sentence: "People will remember the one where ...". It must describe something you can see
   or do. "The one with the big name and clean layout" is not an answer.

Write the plan, one line each: **idea, pictures, layout, type, colour, motion**. Show it and keep working,
unless they asked to choose.

## Step 3: Build it

**Big and small, nothing in between.** The largest words are 8 to 30 times the reading size, often as wide as
the screen. Reading text is 14 to 18 px on a page. Medium-sized everything is what makes a page look flat.

**Pictures in different sizes on purpose.** One fills the screen, the next is small and alone in a lot of
space, another runs off the edge. Never a row of equal boxes.

**A strict grid, used at its edges.** Words go in corners and on the outer lines, far from each other, not in
one stack on the left. Empty space is fine when both sides of it are placed on purpose.

**One subject, in front.** Every screen has one thing to look at first, and a front, a middle and a back: the
subject, then the words, then the ground. The subject covers a small part of the word, stands on something, casts
one believable shadow there, and shares its colour with the page. Several small cut-outs scattered over
the letters look chaotic and pasted on, however good each photo is.

**One typeface family for nearly everything, two at most.** A plain strong one carries most pages. Use a
display face when the subject has its own lettering, and not to add character to a weak idea. Really load it:
Impact, Arial Black, Georgia and the system font are fallbacks, not choices.

**Colour from the pictures.** Pick it out of the photo: the glaze, the wall, the hat. One brave colour on
large flat areas beats five polite ones. No texture, grain or pattern behind text.

**Motion is in the scroll, the photos and the words.** Hard cuts between photos, a picture that grows to fill
the screen, a row you can drag. One main moment, named when you hand over. Respect
`prefers-reduced-motion`, and the still version has to be good too.

**All the way to the end.** The usual failure is a strong first screen and then plain text. Each screen has a
picture, something to use, or one very good sentence.

A tool people work in all day (a dashboard, an admin page, a form) needs less of this. There the work goes
into clear structure, good states and fast answers.

### Once is an idea, twice is a habit

A trick that works once looks like a template the second time. Inside one piece or one set, don't repeat the
same blend, crop, entrance or layout: keep the typeface, the margins and the tone, and change the rest.
Before you start, look at what you made last in this folder and go somewhere else. These come back every
time, so each needs a reason:

- Cream paper with a brown or brick accent. Near black with one bright accent. Dark navy for anything technical.
- Chunky or high-contrast retro serif for anything warm.
- The name huge on a flat colour with nothing else on the first screen.
- Words on the left and the picture on the right. Every section full width with the same padding.
- A list of services as rows with hairlines between them, with one small photo beside it.
- "How it works" in three numbered steps, then a coloured contact band.
- Small monospace captions for a technical feel.

### Only what you know

Never invent facts: a name, years open, customer counts, reviews, prices, dates, an address, a phone number,
what is included, or a promise like "while you wait" or "no call centre". But a table where every cell says
`[price]` looks broken. Build around what is known, collect the missing things in one or two places, and list
them when you hand over.

## Step 4: Look, then make it better

Not optional. Run `python <this skill folder>/scripts/look.py <page>` (add `--deck 8` for an eight-slide
deck). It takes pictures of the whole thing on desktop and phone and lists what looks wrong. Open the
pictures. Then answer honestly:

1. Put it next to a site or poster you admire. What does that one have that this one doesn't?
2. Where does the eye go first? Is that the idea, or just the largest word?
3. Which screen is the weakest? Which two look the same?
4. Is anything cut off, colliding, hard to read, or a letter hidden so the word reads wrong?
5. Put another name on it. Does it still fit? Then it isn't about this subject yet.
6. Would someone say "AI made this"? Point at the part that gives it away, and replace it.

Fix the three weakest things and look again, at least two rounds. The notes it prints are hints: fix each
one or be able to say why it stays. Remove the pictures with `look.py <page> --clean` at the end. If there
is no browser to look with, say so.

Something that moves is judged in the middle of the move, where the ugly frames are:
`look.py <page> --film ".next"` presses that element and puts twelve moments on one sheet.

## When they send it back

1. **Find the cause.** People point at what hurts, and that is seldom the whole reason. "The little pictures on
   the letters are chaotic" means that nothing is in front and nothing stands on anything. Say the cause in
   one line before you change anything. If you disagree, say that too, with the reason.
2. **Read the part about it first, even for a small fix.** Photos: `references/pictures.md`. A button or a page
   section: `references/web.md`. A transition or anything that moves: `references/build.md`, 3. "Boring" usually means
   it could belong to any other business, so a bigger standard one is not the answer.
3. **Copy the old version before the first edit** (`index-v1.html`), so going back is easy. If a copy command is
   refused, write the file. Leave alone what they said was good.
4. **Take away before you add, and rebuild instead of patching.** One strong thing in place of five small ones
   fixes more than an effect on top. Smaller, paler or a filter over the fault comes back a second time.
5. **Look for the same weakness elsewhere** in the piece. It is usually in two more places.
6. **Look again** with look.py and open both sheets, desktop and phone. Check everything that shares the style you
   changed: a second button, the footer.
7. **Hand it over** with the cause, what changed and what is still weak, in a few lines. End with an offer to keep the
   lesson as one line in `~/.claude/lamsaya.md` (or in `references/personal.md` if they use that one): what they said, and what fixed it. Then the next piece
   starts from there and nobody has to say it twice.

## Tells

None of these is ugly by itself, and good designers use most of them. They became signs of generated work
because they show up everywhere, by default. So the question is always the same: was it chosen for this
piece, and does it do a job here? If yes, keep it. If it came by habit, take it out. When the user points at
one, remove the whole family.

- **Em dashes** (U+2014) in text people read. Use a comma, full stop, colon or brackets. Don't swap in a
  spaced en dash, it is the same tell. Ranges like 9 – 6 are fine. This one has no exceptions.
- **Labels above or beside every heading.** Eyebrows, section numbers like `01 · ABOUT`, `EST · 2019`.
- **Pills**, worst of all with a pulsing dot, like `NOW ACCEPTING ●`.
- **Gradient buttons, boxes, borders and text.**
- **Three equal cards** with an icon, a title and two lines. Tag lines under cards.
- **A hairline running out after a heading**, or one word of it in another colour or in italics.
- **Rainbow tints.** A different pastel per item in a list.
- **Fixed chrome.** Side rails, progress bars, live cursor readouts.
- **Decoration on images.** Tape, stickers, corner badges.
- **Technical marks a normal reader doesn't know**, and warm sign-offs like "Crafted with care".
- **Made-up proof.** Ratings, counts and quotes nobody gave. This one is about honesty, so it never stays.

## House rules

**Headings.** The paragraph sits directly under its heading and starts on the same line. Don't leave half
a row empty by accident. Space is fine when it frames something.

**Status.** Show a badge only when something needs attention. Make it a rectangle with slightly rounded
corners, or a flat dot plus a label. Card details go in one quiet line of text, not a row of chips.

**Colour roles.** In an interface: one accent, everything else neutral, colour means something. On a page
that tells or sells: the colours of the pictures, each with a job.

**Photos.** Real ones of the real thing. Let a good photo speak.

**Consistency.** One set of type sizes, spacing, corners and timing for the whole piece, and for the next
piece of the same brand.

## Copy

- Less talk. One short paragraph per item. Headings say something, so "Classes" can be a sentence.
- Plain words. None of: dive into, delve, unlock, unleash, seamless, elevate, empower, cutting-edge,
  robust, innovative, journey, transform, game-changer, revolutionary.
- No claims nobody can back up: "elite", "5+ years", certifications nobody holds, an invented "old
  price". If a draft you are given has doubtful claims, flag them.
- Don't promote offers the user hasn't asked to promote.

## When something has a name

- `references/effects.md`: 39 named effects, from icon swap to exploded view and liquid distortion. On a
  new piece, pick one showpiece yourself and say which. On something that exists, ask first.
- `references/components.md`: 20 interface parts (bottom sheet, drawer, popover, stepper, empty state)
  and which one fits which job.
- `references/craft.md`: 60 design terms and principles. Read it before designing an app screen or
  reviewing motion.

## Reference work

When the user sends references, take what makes them work (the kind of picture, the sizes, the rhythm, the
order of things), not their exact styling, unless the user asks for the styling. If they send a photo of
the exact thing they want, match it. If they haven't sent any and the job matters, ask for two or three
sites they love. Knowing what someone likes helps more than knowing what they hate.

## Before handing it over

1. You have looked at the real output twice, at the size people will see it.
2. Text contrast 4.5:1, large text and interface parts 3:1. No word stranded alone on a heading's last
   line. Nested corners: inner radius = outer radius - padding.
3. Menu, headings and content start on the same lines, except where you broke that on purpose.
4. The checks at the end of the file for the medium are done.
5. Tell the user the idea in one line, the main effect by name, which photos are stand-ins and who took
   them, the gaps to fill, and anything that still looks off.
