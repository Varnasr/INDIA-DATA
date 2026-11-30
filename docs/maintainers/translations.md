# Translations

The site can be read in English, Hindi, Urdu, Telugu, Tamil and Bengali. English is written in the page sources and the scripts. The five other languages are kept in `i18n/<lang>.json`, one file per language (`hi`, `ur`, `te`, `ta`, `bn`). The translations are made by machine, and where they differ from the English, the English page is correct.

## How a string is keyed

Two kinds of string are translated.

- Fixed text in the markup. Its key is the element's inner HTML as a browser serialises it. `scripts/i18n_collect.mjs` reads these keys from a browser into `i18n/catalogue.json`. It needs playwright-core and a Chromium (set `PLAYWRIGHT_CORE` and `CHROME` if they are not found), and it serves the repository itself.
- Sentences built by scripts, written as `L('template {x}', {x: ...})`. The key is the first argument, which must be a string literal so the checks can find it.

Constituency and district pages, embedded charts and pages marked as English only are not translated. Text marked `data-no-i18n` is left in its language.

## How pages load translations

Pages never load a whole language file. `scripts/build_i18n.py` splits each into pieces under `assets/i18n/<lang>/`.

- `core.js`, on every page, with the strings in the scripts every page loads and the strings a third or more of the page groups use.
- One file per shared script with sentences of its own, on the pages that load that script.
- One file for the page's group, with everything else the pages in that group show or build.

`stamp.py` stamps each piece, and the loader in `assets/i18n.js` asks only for stamped pieces.

## Adding or changing a translation

1. If page text or a script's sentences changed, run `node scripts/i18n_collect.mjs` to update `i18n/catalogue.json`.
2. Add or correct the translation of each new key in all five `i18n/<lang>.json` files.
3. Run the build in this order.

```bash
python3 scripts/build_site.py
python3 scripts/build_i18n.py
python3 scripts/stamp.py
python3 scripts/check_i18n.py
```

`check_i18n.py` fails on a missing or empty translation, a placeholder dropped or invented, an HTML tag or link dropped or changed, a key the catalogue no longer has, an em dash in any language, a call to `L()` with anything but a string literal, stale pieces, and any string a built page shows that is in none of the files the page loads.

## Native review

`scripts/i18n_workbook.py` writes a workbook with every string and its five translations side by side, one sheet per language, with the pages each string appears on and an empty column for a reviewer's correction.

```bash
python3 scripts/i18n_workbook.py out.xlsx            # every language
python3 scripts/i18n_workbook.py out.xlsx --lang hi  # one reviewer's copy
```

A reviewer's corrections are read back into `i18n/<lang>.json` key by key, and then `build_i18n.py` is run.

## Figures in every language

A translation keeps every figure, placeholder and link of the English. Quotations and the notes written beside a figure stay in the language they were written in.
