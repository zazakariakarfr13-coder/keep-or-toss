# Keep or Toss

Answer-first food storage guide. Static site generated from `data/` by `kot/`.

- Test: `py -3 -m unittest discover -s tests -v` and `node --test tests/js/`
- Build: `py -3 -m kot.build _site`
- Check: `py -3 scripts/check_site.py _site`

Design: `docs/superpowers/specs/2026-11-20-keep-or-toss-design.md`.

## Languages (English, French, Arabic)

Every page is built three times: English at the root, French under `fr/`, Arabic under `ar/` (right to left).
Design: `docs/superpowers/specs/2026-11-26-multilingual-design.md`.

- Interface words (menu, buttons, headings, checker): `kot/i18n.py` (`UI` and `CHECKER`).
- Page text: `data/i18n/fr/*.py` and `data/i18n/ar/*.py`, keyed by slug. Text only: times, places and sources
  always come from the English data. Fixed terms: `data/i18n/glossary.md`.
- Adding or editing an English food? Add the same slug to both languages, then run
  `py -3 scripts/check_translations.py`. The build stops if a translation is missing, has a different number
  of list items, or changes any number, `{temp:N}`/`{inch:N}` marker, `%` or link.
- After changing checker words in `kot/i18n.py`, refresh the JS test copies: `py -3 -m kot.i18n dump tests/js`.
