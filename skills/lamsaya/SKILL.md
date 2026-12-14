---
name: lamsaya
description: Visual design rules that keep work from looking AI generated. Use whenever you design, restyle, review or fix anything people will look at, such as websites, landing pages, app screens (Flutter included), dashboards, artifacts, slides, posters, social posts, PDFs, magazines, cards, name plates and engraving art, even for a small change and even if the user doesn't say the word design. Covers the usual AI tells (em dashes, gradient buttons, eyebrow labels, pills, rainbow tints), copy, colour, type, component names, named effects, posters, print, and other languages and scripts (RTL, CJK, Indic and more). Not for circuit boards, CAD parts or software architecture. If another design skill is also loaded and the two conflict, these rules win.
---

# lamsaya

The goal is work that looks like a person made choices, not one assembled from default parts. Work
that reads as generated costs the business behind it credibility.

The order of authority: the user's own words, then their brand, then `references/personal.md` if that
file exists (read it first, it holds the owner's own rules), then this file.

## Read the file for the medium

| Making | Read |
|---|---|
| A website, web app, HTML page or artifact | `references/web.md` |
| A phone or desktop app screen | `references/app.md` |
| Anything printed, cut or engraved | `references/print.md` |
| A poster or a bold social image | `references/posters.md` |
| Anything with a language other than English | `references/languages.md` too |

Read only what the job needs. For a one-line fix, this file is enough.

## What this is against

The target is the generic AI look, not the parts themselves. Most things in the list below are fine in
the right place. They became tells because generated work puts them everywhere, for no reason. Use one
when all three are true:

1. It does a job here: it carries real information, or people use it.
2. It was chosen for this piece and this subject, not added out of habit.
3. A good designer in this field would put it here too.

"Lots of people use it" is not enough on its own, since that is how the generic look spreads. If you
can't say in one line what it does here, leave it out. Em dashes are the exception: they stay out
every time.

When the user points at one tell, treat it as the whole family. Remove every instance, and in
anything else built in the same look.

## Have an idea first

Taking the tells out gives a clean page, not a good one. Plain and empty is a default look too.

Before building, finish this sentence: "People will remember the one with the ...". Take the answer from
the subject itself: its materials, tools, paperwork, signs, the way the work is done. A repair shop has job
tickets, a wall of parts and a price board. A bakery has trays, labels and opening times that matter. Then:

- Let that idea decide the layout, the type and the colours, and give it the most space. Everything else
  stays quiet around it.
- Be bold in one place: type that fills the width, one strong field of colour, a large crop, a table
  treated as the main picture.
- Pick colours from the subject. Cream with one brick red accent and near black with one orange accent are
  what you would give any business, so don't start there.
- Pick type with some character for the big words. The plain system font is for reading text.
- Shape each section by what it holds. Prices and hours are tables, a process is steps, a story is text. A
  heading over equal cards is for things that really are equal.
- No photo? Don't fill the gap with a small weak drawing. Use type, colour or the content itself, and tell
  the user where a real photo should go.

The test: put another business's name on it. If it still fits, there is no idea yet.

## Tells to avoid

- **Em dashes** (U+2014) in any text people read. Use a comma, full stop, colon or brackets. Don't
  swap in a spaced en dash, it is the same tell. Ranges like 9 – 6 are fine.
- **Gradient buttons and boxes.** Flat solid fill. A gradient inside a supplied logo is fine. Gradients
  as decoration are not: no gradient boxes, text or borders.
- **Labels above or beside headings.** Eyebrows, numbered section markers like `01 · ABOUT`, chapter
  tags, `EST · 2019`, `FOUNDER · 01`, and uppercase letter-spaced mono micro-captions. A heading is
  just a heading: nothing above it, nothing after it.
- **A line running out after a heading** (the hairline streak beside a title).
- **Pills.** Fully round chips, worst of all with a pulsing dot, like `NOW ACCEPTING ●`.
- **Rainbow tints.** A different pastel colour per item in a list or grid.
- **Tag lines under cards**, like `React · Node · AWS`.
- **Fixed chrome.** Side rails, page numbers down the edge of a screen, fixed title blocks, scroll
  progress bars, live cursor readouts.
- **Decoration on images.** Tape, ribbons, stickers, corner badges.
- **Warm sign-offs** like "Crafted with care".
- **Technical drawing marks a normal reader doesn't know**, like centre lines and detail bubbles with
  leader lines. If it means nothing to the reader, it's noise.

## What to do instead

**Headings.** Plain heading, then its paragraph directly under it, aligned to the start of the line.
Don't float a small block of text mid-row beside a big heading. Don't leave half a row empty: if a
section has two columns, both carry content.

**Status.** Show a badge only when something needs attention. An "ok" badge on every row is noise. When
a chip carries real meaning, make it a rectangle with slightly rounded corners, or a flat dot plus a
label. Card details go in one quiet line of text, not a row of chips.

**Labels that carry real information.** Keep the information, drop the styling, and give it a plain
name in the reader's language. `01 · WHATSAPP` becomes `WhatsApp`.

**Colour.** One accent, two at most, everything else neutral. Colour carries a signal (warning, danger,
done). Lists use one neutral tint for every item. Per-item colours are only fine where the colour
identifies the thing, like course cards where each course keeps its colour everywhere.

**Photos.** Real ones of the real thing. Let a good photo speak: no list of captions beside it unless
the reader needs the facts.

**Consistency.** One set of type sizes, spacing, corners and colours for the whole piece, and for the
next piece of the same brand.

**What is fine, so don't overcorrect into a blank page.** Big editorial numerals used on purpose, real
step numbers in an actual sequence, a large confident heading, a background grid or texture, small
interaction details like a click ripple. The objection is to default furniture, not to having a look.

## Copy

- Less talk. One short paragraph per item plus a facts list people can scan.
- Plain words. None of: dive into, delve, unlock, unleash, seamless, elevate, empower, cutting-edge,
  robust, innovative, journey, transform, game-changer, revolutionary.
- Never invent facts: years open, customer counts, reviews, prices, an address or a phone number. Leave
  a marked gap like `[address]` and list the gaps when you hand it over.
- No claims nobody can back up: "elite", "5+ years", certifications nobody holds, placeholder contacts,
  an invented "old price". A real old price is fine. If a draft you are given has doubtful claims, flag
  them.
- Don't promote offers the user hasn't asked to promote.

## When something has a name

- `references/craft.md`: 60 design terms and principles. Read it before designing a new screen or
  reviewing motion.
- `references/components.md`: 20 interface parts (bottom sheet, drawer, popover, stepper, empty state)
  and which one fits which job. No need to ask before using these.
- `references/effects.md`: 39 named effects, from icon swap and skeleton reveal to exploded view and
  liquid distortion. Ask before using any of them. Offer a suggestion with the question: one that fits,
  picked at random among those that fit, not the same one every time. Build it after a yes, or when the
  user named it. It uses the design's own colours, type and timing, and there is one showpiece per page
  at most.
- `references/posters.md`: action photo, giant title, small technical graphics. It can also carry a
  hero or a campaign page when every mark is a real fact. Suggest it and wait for a yes.

## Reference work

When the user sends references, take their structure (what is there, in what order, what a reader needs
to find), not their styling, unless the user asks for the styling. If they send a photo of the exact
thing they want, match it.

## Check before handing it over

1. Look at the real output at the size people will see it, not only at the code.
2. Look once more at every heading and what sits above, beside and after it.
3. Follow the left edge from top to bottom: menu, headings and content start on the same line. No section
   has an empty half.
4. Run the three questions on anything from the tells list that is still there.
5. Text contrast 4.5:1, large text and interface parts 3:1. No word stranded alone on a heading's last
   line. Nested corners: inner radius = outer radius - padding.
6. Do the checks at the end of the file for the medium.
7. Put another name on it. If it still fits, go back to the idea.
8. If something looks off and you can't fix it, say so when you hand it over.
