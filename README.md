# lamsaya

![Design that doesn't look prompted. The word prompted is smeared by a thumb, like wet ink.](assets/banner.png)

A design skill for Claude Code. It keeps your websites, apps, posters and prints from looking AI generated.

Ask an AI for a page and you get the same one as everybody else: a small label above every heading, a "Most popular" pill, one coloured line in the headline, and "8k+ customers" that nobody counted. lamsaya teaches Claude to notice that, and to start from an idea instead.

The name is from the Arabic word lamsa (لمسة), a touch. As in the human touch.

## Same prompt, with and without

> Make a one-page website for Corner Bikes, a small bicycle repair shop. Save it as index.html, one self-contained file. No external images.

| Without lamsaya | With lamsaya |
|---|---|
| ![A dark page with an orange EST. 2009 badge, a centred two-colour headline, two buttons and a small grey bike drawing](assets/without.png) | ![A dark green page with the shop name in huge cream and yellow letters, and a price list right under it](assets/with.png) |

Both are Claude Sonnet 4.6, and neither page was edited. The prompt doesn't mention the skill, Claude picked it up by itself.

The page on the left says the shop opened in 2009 and fixed over 8,000 bikes. It made that up. The page on the right turned the shop's price board into the design, and left `[£XX]` where it didn't know a price.

An earlier version of the skill gave a clean but boring page for this same prompt. That is why it now starts with an idea. Take this as an example and not a benchmark.

## Install

```bash
git clone https://github.com/hshdbhsudh-code/lamsaya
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

**It asks before showing off.** It knows 39 effects by name, from a simple icon swap to an exploded product view. It suggests one that fits and waits for your yes.

## What's inside

Only `SKILL.md` loads every time. Claude opens the other files when the job needs them, so it stays light on tokens.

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

- It was made and tested in Claude Code. The files are plain Markdown, so other agents that read skills may work too, but that is untested.
- Most of the Arabic and laser rules come from real jobs. The print numbers and the rules for other languages are standard practice, and the languages still need a look from native readers. If you read one of them, please open an issue.
- The laser numbers come from one CO2 machine. Test on yours first.

## Credits

The term lists started from short videos about design, including one by [@charles.unemployed](https://www.tiktok.com/@charles.unemployed) on TikTok. Working versions of many effects are at [transitions.dev](https://transitions.dev) and [Originkit](https://www.originkit.dev). No code from them is included here.
