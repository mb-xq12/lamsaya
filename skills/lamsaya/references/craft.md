# Craft reference: 60 terms and principles

The topics come from three short videos: "20 ways to unslop AI designs", "20 design
terms you should know" and "20 principles of UX and animation". Know them and apply them,
don't recite them. They hold for web pages and for app screens; Flutter equivalents are
noted where they differ. Where an item overlaps a rule in SKILL.md, SKILL.md wins.

## 1. Unslop checklist

1. **Delete filler badges.** "New", "Beta", "AI-powered", sparkle chips that say nothing.
   Same family as the pill and status rules in SKILL.md.
2. **Drop redundant labels.** A label that repeats what is already obvious: "Email" above a
   field whose placeholder says Email, "Features" above a list of features.
3. **Unitalicize random words.** One word in a headline set italic, serif, coloured or
   underlined for drama is a generated-page tell. Emphasis only where the sentence needs it.
4. **Mono only where needed.** Monospace for code, part numbers, IDs, data. As a style for
   labels or headings it is a generated-page tell, unless the style calls for it.
5. **Use a design system.** Fixed scales as tokens: spacing (4/8 base), type sizes, radii,
   colours, shadows. No one-off values.
6. **Show the actual product.** Real screenshots, real UI, real photos of the product. Not
   abstract blobs, stock people or generic illustrations.
7. **Enlarge the main feature.** The one thing that matters gets the most space. Six equal
   cards say nothing is important.
8. **Group with spacing.** Related things close together, groups separated by clearly more
   space. Spacing before borders and boxes.
9. **Make headlines specific.** Say what it does and for whom ("Bike repairs done the
   same day"), not "Elevate your workflow".
10. **Emphasize the CTA.** One primary action per view, visually dominant. Secondary
    actions as outline or text buttons.
11. **Add an accent colour.** One brand accent, used sparingly for actions and state;
    everything else neutral. (SKILL.md, Colour roles.)
12. **Keep icons consistent.** One icon set: same stroke width, size, corner style, filled
    or outlined, not mixed.
13. **Remove embellishments.** Decorative glows, sparkles, blobs, gradient strokes,
    shadows on everything.
14. **Inner radius = outer radius - padding.** Nested rounded shapes must be concentric.
    Card radius 16 with 8 padding gives an inner radius of 8 (never below 0). Equal radii
    inside and out look pinched at the corners.
15. **Improve text contrast.** WCAG: 4.5:1 for body text, 3:1 for large text (24px+, or
    about 19px bold) and for UI parts like borders and icons. Grey placeholder text on grey
    fields usually fails.
16. **Wrap headlines properly.** Balanced lines, no single word stranded on the last line,
    breaks at phrase boundaries. CSS `text-wrap: balance` on headings, `text-wrap: pretty`
    on paragraphs. Check headings in every language.
17. **Align by eye, not pixels.** Optical alignment: a play triangle sits a little right of
    centre, round shapes overshoot square ones, a single item in a box sits slightly above
    the true middle.
18. **Use tabular nums.** `font-variant-numeric: tabular-nums` for prices, tables, timers,
    counters, anything that updates, so digits don't jump. Flutter:
    `fontFeatures: [FontFeature.tabularFigures()]`.
19. **Add loading states.** Anything slower than about 300 ms shows a skeleton, spinner or
    a busy button. Design the empty and error states too, not only the full one.
20. **Animate useful feedback.** Motion confirms something (pressed, toggled, added,
    failed). Motion for decoration is noise.

## 2. Design terms

1. **Kerning.** Space between specific letter pairs (AV, To). Fonts carry it; keep
   `font-kerning: normal`. Manual kerning only for logos and very large display text.
2. **Optical centre.** The visual centre sits a little above the geometric one. Lift lone
   elements (an icon in a tile, a title on a cover) a few percent.
3. **Tabular numbers.** Equal-width digits, against proportional ones. See unslop 18.
4. **Layout shift.** Content jumping while things load. Give images width/height or
   `aspect-ratio`, reserve space for late content, keep web-font metrics close to the
   fallback. Measured as CLS.
5. **Tracking.** Uniform letter spacing across a run of text. Large headings can tighten
   slightly (-0.01 to -0.02em). **Never on scripts that join**,
   like Arabic or Hindi (languages.md).
6. **Optimistic update.** The UI shows the result at once and reconciles with the server,
   rolling back with a message if it fails. A switch flips the moment it's tapped.
7. **x-height.** Height of lowercase letters. Big x-height reads better small. When pairing
   or swapping fonts, match x-heights, not point sizes.
8. **Touch target.** At least 44x44 pt (Apple) or 48x48 dp (Material). The tappable area
   can be bigger than what's drawn.
9. **Leading.** Line height. Body 1.4 to 1.6, headings 1.0 to 1.2. Many other scripts need more, like Arabic (about
   1.6 to 1.8) for its tall ascenders, deep descenders and marks.
10. **Origin-aware animation.** Things grow from where they came from: a menu scales out of
    its button (`transform-origin` at the trigger), a popover from its anchor. In RTL the
    origin mirrors.
11. **OKLCH.** A colour space built on perceived lightness, chroma and hue. Equal lightness
    steps look equally light, so shade ramps and dark modes come out even. CSS `oklch()`.
12. **Widow.** A single word alone on the last line (an orphan is a lone line at the top of
    a column or page). Fix with `text-wrap`, a rewrite, or a non-breaking space.
13. **Safe area.** Screen parts covered by the notch, rounded corners, status bar or home
    bar. CSS `env(safe-area-inset-*)` with `viewport-fit=cover`; Flutter `SafeArea`. Videos
    have their own: TikTok and Reels cover the bottom and right edges with captions and
    buttons, so keep text out of those zones.
14. **Stagger.** List items animate in one after another with a small delay (30 to 60 ms
    each), the whole set still short.
15. **Line length.** 45 to 75 characters per line for body text (`max-width: 65ch`).
16. **Affordance.** How something looks tells you how to use it: buttons look pressable,
    links look tappable, a handle looks draggable.
17. **Combobox.** A text input with a filtering dropdown (searchable select). Use it instead
    of a long plain select; it must work by keyboard.
18. **Interruptible animation.** A new input can reverse or redirect an animation mid-way
    without waiting or jumping. Use transitions or springs, not fixed keyframes, for
    anything the user drives.
19. **Progressive disclosure.** Essentials first, the rest on demand (an "Advanced" section,
    a details view). The same idea as the "less talk" copy rule.
20. **Shared element transition.** One element morphs between two screens (thumbnail to
    full view, card to page) to keep context. Web: View Transitions API. Flutter: `Hero`.

## 3. UX and animation principles

Items 1 to 12 are Disney's twelve principles of animation applied to UI; keep every one of
them subtle in an interface. Items 13 to 20 are UX laws.

1. **Squash and stretch.** Shape gives under force: a pressed button scales to about 0.97.
2. **Anticipation.** A small wind-up opposite to the main move. Use sparingly in UI.
3. **Staging.** One focus at a time; dim or blur the rest (a modal's backdrop).
4. **Pose to pose.** Design the start and end states and let the system interpolate.
5. **Follow through.** Parts settle after the main move stops: a slight overshoot via a
   spring.
6. **Slow in and slow out.** Easing. Ease-out for things entering, ease-in for things
   leaving. Linear movement looks mechanical (linear is fine for spinners and progress).
7. **Arcs.** Natural motion curves rather than travelling in straight lines.
8. **Secondary action.** Supporting motion that backs up the main one (an icon reacting when
   its switch flips). It must not compete.
9. **Snappy timing.** Most UI motion 150 to 300 ms, almost nothing past 500 ms. Exits faster
   than entrances.
10. **Exaggerated feedback.** The response must be clearly noticeable: a wrong password
    field shakes.
11. **Solid drawing.** Consistent perspective, volume and light. Shadows and elevation all
    agree on one light source.
12. **Appeal.** The whole reads as clear and designed, with some personality.
13. **Fitts's law.** Time to hit a target grows with distance and shrinks with size. Keep
    important targets big and near the thumb; screen edges are easy to hit.
14. **Bigger hit areas.** Extend the tap zone past the drawing with padding, especially for
    small icons and inline links. Neighbouring targets share an edge, with the spacing as padding inside
    them, so a hover effect doesn't drop out in the gap between two menu links.
15. **Hick's law.** Decision time grows with the number of choices. Cut options, group them,
    mark the recommended one.
16. **Miller's law.** People hold about 4 to 7 items in mind. Chunk information: phone
    numbers in groups, settings in sections.
17. **Doherty threshold.** Answer within about 400 ms to keep people engaged. If the real
    work is slower, show progress or update optimistically.
18. **Postel's law.** Accept input liberally, send output strictly. Phone numbers with or
    without the country code, spaces or dashes, local digits (٠١٢٣, ०१२३) as well as 0123; normalise
    on save.
19. **Jakob's law.** People spend most of their time in other apps and sites, so follow
    familiar patterns: the logo goes home, the cart sits where shops put it (mirrored in
    RTL), settings live under the usual icon.
20. **Frequency of use.** The most used actions get the easiest reach and fewest steps; rare
    ones can live deeper in settings.

Respect `prefers-reduced-motion` (Flutter: `MediaQuery.disableAnimations`): keep the
feedback, drop the travel.
