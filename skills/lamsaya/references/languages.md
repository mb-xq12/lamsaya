# Other languages and scripts

Read "Every language", then only the part for the script you are using.

## Every language

- Use a font made for the script, and look at the result. A missing glyph falls back to another font
  without a warning. The Noto family covers almost everything.
- Set the language: `lang` on the page, and on any phrase in another language. It drives hyphenation,
  line breaks, capitals and the right Chinese or Japanese letter shapes.
- Leave room. German and Finnish often run a third longer than English, and short button labels can
  double. Test with the longest language, not only English.
- Translate whole sentences. Don't glue pieces together, word order changes between languages.
- Plurals differ. Arabic has six forms, Polish and Russian have several, Japanese has one. Use
  `Intl.PluralRules` or ICU messages, never "add an s".
- Dates, numbers and prices through `Intl`. Accept the digits people type (٠١٢٣, ۰۱۲۳, ०१२३) and
  normalise on save.
- Capitals and italics don't exist in many scripts. Emphasise with weight, size or colour.
- Letter spacing breaks any script whose letters join.
- Keep one tone through the whole product, formal or casual. Use the language's real words, not English
  words spelled in its letters.
- Part numbers, model names and code stay in Latin letters.
- In the language menu, write each language in its own name (Deutsch, العربية, 日本語), with no flags. The
  switch lands on the same page, not the home page.
- No text baked into images.
- Get a native reader to look before it ships. If nobody has, say so.

## Right to left: Arabic, Persian, Urdu, Hebrew

- `dir="rtl"` on the page. Use logical properties (`margin-inline-start`), or `EdgeInsetsDirectional` in
  Flutter, not left and right.
- Mirror the layout, the order of steps, and arrows that mean back and forward. Don't mirror logos, photos,
  play buttons, clocks, schematics or technical drawings:
  `[dir=rtl] figure svg { direction: ltr }`.
- Numbers, phone numbers and Latin names still run left to right. Wrap them in `<bdi>` so a plus sign or a
  bracket doesn't jump to the wrong side.
- Books and page flips open from the right.

**Arabic, Persian and Urdu** letters join: `letter-spacing: 0` on every style that can reach them, and
`font-variation-settings: normal` on headings that use a variable Latin face. Line height 1.6 to 1.8. Persian
and Urdu have letters some Arabic fonts lack, so check پ چ ژ گ. Urdu readers expect the Nastaliq style, which
needs far more line height, 2 or above.

**Hebrew** letters don't join and have no capitals. Line height about 1.5 to 1.6.

## Chinese, Japanese, Korean

- Use the font for the exact language (Noto Sans SC, TC, JP, KR). The same character is drawn differently in
  each, and `lang` picks the right one.
- These fonts are several MB. Subset them or use the system font.
- Chinese and Japanese have no spaces, so lines can break almost anywhere. Use `line-break: strict` for
  Japanese and break headings at phrases by eye. For Korean use `word-break: keep-all`, so words stay whole.
- Body text a little larger than Latin and never tiny, line height 1.6 to 1.8, about 30 to 40 characters a
  line.
- No fake italics.

## Hindi, Bengali, Tamil and other Indian scripts

- Marks sit above and below the letters. Line height 1.5 or more, and don't clip the top of a heading.
- Never letter space Devanagari or Bengali. It cuts the line that joins the letters.
- Tamil and Malayalam words are long. Check narrow buttons and cards.

## Thai, Lao, Khmer, Burmese

- No spaces between words. With `lang` set, the browser finds the breaks. Don't cut lines by character count.
- Marks stack above and below. Line height 1.6 or more.

## Latin with accents, Greek, Cyrillic

- Check the font really has the letters: ş ğ ı, ł ő, ệ ữ, ж щ, ώ. Many display fonts don't.
- Vietnamese stacks two marks on one letter. Give headings more line height than English.
- Turkish has two letters i. Uppercasing without `lang="tr"` turns i into I instead of İ.
- German compounds overflow narrow columns. Use `hyphens: auto` with `lang="de"`.
- French puts a narrow no-break space before ? ! ; and a no-break space before the colon.

## Print and engraving

- Some tools draw Arabic and Indian scripts unjoined or in the wrong order. Shape the text properly
  (HarfBuzz, or a program that supports the script) and read the final file, not the code.
- Dots and marks are the first thing to vanish when a design gets small. Check each one.

## Check

1. Every language on the smallest screen, with real text, not a pasted sample.
2. Headings, buttons, menus and error messages, where long words break first.
3. Switch language on an inner page, and go back.
