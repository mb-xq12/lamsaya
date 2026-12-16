# App screens

For phone and desktop apps. Flutter names are given because they are handy, the rules hold anywhere.

- Follow the platform. Back gesture, system fonts scaling, share sheet and permission prompts behave the
  way people already know.
- One job per screen, one main action, within reach of the thumb.
- Put colours, type sizes, spacing and corners in the theme (`ThemeData`), not in each widget.
- Keep content out of the notch and the home bar: `SafeArea`.
- The keyboard must not cover the field being typed in or the button that submits it.
- Tap areas at least 48x48 dp, even around a small icon.
- Show state at once when a control is tapped, then confirm it with the device or server. If it fails,
  roll back and say why.
- Offline is a normal state, not an error page. Show the last known data and say how old it is.
- Ask before anything that can't be undone. For the rest, act and offer Undo.
- Words in the app match the words on the product, the box and the website.
- Before designing a flow (onboarding, paywall, checkout, sign up), look at how two or three top apps do the
  same flow, when there is a browser: screensdesign.com records whole flows. Take the steps and their order,
  not the look.

## Check

1. On a real phone, not only an emulator. On a small one too.
2. With the system text size turned up. Nothing cut off.
3. In every language the app has, and in RTL if one of them needs it.
4. Light and dark, if both exist.
5. Every screen when empty, loading, failed and offline.
6. Numbers that update don't jump: `FontFeature.tabularFigures()`.
7. With animations turned off: `MediaQuery.disableAnimations`.
