# Websites, web apps and HTML pages

## Layout

- Navigation is a plain horizontal top bar.
- Badge corners about 4px. Even `rounded-md` reads as a pill at badge size, and
  `border-radius: 999px` or `rounded-full` always does.
- Buttons: solid accent fill, plain sentence-case text.
- Long explanations go in captions or a details view.

## Diagrams and SVG

- Text inside a drawn box sits at the box centre (`text-anchor="middle"` at the centre x, vertically
  centred too). Off-centre labels read as sloppy.
- Long explanations go in the HTML caption, never in SVG `<text>`. SVG text can't wrap and overflows on
  phones.
- If a drawing is too dense for a phone, simplify it: show one branch in full and the rest reduced.
  Don't make people pan sideways to find content.

## Check

1. Run the scan on the source or the built output:
   `python -I <this skill folder>/scripts/scan.py <folder or files>`.
   Hits are candidates, not verdicts: a gradient in a photo overlay or a round avatar may be fine. Judge
   each hit and fix the real ones.
2. Look at it at phone width, 390px and 360px. No horizontal scroll, cards keep their shape, nothing
   hidden behind panning.
3. Tap targets at least 44 to 48 px, even when the icon is drawn smaller.
4. Body lines about 65ch at most. `text-wrap: balance` on headings.
5. `tabular-nums` on prices, tables, timers and counters.
6. Every async action has loading, empty and error states.
7. Motion 150 to 300 ms, eased, and `prefers-reduced-motion` respected.
8. Inputs accept phone numbers and digits in any common form.
9. Keyboard works: visible focus, Escape closes what opened.
