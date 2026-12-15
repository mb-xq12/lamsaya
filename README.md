# lamsaya

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/hero-still.jpg">
  <img src="assets/hero.webp" alt="The word LAMSAYA as wide as the picture, behind two real hands shaping wet clay. Every second the colour changes, and so does the way the photo melts into the page: smudged, cut straight, brushed, sprayed, printed in dots." width="100%">
</picture>

A design skill for Claude Code. It makes websites, slides and posters that look like a person designed them.

Ask an AI for a design and you get one of three things: the page everybody else got, a clean page with nothing on it, or a shiny object made in code. lamsaya sends Claude to look for real photos first, and then gives it one idea to build around them.

The name is from the Arabic word lamsa (لمسة), a touch. As in the human touch.

**[See it live](https://mb-xq12.github.io/lamsaya/)**, with the pages from this README to open and press.

## Install

Type this in Claude Code:

```text
/plugin install lamsaya --marketplace mb-xq12/lamsaya
```

Or this in a terminal:

```bash
claude plugin install lamsaya --marketplace mb-xq12/lamsaya
```

Then start a new session and ask for a design. It loads by itself, or you can type `/lamsaya`. If you have your own photos, put them in the folder first. They beat anything it can find.

You can also ask it to review a page you already have: `/lamsaya review index.html`. It looks and tells you, and changes nothing.

<details>
<summary>Older Claude Code, updates, or by hand</summary>

If your Claude Code doesn't know `--marketplace`, do it in two steps:

```bash
claude plugin marketplace add mb-xq12/lamsaya
claude plugin install lamsaya@lamsaya
```

To update: `claude plugin marketplace update lamsaya`, then `claude plugin update lamsaya@lamsaya`.

By hand, on Mac and Linux:

```bash
git clone https://github.com/mb-xq12/lamsaya
mkdir -p ~/.claude/skills && cp -r lamsaya/skills/lamsaya ~/.claude/skills/
```

By hand, on Windows (PowerShell):

```powershell
git clone https://github.com/mb-xq12/lamsaya
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
Copy-Item -Recurse -Force lamsaya\skills\lamsaya "$HOME\.claude\skills\"
```

Use the plugin or the copy, not both.

</details>

## One prompt, with and without

<img src="assets/compare.webp" alt="Two pages for the same bicycle shop. On the left a green gradient, a round orange button, a row of white cards with emoji, prices and opening hours. On the right a bright blue page with a real bicycle chain lying across huge white letters that say Corner Bikes, a photo of a mechanic in a workshop, and an ending with marked gaps for the address, hours and phone." width="100%">

> Make a one-page website for Corner Bikes, a small bicycle repair shop. Save it as index.html.

That is the whole prompt, given once to Sonnet 5.5 on its own (left) and once with lamsaya (right). The designs are as they came out. Two bugs in the second page were fixed by hand later, a bite in the chain's cut-out and the layout on phones, and the skill now checks for both. You can open both: [on its own](https://mb-xq12.github.io/lamsaya/corner-bikes/alone.html), [with lamsaya](https://mb-xq12.github.io/lamsaya/corner-bikes/with.html).

On its own it made up the prices, the opening hours, an address and "most repairs done same day". With lamsaya it found a real chain, cut it out, laid it across the name, and left the things it didn't know as marked gaps. It isn't perfect: the cut-out chain has a rough edge, and it wrote "no call centre" on the page when nobody had told it that.

### Then tell it what's wrong

<img src="assets/feedback.webp" alt="Before and after. Before: a plain yellow rectangle for a button, and a tiny photo of a chain link lost in an empty beige section. After: the button has the shape of a chain link with a pin hole at each end, and the photo of the link in a hand fills the side of the screen." width="100%">

> look at index.html. the top is good but the small photos in the middle look lost and theres nothing to look at there, and the button is boring. fix it

Nobody mentioned a chain link. It read "boring" as "this button could belong to any shop" and took a shape from the subject. This was its second try: the first one gave the button a stock arrow, so the skill got stricter and the test ran again. [Open the page](https://mb-xq12.github.io/lamsaya/corner-bikes/after.html).

These are single runs and not a benchmark, so try it on your own work.

## Websites

<a href="https://mb-xq12.github.io/lamsaya/kiln-lane/"><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/site-still.jpg">
  <img src="assets/site.webp" alt="The first screen of a page for a pottery studio called Kiln Lane. A tall jug stands in front of huge rust-coloured letters. Blue glaze rises from the bottom, covers the whole screen, then drains away and leaves a blue pot and blue letters. Then the same in green." width="100%">
</picture></a>

One pot in front of the name, standing on a floor in the colour of its glaze. The page changes the way a pot does: it gets dipped. The button is a bowl. Kiln Lane is a made-up studio, the pots are real. [Open it and press the pot](https://mb-xq12.github.io/lamsaya/kiln-lane/).

This page, the posters and the slide took several rounds between a person and Claude. They are not one-prompt results. The skill is written from what worked in them and what got sent back.

## Posters and slides

<img src="assets/posters.webp" alt="Three posters. CLAY: hands on clay in front of a big serif word, everything in one brick red that smudges into cream paper. WAKE: a rooster in front of tall cream letters on full red. CALM: a swan in front of wide blue letters, the water breaking into the page in thin horizontal strokes." width="100%">

One photo, one short word behind the subject, and one colour taken out of the photo. The blend is different each time because it comes from the subject: clay smudges, water breaks into lines, and the rooster gets the whole page.

<img src="assets/slide.webp" alt="A presentation slide. The word LATE in huge green letters grows out of a green block, and a potter in a green knitted hat sits in front of it." width="100%">

The same recipe as an opening slide. In PowerPoint the title stays normal text that you can change.

## It knows effects by name

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/effects-still.jpg">
  <img src="assets/effects.webp" alt="Twelve small tiles, each playing one effect with its name under it: number pop-in, like button, gooey plus reveal, dropdown menu morph, 3D tilt, card stack hover, book flip, exploded view, particle morph, dot matrix reveal, warped grid and ASCII animation." width="100%">
</picture>

These are 12 of the 39. Ask for one by name. On a new design it picks one itself and tells you which, so you can say no. On something you already have, it asks first.

## How it thinks

**Pictures come first.** Yours if you have them. If not, it searches Wikimedia Commons, keeps the name and licence of every photo, and tells you which ones are stand-ins. If no photo fits, the words become the picture.

**Once is an idea, twice is a habit.** Pills, badges and small labels aren't evil. They became a tell because AI repeats them everywhere. The same goes for its own good tricks, so it doesn't use the same one twice in a set.

**It looks at its work.** It opens the page in your browser, takes pictures on desktop and phone, and fixes the weakest parts before you see it.

**It can take criticism.** Say what bothers you in your own words. It looks for the cause, builds the weak part again, and offers to write the lesson down so you don't have to say it twice.

**It doesn't make things up.** It is told not to invent years, reviews, prices or phone numbers. You get a marked gap and a list of what to fill in.

## What's inside

Only `SKILL.md` loads every time. Claude opens the other files only when the job needs them.

| File | What it covers |
|---|---|
| `SKILL.md` | The steps and the rules that hold for every design |
| `pictures.md` | Finding real photos, cutting out, one colour, and five ways to blend a photo into a page |
| `directions.md` | Twelve ways to build a design on photos |
| `web.md` | Websites and HTML pages |
| `slides.md` | Presentations, in PowerPoint or HTML |
| `posters.md` | Two poster recipes |
| `build.md` | 3D, scroll and motion, for things that have to move, and typefaces |
| `app.md` | App screens, with Flutter names |
| `print.md` | Print, cards, plates and laser engraving |
| `languages.md` | Arabic and other right-to-left scripts, Chinese, Japanese, Korean, Indian scripts, Thai, accents |
| `craft.md` | 60 design, UX and animation terms |
| `components.md` | 20 interface parts and when to use each |
| `effects.md` | 39 named effects and when to leave them out |

## Tools you can use on your own

They need Python 3, and nothing else to install. The first two also need Chrome, Edge or Brave.

```bash
# pictures of every screen of a page on desktop and phone, and a list of what looks wrong
python skills/lamsaya/scripts/look.py your-page.html

# press something and see twelve moments of what happens next, on one sheet
python skills/lamsaya/scripts/look.py your-page.html --film ".next-button"

# one finished picture in an exact size, for a poster
python skills/lamsaya/scripts/look.py poster.html --save poster.png --size 1080x1440 --scale 2

# free photos from Wikimedia Commons, with the credits saved
python skills/lamsaya/scripts/photos.py find "potter hands" "kiln"
python skills/lamsaya/scripts/photos.py get 3 11 14

# em dashes, pills, gradients, cliche words and other tells in the code, with file and line
python skills/lamsaya/scripts/scan.py path/to/your/site
```

What they print are things to look at, not errors. They never change your files.

Cutting a subject out of its background needs one extra tool. Claude asks before installing it, or you can use Remove Background in PowerPoint.

## Make it yours

These are opinions, and yours may differ. Make a file at `~/.claude/lamsaya.md` and write what you like, what you hate and how your brand looks. Claude reads it first and it wins over the rules here. It sits outside the skill, so an update doesn't touch it.

## Good to know

- It searches, builds, looks and fixes, so it takes longer and costs more. For the bicycle shop, Sonnet 5.5 took under a minute and $0.08 on its own, and about 10 minutes and $0.56 with lamsaya.
- Photos from Wikimedia Commons have licences. Most ask for a credit, and some ask you to share the changed photo under the same licence. Claude writes the credits down. Check them before you print or sell something.
- It was made and tested in Claude Code on Windows. The files are plain Markdown and Python, so other agents and systems may work too, but that is untested.
- Most of the Arabic and laser rules come from real jobs. The print numbers and the rules for other languages are standard practice, and the languages still need a look from native readers. If you read one of them, please open an issue.
- The laser numbers come from one CO2 machine. Test on yours first.

## Credits

The poster recipes and some of the term lists started from videos by [@charles.unemployed](https://www.tiktok.com/@charles.unemployed) on TikTok. Working versions of many effects are at [transitions.dev](https://transitions.dev) and [Originkit](https://www.originkit.dev). No code from them is included here.

The photos are from Wikimedia Commons, cut out and recoloured:

- Hands on clay: [Cantirer treballant el fang](https://commons.wikimedia.org/wiki/File:Cantirer_treballant_el_fang.jpg) by Guillem Boleda, CC BY-SA 4.0
- The potter on the slide: [أنامل الطين](https://commons.wikimedia.org/wiki/File:%D8%A3%D9%86%D8%A7%D9%85%D9%84_%D8%A7%D9%84%D8%B7%D9%8A%D9%86.jpg) by Abdo tahoon, CC BY-SA 4.0
- Rooster: [Rooster in Kathmandu, Nepal](https://commons.wikimedia.org/wiki/File:Rooster_in_Kathmandu,_Nepal.jpg) by Ashes Sitoula, CC0
- Swan: [Swan on Lake Geneva](https://commons.wikimedia.org/wiki/File:Swan_on_Lake_Geneva.jpg) by Michael, public domain
- Pots: [jug by Michael Casson](https://commons.wikimedia.org/wiki/File:Thrown_jug_by_Michael_Casson_%28YORYM-2004.1.84%29.JPG), [vase by Royal Lancastrian](https://commons.wikimedia.org/wiki/File:Thrown_vase_by_Royal_Lancastrian,_Pilkington%27s_Tile_%26_Ceramics_Co._Limited._%28YORYM-2004.1.2982%29_%28cropped%29.JPG), [fluted jar by Katharine Pleydell-Bouverie](https://commons.wikimedia.org/wiki/File:Thrown,_Fluted_jar_by_Katharine_Pleydell-Bouverie_%28YORYM-2004.1.2065%29.JPG), photographed by York Museums Trust, CC BY-SA 3.0
- Bicycle chain: [Racing bicycle chain](https://commons.wikimedia.org/wiki/File:Racing_bicycle_chain_%28detail%29.jpg) by Cjp24, CC BY-SA 4.0
- Chain link in a hand: [Bicycle chain broken by shearing the flange off a pin](https://commons.wikimedia.org/wiki/File:Bicycle_chain_broken_by_shearing_the_flange_off_a_pin.jpg) by Andrew Kvalheim, CC BY-SA 4.0
- Mechanic: [The Bicycle Mechanic](https://commons.wikimedia.org/wiki/File:The_Bicycle_Mechanic.jpg) by NoahNairobi, CC BY-SA 4.0
- Chainring: [Bicycle Chain TW](https://commons.wikimedia.org/wiki/File:Bicycle_Chain_TW_20050802_161550_35095.jpg) by Tony Webster, CC BY 3.0
- Chain tool: [Disassembling a bicycle chain with a chain tool](https://commons.wikimedia.org/wiki/File:Disassembling_a_bicycle_chain_with_a_chain_tool.JPG) by AndrewDressel, CC BY-SA 3.0
- Workshop: [U.S. Army photo](https://commons.wikimedia.org/wiki/File:Stay_safe,_follow_bicycle_laws_this_summer_%286245829%29.jpg), public domain

## License

The skill, the scripts and the code are under the [MIT license](LICENSE). Use them, change them, sell what you make with them.

The photos keep their own licences, listed above. The pictures and demo pages in `assets` and `docs` that are made from a CC BY-SA photo are shared under that same licence.
