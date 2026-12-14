# Component names: 20 parts and when to use each

Use the right part for the job and call it by its name. These are normal interface parts, so
choosing one needs no permission. Animating one beyond the basics does (see effects.md).
Where an item clashes with SKILL.md, SKILL.md wins.

## Which one?

- A short hint about a control: **tooltip**. A hint with links or buttons in it: **popover**.
- A choice the user must make before going on: **modal dialog**. A task on a phone: **bottom
  sheet**. A side task that keeps the page visible: **drawer**.
- "It worked": **toast**. "It failed and you must act": a message next to the problem.
- Two to five views of the same thing: **segmented control**. On or off, right now: **toggle
  switch**. Agree or select, saved later with a button: a checkbox.
- A long list: **pagination** when people need to find their place again, a "Show more" button
  when they only browse.

## Layers

1. **Bottom sheet.** A panel that slides up from the bottom on phones. For filters, options and
   short tasks. Closes by swipe, by tapping outside and by a visible button. Respect the bottom
   safe area. Flutter: `showModalBottomSheet`.
2. **Drawer.** A panel from the side for navigation, a cart or details. It opens from the start
   or end edge and flips in RTL. Flutter: `Drawer`, `endDrawer`.
3. **Modal dialog.** Blocks the page until answered. Only for decisions and short forms. Use
   `<dialog>` with `showModal()`, which handles focus and Escape. Name the buttons by what they
   do ("Delete order", "Keep it"), not "OK". Never stack two. Flutter: `showDialog`.
4. **Toast notification.** A short message that leaves by itself, 4 to 6 seconds. Never for
   errors that need action. Can carry one button like Undo. Flutter: `SnackBar`.
5. **Popover.** A small box tied to a control, with content people can use. Closes on an outside
   click and Escape. Web: the `popover` attribute.
6. **Tooltip.** One short line naming or explaining a control, on hover and keyboard focus. No
   links inside. Touch has no hover, so nothing essential goes here. Flutter: `Tooltip`.

## Navigation

7. **Mega menu.** A wide menu showing many grouped links at once. Only for large catalogues.
   Opens on click, or on hover with a short delay. Becomes an accordion on phones.
8. **Hamburger menu.** Three lines that open the navigation. For phones. On a desktop with room
   for the links, show the links. Give it a label for screen readers and `aria-expanded`.
9. **Breadcrumbs.** The path to this page: Home / Sensors / Distance. For sites three levels
   deep or more. Every step is a link except the current page. The separator flips in RTL.
10. **Pagination.** Numbered pages for a long list. Keep the page in the URL so Back works, and
    keep the filters when the page changes.
11. **Stepper.** Progress through an ordered process: Address, Payment, Confirm. Numbers are fine
    here because the order is real. Let people go back without losing input. The same word is
    also used for a minus/plus quantity control, so check which one is meant.

## Controls

12. **Segmented control.** Two to five joined options, one active. Switches a view at once. Short
    labels. Use a select or tabs for more. Flutter: `SegmentedButton`.
13. **Toggle switch.** On or off, applied at once, no Save button. The label names the thing, not
    the state. Its round track is a real control, not a decorative pill. Web: a checkbox with
    `role="switch"`. Flutter: `Switch`.
14. **Range slider.** Picks a value, or a span with two thumbs, where a rough value is fine. Show
    the number, and add an input when it has to be exact, like a price. Flutter: `Slider`,
    `RangeSlider`.
15. **Chips.** Small pieces people can tap or remove: active filters, selected tags. Corners about
    4px, not fully round. Only when they do something. Plain facts stay plain text. Flutter:
    `FilterChip`, `InputChip`.

## Content

16. **Accordion.** Sections that open in place. Good for FAQs and specs. Don't hide anything
    people need to decide. Web: `<details>`, with the same `name` so only one stays open.
    Flutter: `ExpansionTile`.
17. **Carousel.** Items in a sideways row, good for photos of one product. No autoplay. Let the
    next item peek in so people know there is more, add buttons and swipe. Never hide key content
    on slide two. Use CSS scroll snap before a library. Flutter: `PageView`.
18. **Badges.** A small count or state on another element: 3 in the cart, "Out of stock". Only when
    it means something. "New" is fine on something that really is new. No badge for the normal state.
19. **Skeleton screen.** Grey shapes in the layout of the content while it loads. Build notes are
    in effects.md, item 16.
20. **Empty state.** What a screen shows with nothing in it yet. Say what will be here and give one
    button to start. First use, no search results and an error are three different messages.

## Source

The names come from a short video, "20 UI Component Names You Should Know". The notes are ours.
