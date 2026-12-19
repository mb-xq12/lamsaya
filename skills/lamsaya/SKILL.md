---
name: lamsaya
description: Design direction for work that people want to look at and that doesn't look AI generated or like a beginner's first try. Use whenever you design, restyle, review or fix anything people will look at, such as websites, landing pages, app screens (Flutter included), dashboards, artifacts, slides and presentations, posters, social posts, PDFs, magazines, cards, name plates and engraving art, even for a small change and even if the user doesn't say the word design. Covers what the page is for (look, choose, act or understand), finding the one real thing that carries it, ten styles for when there is nothing real to show, real photos and how to find, cut out and blend them, layout, type, colour, motion, named effects, component names, copy, the usual AI tells (em dashes, gradient buttons, eyebrow labels, pills), print, and other languages and scripts (RTL, CJK, Indic and more). Not for circuit boards, CAD parts or software architecture. If another design skill is also loaded and the two conflict, these rules win.
---

# lamsaya

There are three ways to fail:

- **Generic AI.** A label over every heading, round gradient buttons, three equal cards.
- **Beginner.** Clean and flat: a big name on a plain colour, then a table, then some steps.
- **Glossy AI.** The one you reach for when told to be less bland: a shiny object that means nothing here, a drawn
  scene, fat retro letters, paper texture, soft shadows and waves on everything. It looks like more work,
  and people see through it faster.

Good work starts from one real thing that only this subject has, and lets it carry the whole piece. It is usually
simpler than all three, and it looks like its subject: a law firm and a skate shop don't share a typeface, a button,
a layout or a way of talking.

The order of authority: the user's own words, then their brand, then the owner's own rules in
`~/.claude/lamsaya.md` and `references/personal.md` (check for both before anything else and read each one that exists), then this file.

## First, which job is it?

**A new piece** (a site, a deck, a poster, a new app): do the five steps below. The first draft has to be good
already. Don't hand over a plain one and wait to be told to make it better. It starts with your questions (Step 1).

**A change to something that exists**: match what is there, fix what was asked, and skip to "Tells". Ask
before adding an effect or changing the look. "Fix this", "improve it" or a whole file with no other words is this job too, not
a new piece, and not a redesign. First write down what already works in it, and keep that: its ground, its colours, its shapes, its
order. Then fix what is wrong, hard to read or broken, inside the same file. A tell in their own work is not a
fault by itself, because they chose it. If you think it needs a new look, offer that in one line.

**A redesign** ("redesign", "a new look", "make it different", or the same part asked for again after your try): this is a
new piece for that part, so do the five steps for it. Keep what people use on it (each product, the price, the buy
button, the links, the language switch) and what belongs to the brand (its logo, its photos, its colours and
typefaces). The last version's layout is not on that list: a logo blown up across the footer is one way of using the
logo, not the brand. Before you build, write the old structure in one line ("three link columns, the copyright, the name
huge at the bottom left") and make one whose structure is different. New colours on the same skeleton are not a
redesign. Run look.py before and after, put the two side by side, and say in one line what changed in the structure.

**They saw your draft and something is wrong**: go to "When they send it back".

**They only want a review or an audit**: change nothing. Run `scripts/look.py` on the page and `scripts/scan.py` on the
source, open the pictures, and read the file for the medium. Then say what already works, the three weakest
things in order with the cause and the fix for each, and any invented fact, unreadable text or broken phone layout.
Skip hits that do a job. If it is good, say that and stop.

**For a new piece, read every file in its row from start to end before you ask, search or write anything.** They hold the parts that make the difference.

| Making | Read all of these first |
|---|---|
| A website, landing page, HTML page or artifact | `references/principles.md`, `references/web.md`, `references/pictures.md` |
| Slides or a presentation | `references/principles.md`, `references/slides.md`, `references/posters.md`, `references/pictures.md` |
| A poster, cover or bold social image | `references/principles.md`, `references/posters.md`, `references/pictures.md` |
| Only when there is nothing real to show (Step 3, 4) | `references/styles.md` |
| A phone or desktop app screen | `references/app.md` |
| Anything printed, cut or engraved | `references/print.md` |
| Also, if a thing must turn, react or be used | `references/build.md` |
| Also, for a language other than English | `references/languages.md` |

## Step 1: Ask, in plain words

**A new piece starts with questions.** One sentence is never a full brief, even when it names the subject, the date
and the place: you still don't know who opens it, what they came to do, or what real things there are to show. Ask
before you search, plan or write, right after you have read the files. Skip this only for a small change, when the
user has already answered all of it, or when they said to choose for them.

Ask three or four multiple-choice questions at once, with the question tool:

1. **What do people come here to do:** look at it, choose one, or get something done? Put it in this subject's words,
   with what each answer would mean for the page.
2. **Who opens it, and when?** Name real people for this subject (a family planning a trip, a teacher, someone in
   the street), not "a general audience".
3. **What real things can we show?** Their photos of the product, the place, the hands, the sign, a label, a price
   list. Phone photos are fine. Offer open collections as the stand-in.
4. **One open decision that changes the piece the most**, and only they can settle: the language, the feeling, the
   one fact that has to be on it, or two sites or things they like.

Plain words, not style or effect names, and a "you choose" in each. Don't ask what you can look up, and don't ask
about fonts, colours or layouts: that is your job. If an answer opens a new question that matters, ask once more. With no
question tool, write the questions in your reply and wait. With nobody there, choose yourself, say so, and carry on.

## Step 2: Do they come to look, to choose, to act or to understand?

Settle this before the look. The same beautiful page is right for one and wrong for another. A shop for engraved name
plates was once built as a show, with one huge plate and big dark panels. It was good work in the wrong place, because
people come there to pick a font and a size.

| They come to | So the page is | First screen |
|---|---|---|
| **Look**: an event, a place, a story, one special product, a portfolio | One real thing that carries the page from top to bottom and changes on the way. Few words | The thing, large |
| **Choose**: fonts, sizes, flavours, materials, models, a catalogue | The choices themselves. Many seen together at one size, in an order that helps to decide. The one picked stays in view beside them and changes at once. Differences are shown, not described | Several choices, already usable |
| **Act**: book, search, pay, use a tool | The action, with short plain blocks under it: a real picture, a short title, one line, one button | The action, ready in about two seconds |
| **Understand**: a project talk, a lesson, a report, the docs, how a thing works | The explanation. Diagrams, named parts, steps, tables and graphs on a bright, calm ground. Each colour means one thing all the way through. Several related things can stand together, because people look from one to the other | What it is, with the real thing in the picture |

A page often has two of these. The main one is the one people would be annoyed to wait for, and it gets the first
screen. Drama costs little on a page for looking. On the other three it stands between the person and what they came
for, so it goes into the things themselves: a better photo of every choice, a clearer diagram, not a bigger panel above them.

**What it has to do comes before how it looks.** Picking one strong colour and a typeface first, and then setting the
words over it, gives the same piece every time. Ask what each screen has to do (show it, compare, explain, take an
order), build the thing that does it, and let the colour and the type help that.

This tells you what to weigh, not what to draw. Nothing in the table is a layout to copy.

## Step 3: Find the one real thing, and its pictures

Character comes from the subject. A style put on top of a subject gives the same page in another costume.

1. Write what only this subject has: the object, a material, a tool, a place, a movement, an order, a sign, a word
   people there use. The first three are what everybody thinks of, so look further.
2. Pick the one that can carry the piece, and let it decide things: its colours are the palette, its shape or its
   order is the layout, the way it moves is the motion. Their own mark, sign or name counts as a real thing too. Tea stands in a row from pale to black. A lock opens as the
   page goes down.
3. Get its pictures before any layout, in this order:
   - **The user's own photos.** Crop hard, or cut the subject out.
   - **Real photos from open collections** when there are none. `scripts/photos.py` finds them and keeps the
     credits. Say that they are stand-ins, and never present them as the user's own place, people or work.
   - Look at 40 or more and keep the strong ones: about ten for a page, every single choice on a page for choosing,
     one great one for a poster. One photo strip and then text is too few, so search again with other words.
4. **Nothing real to show, or three rounds of searching found nothing strong?** Then a style carries it. List every
   style in styles.md that fits, two or more: its Fits line matches the subject and its Feels line matches the person.
   Run `python "<this skill folder>/scripts/roll.py" --fit key1,key2,key3` as its own command, with no `cd` in
   front, and take what it picks. Chosen by you, every subject gets the same safe style. Declare it in the page:
   `<meta name="lamsaya-style" content="riso">`.
5. Finish this sentence: "People will remember the one where ...". It must describe something you can see or do, and
   it has to help the person who opens it, in the state they are in: a tenant holding an eviction notice is worried, a
   skater is bored. "The one with the big name and clean layout" is not an answer.
6. The swap test: put another business's name on it. If it still works, it isn't about this one yet.

**When to make the thing in code.** A stock shiny object, an SVG scene or a shaded vase standing in for a photo reads as
generated at once. 3D and drawing are right when the object belongs to this subject and does something: people turn it,
use it, or watch it become the next thing. Then make it properly (`build.md`, and "What finished looks like" in `web.md`).
Ask what it becomes on the next screen. If the answer is "it spins", use a photo.

Write the plan, one line each: **look, choose, act or understand; the one real thing; pictures; layout; type; colour; motion**.
Show it and keep working, unless they asked to choose.

## Step 4: Build it

Read `references/principles.md` (it is in your row of the table). Each law there says when it helps and when to
skip it. Use the ones that fit this subject and drop the others on purpose. If a style carries the piece, its entry
in styles.md names what it turns around.

### What comes back by itself

These show up every time nothing was chosen, so each one needs a reason you can say in one line. Before you
start, look at what you made last in this folder and go somewhere else.

- A centred hero over a centred paragraph over three equal cards.
- Cream paper with a brown or brick accent. Near black with one bright accent. Dark navy for anything technical.
- Chunky or high-contrast retro serif for anything warm.
- The name huge on a flat colour with nothing else on the first screen.
- Very large words on every page, as if size were character. The sites people use every day show a real picture with a
  normal title, one line and a button.
- The name blown up at the bottom of the footer and cut off by the edge. One shop asked for a new footer two or three more
  times and got this each time, in another colour.
- A giant heavy grotesk, black on off-white, top left, then full-width colour bands each with one giant heading.
  This is this skill's own habit.
- One solid colour with big words over it, screen after screen, whatever the job. The other habit of this skill. The colour
  can be well chosen and it still explains nothing.
- A square-cornered solid button, the same on every page.
- Every heading a short command with a full stop: "Come by." "Talk to us." "Go and look."
- Words on the left and the picture on the right. Every section full width with the same padding.
- A list of services as rows with hairlines between them, with one small photo beside it.
- "How it works" in three numbered steps, then a coloured contact band.
- Small monospace captions for a technical feel.
- The usual AI typefaces: Inter, Instrument Serif, Playfair Display, Space Grotesk, DM Sans, Poppins, Montserrat,
  Fraunces. And one neutral sans for everything.
- Tall, heavy, condensed capitals (Big Shoulders, Bebas, Anton, Oswald, League Gothic) for anything with energy. A page
  about an eclipse and a page about chillies came out in the same face. Get the lettering from the subject: how is it
  written on its own signs, crates, labels, tickets, tools?
- A strong first half, and then headings with paragraphs until the footer.
- Thin rules between every section and under every list item.
- Square boxes and buttons whatever the feeling.

## The floor

This holds in every style and under every principle. Only the user's own words change it.

- **Only what you know.** Never invent facts: a name, years open, customer counts, reviews, prices, dates, an
  address, a phone number, what is included, or a promise like "while you wait" or "no call centre". But a table
  where every cell says `[price]` looks broken. Build around what is known, collect the missing things in one or
  two places, and list them when you hand over. **A public fact gets looked up before it goes on the page**, above all
  a number set large: one poster put a block count from memory in letters a hand high, and no source had that number.
  With no way to search, leave the number out and build on something else.
- **Stand-ins are stand-ins.** Photos from open collections keep their credits and are called stand-ins. They are
  never shown as the user's own place, people or work, and real people get no words put in their mouths.
- **Readable.** Text contrast 4.5:1, large text and interface parts 3:1. Reading text in a readable face, about
  16 px on a phone, on a calm background.
- **Usable.** Tap targets 44 px. On a phone nothing is cut off, nothing scrolls sideways, and the keyboard
  doesn't cover the field.
- **Reachable.** Content and links work without JavaScript and are real text, not only in a canvas or an image.
  `prefers-reduced-motion` gets a still version.
- **Scripts.** Every word in a real font, never traced from a picture. No letter spacing on joined scripts. The
  rest is in `references/languages.md`.
- **No em dashes**, by the owner's choice (see Tells).

## Step 5: Look, then make it better

Not optional. Run `python <this skill folder>/scripts/look.py <page>` (add `--deck 8` for an eight-slide
deck). It takes pictures of the whole thing on desktop and phone and lists what looks wrong. Open the
pictures. Then answer honestly:

1. Put it next to a site or poster you admire. What does that one have that this one doesn't? Could it go
   live tomorrow, apart from the gaps you listed? On a page that tells or sells: is there something to look at
   on every screen, or is it text on a colour?
2. Where does the eye go first? Is that the idea, or just the largest word?
3. Which screen is the weakest? Which two look the same?
4. Is anything cut off, colliding, hard to read, or a letter hidden so the word reads wrong? Ask it at every stop of the
   scroll, and for the bar on top as well.
5. Put another name on it. Does it still fit? Then it isn't about this subject yet. And can the person look, choose,
   act or understand on the first screen, whichever they came for?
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
   fixes more than an effect on top. Smaller, paler or a filter over the fault comes back a second time. When they ask
   again for something new, the skeleton was the fault: change where things sit, what is largest and what it ends on,
   not only the colours.
5. **Look for the same weakness elsewhere** in the piece. It is usually in two more places.
6. **Look again** with look.py and open both sheets, desktop and phone. Check everything that shares the style you
   changed: a second button, the footer.
7. **Hand it over** with the cause, what changed and what is still weak, in a few lines. End with an offer to keep the
   lesson as one line in `~/.claude/lamsaya.md` (or in `references/personal.md` if they use that one): what they
   said, and what fixed it.

## Tells

None of these is ugly by itself, and good designers use most of them. They became signs of generated work
because they show up everywhere, by default. So the question is always the same: was it chosen for this
piece, and does it do a job here? If yes, keep it. If it came by habit, take it out. When the user points at
one, remove the whole family.

- **Em dashes** (U+2014) in text people read. Use a comma, full stop, colon or brackets. Don't swap in a
  spaced en dash, it is the same tell. Ranges like 9 – 6 are fine. The owner of this skill keeps them out of
  everything, in every style.
- **Labels above or beside every heading.** Eyebrows, section numbers like `01 · ABOUT`, `EST · 2019`.
- **Pills** as tags and badges on a square page, worst of all with a pulsing dot, like `NOW ACCEPTING ●`. On a
  page that is round all through, a pill is just its shape.
- **Gradient buttons, boxes, borders and text.**
- **Three equal cards** with an icon, a title and two lines. Tag lines under cards.
- **A hairline running out after a heading**, or one word of it in another colour or in italics.
- **Rainbow tints.** A different pastel per item in a list.
- **Fixed chrome.** Side rails, progress bars, live cursor readouts.
- **Decoration on images.** Tape, stickers, corner badges.
- **Technical marks a normal reader doesn't know**, and warm sign-offs like "Crafted with care".
- **Made-up proof.** Ratings, counts and quotes nobody gave. This one is about honesty, so it is in the floor.

## House rules

**Headings.** The paragraph sits directly under its heading and starts on the same line. Don't leave half
a row empty by accident. Space is fine when it frames something.

**Status.** Show a badge only when something needs attention. Make it a rectangle with slightly rounded
corners, or a flat dot plus a label. Card details go in one quiet line of text, not a row of chips.

**Colour roles.** In an interface: one accent, everything else neutral, colour means something. On a page
that tells or sells: the colours of the pictures, each with a job.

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
the exact thing they want, match it.

With no references and a browser at hand, look at three to five real pages of the same kind before you design:
collectui.com by part (hero, footer, 404, button), motionsites.ai by industry, screensdesign.com for app flows,
inspora.design, bencho.dev for pieces people can use. Take how they work. Many of them share one template, so
their look is the habit to avoid.

## Before handing it over

1. You have looked at the real output twice, at the size people will see it.
2. Text contrast 4.5:1, large text and interface parts 3:1. No word stranded alone on a heading's last
   line. Nested corners: inner radius = outer radius - padding.
3. Menu, headings and content start on the same lines, except where you broke that on purpose.
4. The checks at the end of the file for the medium are done.
5. Tell the user the idea in one line, whether it is for looking, choosing, acting or understanding, the style if one was
   needed, which answer drove which choice, the
   principles you used and the ones you dropped on purpose with the reason (one or two lines), the main effect
   by name, which photos are stand-ins and who took them, the gaps to fill, the reference files you read, and
   anything that still looks off.
