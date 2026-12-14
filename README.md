# lamsaya

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/hero-still.jpg">
  <img src="assets/hero.webp" alt="Big red 3D letters say: Design that doesn't look prompted. A typical AI page drops on top of them and comes apart. Its parts are named: label over the heading, gradient text, cliche copy, pill buttons, made-up numbers. A yellow ball knocks them all away and lands as the full stop." width="100%">
</picture>

A design skill for Claude Code. It keeps your websites, apps, posters and prints from looking AI generated.

Ask an AI for a page and you often get the one everybody else got: a small label above the heading, a round gradient button, three equal cards, and "10k+ happy users" that nobody counted. lamsaya teaches Claude to notice that, and to start from an idea instead.

The name is from the Arabic word lamsa (لمسة), a touch. As in the human touch.

## Same prompt, with and without

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/compare-still.jpg">
  <img src="assets/compare.webp" alt="A yellow ball drags a divider across two real pages for the same bicycle shop. Sonnet 5.5 on its own made a green page with a small bike drawing and price cards. With lamsaya it made a blue page with huge white letters and a black and yellow price board. Then the same for Haiku 5.5." width="100%">
</picture>

> Make a one-page website for Corner Bikes, a small bicycle repair shop. Save it as index.html, one self-contained file. No external images.

That is the whole prompt. It doesn't mention the skill, Claude picked it up by itself. These are real pages, one run each, and nobody edited them.

On their own, Sonnet 5.5 and Haiku 5.5 wrote the same headline: "Your bike, back on the road." Sonnet also made up six prices, an address and a phone number. Haiku made up "1,000+ bikes serviced" and a story about starting in a garage.

With lamsaya they started from the shop's price board and repair ticket, and left `[price]` where they didn't know one.

Opus 5.5 needs it less. On this prompt it made a good page without the skill too, with the gaps marked. One prompt is an example and not a benchmark, so try it on your own work.

## One shop, six jobs

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/made-still.jpg">
  <img src="assets/made.webp" alt="A pink table with six things for the same bicycle shop, all in blue, yellow and black: a website, a phone app, a poster with a big 622, tiles with the word bicycle in other scripts, a laser-engraved wooden sign and a printed repair ticket. A yellow ball hops from one to the next and each one moves." width="100%">
</picture>

The same rules work past the browser. The website is the real Sonnet page from the test above. The other five are samples made for this picture.

## It knows effects by name

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/effects-still.jpg">
  <img src="assets/effects.webp" alt="Twelve small tiles, each playing one effect with its name under it: number pop-in, like button, gooey plus reveal, dropdown menu morph, 3D tilt, card stack hover, book flip, exploded view, particle morph, dot matrix reveal, warped grid and ASCII animation." width="100%">
</picture>

These are 12 of the 39. Ask for one by name, or let it suggest one that fits. It waits for your yes before adding any of them.

## Install

```bash
git clone https://github.com/mb-xq12/lamsaya
```

Then copy the `skills/lamsaya` folder into your Claude Code skills folder.

Mac and Linux:

```bash
mkdir -p ~/.claude/skills && cp -r lamsaya/skills/lamsaya ~/.claude/skills/
```

Windows (PowerShell):

```powershell
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
Copy-Item -Recurse lamsaya\skills\lamsaya "$HOME\.claude\skills\"
```

Start a new Claude Code session and ask for a design. It loads by itself, or you can type `/lamsaya`.

## How it thinks

**It has an idea first.** Before building, Claude has to finish the sentence "People will remember the one with the ...". If you could put another business's name on the result and it still fits, it goes back.

**It asks what a thing is for.** Pills, badges and gradients aren't evil. They became a tell because AI puts them everywhere. If something does a real job in your design, it stays. If nobody can say what it's for, it goes.

**It doesn't make things up.** No invented years, reviews, prices or phone numbers. You get a marked gap and a list of what to fill in.

## What's inside

Only `SKILL.md` loads every time. Claude opens the other files only when the job needs them.

| File | What it covers |
|---|---|
| `SKILL.md` | The rules that hold for every design |
| `web.md` | Websites and HTML pages |
| `app.md` | App screens, with Flutter names |
| `print.md` | Print, cards, plates and laser engraving |
| `posters.md` | Bold posters with small technical graphics |
| `languages.md` | Arabic and other right-to-left scripts, Chinese, Japanese, Korean, Indian scripts, Thai, accents |
| `craft.md` | 60 design, UX and animation terms |
| `components.md` | 20 interface parts and when to use each |
| `effects.md` | 39 named effects and when to leave them out |

## Check a site you already have

```bash
python skills/lamsaya/scripts/scan.py path/to/your/site
```

It needs Python 3 and nothing else. It lists em dashes, pills, gradients, wide letter spacing, cliche words and other tells, with the file and line. These are things to look at, not errors. It never changes your files.

## Make it yours

These are opinions, and yours may differ. Create `references/personal.md` inside the installed skill and write what you like, what you hate and how your brand looks. Claude reads it first and it wins over everything else. Keep a copy somewhere, so you don't lose it when you update the skill.

## Good to know

- It reads more and checks more, so it costs more. In the test above, Sonnet went from $0.09 to $0.13 for the page, and Opus from $0.41 to $0.83.
- It was made and tested in Claude Code. The files are plain Markdown, so other agents that read skills may work too, but that is untested.
- Most of the Arabic and laser rules come from real jobs. The print numbers and the rules for other languages are standard practice, and the languages still need a look from native readers. If you read one of them, please open an issue.
- The laser numbers come from one CO2 machine. Test on yours first.

## Credits

The term lists started from short videos about design, including one by [@charles.unemployed](https://www.tiktok.com/@charles.unemployed) on TikTok. Working versions of many effects are at [transitions.dev](https://transitions.dev) and [Originkit](https://www.originkit.dev). No code from them is included here.
