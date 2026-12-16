# Effects by name: 39 transitions and showpieces

This is a vocabulary, not a checklist. It exists so that when the user names an effect you
know what they mean and how to build it well, and so you have something good to suggest.

Where an item clashes with SKILL.md, SKILL.md wins.

## When to ask

- **A new piece:** choose one showpiece yourself, the one that shows the idea best. Build it in the first
  draft and name it when you hand over, so the user can say no. Add the small interactions that belong to it.
- **Something that already exists:** ask in one short message before adding an effect, and bring a
  suggestion instead of an empty question. Example: "I can let the hero photo of the drill come apart as
  an exploded view when you scroll. Want it, or keep it still?" If there is no way to ask, leave it out
  and put the suggestion at the end of your message.
- If the user named an effect, that is a yes.
- Don't choose the same one every time. Pick from the ones that fit this page, at random if several do.
- Plain loading, empty, error and focus states need no permission. They are basics.

## Keep the design consistent

- The effect uses the page's own colours, type, corner radii and spacing. A new colour or font
  that comes with it makes it look pasted in.
- One set of durations and easings for the whole site.
- The same action gets the same effect everywhere.
- If an effect only looks right after changing the design around it, choose another one.

## Ground rules

- **Interactions** (section 1) are fine wherever the matching state really exists: a like, an
  error, a load. Use as many as the interface needs, all with the same timing and easing.
- **Showpieces** (section 2): usually one per page, for a hero, a portfolio or a product story. Two tend
  to fight. It shows something about the subject, or it is decoration. Not on checkout, forms, dashboards or admin pages.
- `prefers-reduced-motion`: show the end state, or a plain fade.
- Hover does not exist on touch. Every hover effect needs a tap version or a good still state.
- Animate `transform`, `opacity` and small `filter: blur()`. Avoid animating layout.
- WebGL and canvas: load after the main content, pause off screen and in hidden tabs, cap
  device pixel ratio at 2, show a still image when WebGL is missing. Test on a mid-range phone.
- Real text and links stay in HTML. Never put content only in a canvas. Split or scrambled
  text needs the full string for screen readers (`aria-label`, pieces `aria-hidden`).
- Splitting text into letters breaks scripts that join, like Arabic and Hindi.
  Split by word or line instead.
- Names marked **(check)** are not standard terms. The meaning given is the most likely one.
  Confirm it with the user in one line before building.

## 1. Interactions

### Numbers and text

1. **Number pop-in.** When a value changes, only the changed digits roll or rise in with a
   slight blur and a short stagger. Use `tabular-nums` so the width stays still. For prices,
   totals and counters.
2. **Text state swap.** A label changes in place ("Save" to "Saved"): the old text leaves a
   few px up with a light blur, the new one arrives from below. About 150 to 200 ms. Reserve
   the width of the longest label.
3. **Text reveal.** Lines of a heading rise about 12px out of a light blur, 40 to 60 ms apart.
   Once, on first view. Not on every section.
4. **Shimmer text.** A light band sweeps across muted text while work is in progress
   ("Generating"). A loading signal only: stop it the moment the work ends, never use it to
   decorate a headline. One colour, lighter and darker. The scan will flag its gradient.

### Buttons, icons and controls

5. **Icon swap.** Two icons share one slot and cross-fade with a small scale and blur (copy to
   check, play to pause). About 200 to 250 ms.
6. **Like button.** The heart fills with a pop and a few particles on like. Unlike is quiet.
   Update at once and roll back if the server refuses.
7. **Checkbox check.** The box fills, then the tick draws itself with `stroke-dashoffset`.
   Under 250 ms. Keep a real `<input type="checkbox">` underneath.
8. **Learn more hover.** The chevron slides and opens into an arrow on hover and on keyboard
   focus. Mirror it in RTL. Write what the link leads to, not "Learn more".
9. **Gooey plus reveal.** A plus button splits into several actions that stretch apart like
   drops, then separate. SVG goo filter (`feGaussianBlur` then `feColorMatrix`) on the shapes
   only, with the icons above the filter so they stay sharp.
10. **Dropdown menu morph.** The trigger itself grows into the menu instead of a separate box
    appearing. Animate size and corner radius, fade the items in late. Focus moves into the
    menu, Escape closes it.

### Feedback

11. **Success check.** The tick draws in with a small fade and settle after a finished action.
    Once, next to what succeeded.
12. **Error state shake.** The field shakes sideways 6 to 8px, two or three times, under
    400 ms. Always with a written message and `aria-invalid`. Shake on submit, not on each key.
13. **Toast open and close.** Rises from the edge with a fade, leaves faster than it came.
    Pause the timer on hover and focus, use `role="status"`, stack new ones in front.
14. **Confetti burst.** One short burst from the button for a rare, real win (order placed,
    course finished). On page load or routine saves it turns into noise.
15. **Input clear with dissolve.** On clear, the typed text drops, blurs and fades while the
    placeholder comes back. The real value clears at once and focus stays in the field.

### Loading

16. **Skeleton loader and reveal.** Placeholder bars in the exact shape of the content, then a
    cross-fade to the real thing with no layout shift. Skip it when loading is under 300 ms.
17. **Organic shimmer (check).** A loading shimmer with a soft, uneven, noise-like flow instead
    of a straight diagonal band. Same limits as shimmer text.

### Cards and groups

18. **3D tilt.** A card leans toward the pointer, about 5 to 8 degrees (past that it feels like a toy), with `perspective` on
    the parent and an optional soft glare. Eases back on leave. For one key card, not a grid.
19. **Avatar group hover.** The hovered avatar lifts about 4px and its neighbours follow less
    and less with distance. Show the person's name too.
20. **Card stack hover.** Stacked cards fan out so each one can be seen. On touch, fan on tap.

## 2. Showpieces

### Product and image

21. **Exploded view.** A product separates into its parts along an axis, usually tied to
    scroll, with a label on each part. Strong for hardware. Use a real 3D model or a rendered
    frame sequence, and keep the parts in true assembly order.
22. **Before and after hero.** Two images in one frame with a draggable divider. Both shots
    need the same angle and crop. Make the handle a real range input so keys work.
23. **Image accordion.** A row of narrow image strips where the active one widens. Stack it
    vertically on phones. Titles must be readable when closed.
24. **Liquid distortion.** The image ripples like fluid around the cursor or during a change
    of slide. WebGL displacement map or a small fluid simulation. Keep it subtle enough that
    the image still reads.
25. **3D parallax.** Layers at different depths shift with scroll or pointer. Small offsets.
    Text does not move against its own background.

### Galleries and layout

26. **Spiral gallery.** Images placed along a spiral, moved by scroll or drag. Also give a
    plain grid or list to reach every item.
27. **Grid collage.** Images of mixed sizes locked to one grid, some spanning cells. Plain CSS
    grid. Plan the empty cells, don't scatter at random.
28. **Record wall (check).** A wall of square covers like vinyl sleeves. Hover slides the
    record out, click opens the project.
29. **Book flip.** Pages turn around a spine in 3D, with shading on the fold. Add buttons, arrow
    keys and swipe. In right-to-left languages the book opens from the right.
30. **Warped grid.** A line or dot grid that bends around the pointer or a shape. Low contrast
    behind content.

### Particles, dots and characters

31. **Particle portrait.** A photo redrawn as thousands of points that scatter near the cursor
    and return. Sample the image at low resolution. Use points, not one element per dot.
32. **Particle morph.** The same points rearrange from one shape to another. Keep the point
    count fixed and blend positions in the shader. Shares its build with 31.
33. **ASCII animation.** An image, video or shape drawn in characters by brightness. Draw it on
    a canvas with a mono font and hide it from screen readers.
34. **Dot matrix reveal.** An image or text appears through a grid of dots that grow until they
    join.
35. **Dither explosion (check).** An image in hard 1-bit dots (Bayer dither) that bursts apart
    or burns away into pixels. Avoid fast full-screen flashing.

### Transitions and buttons

36. **Rift transition (check).** The page splits along a tear and opens to show the next one.
    Under 800 ms, and it must not delay navigation.
37. **Walkthrough zoom (check).** Scroll moves the camera forward through layers or rooms, each
    one a section. Give a way to skip, and never take over the scroll speed.
38. **Floral scramble (check).** Text or an image scrambles through flower or ornament shapes
    before it settles. Short, once.
39. **Venom button.** Black liquid strands reach from the button to the cursor and snap back.
    WebGL. A toy for a portfolio, never the main buy or submit button. On touch it is a plain
    button.

## More to pick from

These names are also fair game for a suggestion, under the same rules. Interactions: card
resize, notification badge, modal open and close, panel reveal, page slide, sliding tabs,
tooltip, accordion, toggle, spinning counter, streaming text, banner stacking, drag to
reorder, magnetic slider (all shown at https://transitions.dev). For showpieces, browse
https://www.originkit.dev, which has several hundred.

## Sources

The names come from three short videos: "20 High Craft Transitions AI Won't Do Unless You
Ask", "10 website effects AI won't add unless you NAME them" and "10 portfolio components that
hit different". Liquid distortion was in two of them and is listed once.

Working versions of many of these are at https://transitions.dev (mostly section 1) and
https://www.originkit.dev (mostly section 2). Read the licence before copying code from either.
