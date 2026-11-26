# Keep or Toss in English, French and Arabic: Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** The generator builds every Keep or Toss page in EN, FR (`/fr/`) and AR (`/ar/`, right to left) with a header language switcher, hreflang, a multilingual sitemap, and guards that keep numbers identical across languages.

**Architecture:** Translations are text-only dicts keyed by slug (`data/i18n/fr*.py`, `data/i18n/ar*.py`); `kot/translate.py` overlays them on the English dataclasses with `dataclasses.replace`, so spans, sources and related slugs always come from English. UI strings live in one catalog (`kot/i18n.py`). `render.py` reads `ctx["lang"]`; `build.py` renders the whole site once per language.

**Tech Stack:** Python 3.12 stdlib, `unittest`; plain ES modules + `node --test`; static CSS.

**Spec:** `docs/superpowers/specs/2026-11-26-multilingual-design.md` (Keep or Toss and Shared sections).

## Global Constraints

- Languages, in order: `("en", "fr", "ar")`. English at site root, French under `fr/`, Arabic under `ar/`; slugs unchanged.
- `<html lang="en">`, `<html lang="fr">`, `<html lang="ar" dir="rtl">`.
- hreflang on every page: `en`, `fr`, `ar` and `x-default` (→ English); canonical = the page's own language URL; `og:locale` `en_US` / `fr_FR` / `ar_AR`.
- Switcher labels exactly `EN`, `FR`, `عربي`; current one is a `<span aria-current="true">`, the others `<a hreflang=… lang=…>`.
- Temperatures: EN `40°F (4°C)` (unchanged); FR `4 °C (40 °F)`; AR `4 °C (40 °F)` wrapped in `<bdi>` in HTML.
- Western digits 0–9 in all languages.
- Spans, places, categories, related slugs, source URLs never appear in translation files.
- English HTML output must not change except for the added hreflang links, `og:locale`, switcher and font-free CSS changes.
- Quality gates (`kot/quality.py`) stay English-only.
- Arabic font: Noto Naskh Arabic woff2, self-hosted in `static/fonts/`, loaded only on `lang="ar"` pages; fallback `"Noto Naskh Arabic", "Segoe UI", Tahoma, "Geeza Pro", sans-serif`.
- No new dependencies. Commit locally per task; never push without the owner's yes.

## Review Focus

- An Arabic or French string that drops, adds or changes a number, `{temp:N}` marker or `%` → the number guard must fail the build (Task 2 test `test_number_mismatch_fails`).
- A list field (`spoiled_signs`, `next_time`, section `bullets`) translated with a different item count → build fails naming slug and field (Task 2 `test_list_length_mismatch_fails`).
- French search for `oeuf` must find `Œufs`, and `pates` must find `Pâtes`; Arabic search for `بيض` must find `البيض` → Task 5 node tests.
- A link inside a `/fr/` page that points to an English page (e.g. related links, menu, breadcrumbs, `?food=` checker links) → `check_site` fails (Task 7 `test_cross_language_link_fails`).
- The English site must stay identical apart from the additions → Task 3 `test_english_body_unchanged` compares a page's `<main>` against a snapshot taken before the change.

---

### Task 1: UI catalog and language-aware formatting (`kot/i18n.py`)

**Files:**
- Create: `kot/i18n.py`
- Test: `tests/test_i18n.py`

**Interfaces:**
- Produces:
  - `LANGS: tuple[str, ...] = ("en", "fr", "ar")`
  - `PREFIX: dict[str, str] = {"en": "", "fr": "fr/", "ar": "ar/"}`
  - `LOCALE = {"en": "en_US", "fr": "fr_FR", "ar": "ar_AR"}`; `SWITCH_LABEL = {"en": "EN", "fr": "FR", "ar": "عربي"}`
  - `dir_of(lang: str) -> str` → `"rtl"` for `ar`, else `"ltr"`
  - `t(lang: str, key: str, **kw) -> str` — catalog lookup with `str.format(**kw)`; `KeyError` if missing.
  - `UI: dict[str, dict[str, str]]` — one dict per language with identical keys.
  - `category_name(lang, cat) -> str`, `place_name(lang, place) -> str` (capitalised, for headings) and `place_word(lang, place) -> str` (in-sentence form).
  - `span_text(s: Span | None, lang: str) -> str`
  - `fmt_temp(f: int, lang: str) -> str`
  - `unit_word(n: float, unit: str, lang: str) -> str` (plural rules)

- [ ] **Step 1: Write failing tests** in `tests/test_i18n.py`:

```python
class I18nTests(unittest.TestCase):
    def test_catalogs_have_same_keys(self):
        self.assertEqual(set(UI["en"]), set(UI["fr"]))
        self.assertEqual(set(UI["en"]), set(UI["ar"]))
    def test_catalog_placeholders_match(self):
        # every {name} placeholder in an English string appears in fr and ar
        for k, v in UI["en"].items():
            want = set(re.findall(r"\{(\w+)\}", v))
            for lang in ("fr", "ar"):
                self.assertEqual(want, set(re.findall(r"\{(\w+)\}", UI[lang][k])), (lang, k))
    def test_temp(self):
        self.assertEqual(fmt_temp(40, "en"), "40°F (4°C)")
        self.assertEqual(fmt_temp(40, "fr"), "4 °C (40 °F)")
        self.assertEqual(fmt_temp(0, "ar"), "-18 °C (0 °F)")
    def test_span_text_en_unchanged(self):
        self.assertEqual(span_text(Span(3, 5, "days"), "en"), "3–5 days")
        self.assertEqual(span_text(Span(0, 1, "weeks"), "en"), "up to 1 week")
        self.assertEqual(span_text(None, "en"), "Not recommended")
    def test_span_text_fr(self):
        self.assertEqual(span_text(Span(3, 5, "days"), "fr"), "3 à 5 jours")
        self.assertEqual(span_text(Span(0, 2, "hours"), "fr"), "jusqu’à 2 heures")
        self.assertEqual(span_text(Span(1, 1, "weeks"), "fr"), "1 semaine")
        self.assertEqual(span_text(Span(6, 6, "months"), "fr"), "6 mois")
        self.assertEqual(span_text(None, "fr"), "Déconseillé")
    def test_span_text_ar_plurals(self):
        self.assertEqual(unit_word(1, "days", "ar"), "يوم")
        self.assertEqual(unit_word(2, "days", "ar"), "يومان")
        self.assertEqual(unit_word(5, "days", "ar"), "أيام")
        self.assertEqual(unit_word(12, "months", "ar"), "شهرًا")
        self.assertEqual(span_text(Span(3, 5, "days"), "ar"), "من 3 إلى 5 أيام")
        self.assertEqual(span_text(Span(0, 2, "hours"), "ar"), "حتى ساعتين")
        self.assertEqual(span_text(None, "ar"), "غير مستحسن")
    def test_dir(self):
        self.assertEqual(dir_of("ar"), "rtl"); self.assertEqual(dir_of("fr"), "ltr")
```

- [ ] **Step 2: Run** `py -3 -m unittest tests.test_i18n -v` → FAIL (`ModuleNotFoundError: kot.i18n`).

- [ ] **Step 3: Implement `kot/i18n.py`.** Arabic plural rule for the unit after a number n: 1 → singular (`يوم`, `أسبوع`, `شهر`, `سنة`, `ساعة`); 2 → dual standing alone (`يومان`, `أسبوعان`, `شهران`, `سنتان`, `ساعتان`; with `حتى`, the form after a preposition: `ساعتين`, `يومين`…); 3–10 → broken plural (`أيام`, `أسابيع`, `أشهر`, `سنوات`, `ساعات`); 11+ → accusative singular (`يومًا`, `أسبوعًا`, `شهرًا`, `سنةً`, `ساعةً`). For n = 1 or 2 the Arabic span drops the digit (`حتى ساعتين`, `أسبوع واحد`), as written Arabic does. Ranges use the plural form of the max: `من 3 إلى 5 أيام`. French: `jusqu’à N unit`, `N à M unit`; units `heure(s) jour(s) semaine(s) mois an(s)`, singular when max == 1. Move every English UI string from `render.py` and `config.DISCLAIMER`/`CATEGORIES` into `UI["en"]` under stable keys (e.g. `q_bad`, `q_store`, `q_mistake`, `q_freeze`, `check_a_food`, `menu`, `verdict_toss`, `disclaimer`, `about_body_html`, `cat_dairy`…). Write the French and Arabic values carefully at the same reading level and following the glossary in Task 8. `config.CATEGORIES` and `config.DISCLAIMER` stay as English aliases so existing imports keep working.

- [ ] **Step 4: Run** `py -3 -m unittest tests.test_i18n -v` → PASS.

- [ ] **Step 5: Commit** `git add kot/i18n.py tests/test_i18n.py && git commit -m "Add the EN/FR/AR UI catalog and language-aware time and temperature text"`

### Task 2: Translation overlay and guards (`kot/translate.py`)

**Files:**
- Create: `kot/translate.py`, `data/i18n/__init__.py` (exports `TRANSLATIONS = {"fr": {...}, "ar": {...}}`, empty dicts for now)
- Test: `tests/test_translate.py`

**Interfaces:**
- Consumes: dataclasses from `kot.schema`.
- Produces:
  - `TEXT_FIELDS: dict[type, tuple[str, ...]]`: Food → `name, question, why, spoiled_signs, how_to_store, common_mistake, freezing, description`, plus `notes` (dict place → note); LeftOut → `question, verdict_line, risk, next_time, description`; Guide → `title, description, answer, sections` (list of `{"heading", "paragraphs", "bullets"}`); QuickFood → `name`, `notes`.
  - Translation entry shape: `tr[slug] = {field: value, ...}`, same Python types as English (str, list[str], dict for notes and sections).
  - `number_tokens(text: str) -> collections.Counter` — counts `{temp:N}` markers, digit runs (`\d+(?:[.,]\d+)?`), `%` signs and `http…` URLs.
  - `localize(items: list, tr: dict, lang: str) -> list` — returns new dataclass instances via `dataclasses.replace`; raises `ValueError(f"{lang}/{slug}: missing {field}")`, `ValueError(f"{lang}/{slug}.{field}: {n} items, English has {m}")`, `ValueError(f"{lang}/{slug}.{field}: numbers differ: {en} vs {xx}")`.
  - `localize_all(foods, leftout, guides, quick, lang) -> tuple[list, list, list, list]` — identity for `"en"`; else uses `data.i18n.TRANSLATIONS[lang]`.

- [ ] **Step 1: Write failing tests** (use `make_food`, `make_leftout`, `make_guide` helpers from existing tests):

```python
def test_localize_replaces_text_keeps_numbers(self):
    f = make_food(storage={"fridge": Span(3, 4, "days", "Keep at {temp:40}.")})
    tr = {f.slug: full_fr_entry(f)}   # helper that fills every field, notes {"fridge": "À {temp:40}."}
    out = localize([f], tr, "fr")[0]
    self.assertEqual(out.question, tr[f.slug]["question"])
    self.assertEqual(out.storage["fridge"].max, 4)
    self.assertEqual(out.storage["fridge"].note, "À {temp:40}.")
    self.assertEqual(out.sources, f.sources)
def test_missing_field_fails(self): ...      # delete "why" → ValueError containing "fr/cooked-rice: missing why"
def test_missing_slug_fails(self): ...       # empty tr → ValueError containing "missing"
def test_list_length_mismatch_fails(self): ...  # spoiled_signs one short → ValueError containing "items"
def test_number_mismatch_fails(self):        # "2 hours" translated as "3 heures" → ValueError containing "numbers differ"
def test_temp_marker_must_survive(self):     # "{temp:40}" replaced by "4 °C" → ValueError
def test_english_is_identity(self): ...      # localize_all(..., "en") returns the same objects
def test_unknown_slug_in_translation_fails(self): ...  # extra slug in tr → ValueError "unknown slug"
```

- [ ] **Step 2: Run** `py -3 -m unittest tests.test_translate -v` → FAIL (import error).
- [ ] **Step 3: Implement** `kot/translate.py` and the empty `data/i18n/__init__.py`. Number check compares `number_tokens(en) == number_tokens(xx)` per string, per list item, per note, per section paragraph/bullet.
- [ ] **Step 4: Run** the same command → PASS.
- [ ] **Step 5: Commit** `git commit -m "Overlay text-only translations on English data, with number and completeness guards"`

### Task 3: Language-aware rendering (`kot/render.py`)

**Files:**
- Modify: `kot/render.py` (all render functions and `shell`, `_menu`, `_side`, `url_for` callers)
- Test: `tests/test_render.py` (add `I18nRenderTests`), `tests/fixtures/en_main_snapshot.html` (new)

**Interfaces:**
- Consumes: Task 1 (`t`, `span_text`, `fmt_temp`, `PREFIX`, `dir_of`, `LOCALE`, `SWITCH_LABEL`, `category_name`, `place_name`, `place_word`).
- Produces:
  - `make_ctx(..., lang: str = "en")` stores `ctx["lang"]`.
  - `site_path(lang: str, path: str) -> str` = `PREFIX[lang] + path`.
  - All `render_*` keep their signatures; they read `ctx["lang"]`. Pages are keyed by the **unprefixed** path everywhere inside render; `shell` prefixes when building URLs, so `rel()` works within one language tree.
  - `expand(text, lang="en")`, `expand_plain(text, lang="en")` take `lang`; in Arabic HTML the temperature is wrapped as `<bdi>4 °C (40 °F)</bdi>`.
  - `switcher(path: str, lang: str, L) -> str` — `<nav class="lang-switch" aria-label="{t(lang,'language')}">` with the three entries; links go to `rel(site_path(lang, path), site_path(other, path))`.

- [ ] **Step 1: Snapshot first.** Before editing, write `tests/fixtures/en_main_snapshot.html` = the `<main>…</main>` of `render_food(RICE, ctx)` from the current code (one-off script in the test file's docstring explains how to regenerate).
- [ ] **Step 2: Write failing tests:**

```python
def test_english_body_unchanged(self):
    html = render_food(RICE, make_ctx([RICE], [], []))
    self.assertEqual(main_of(html), SNAPSHOT)
def test_html_lang_and_dir(self):
    self.assertIn('<html lang="ar" dir="rtl">', render_food(AR_RICE, ar_ctx))
    self.assertIn('<html lang="fr">', render_food(FR_RICE, fr_ctx))
def test_hreflang_and_canonical(self):
    html = render_food(FR_RICE, fr_ctx)
    for lang, pre in [("en", ""), ("fr", "fr/"), ("ar", "ar/"), ("x-default", "")]:
        self.assertIn(f'<link rel="alternate" hreflang="{lang}" href="{config.BASE_URL}{pre}food/cooked-rice/">', html)
    self.assertIn(f'<link rel="canonical" href="{config.BASE_URL}fr/food/cooked-rice/">', html)
    self.assertIn('<meta property="og:locale" content="fr_FR">', html)
def test_switcher_links_to_twins(self):
    html = render_food(FR_RICE, fr_ctx)   # page at fr/food/cooked-rice/
    self.assertIn('<a href="../../../food/cooked-rice/" hreflang="en" lang="en">EN</a>', html)
    self.assertIn('<span aria-current="true">FR</span>', html)
    self.assertIn('<a href="../../../ar/food/cooked-rice/" hreflang="ar" lang="ar">عربي</a>', html)
def test_french_page_has_no_english_ui(self):
    html = render_food(FR_RICE, fr_ctx)
    for s in ["How can you tell", "Check my", "Related", "Sources</h2>", "When in doubt"]:
        self.assertNotIn(s, html)
def test_arabic_temp_is_isolated(self):
    self.assertIn("<bdi>4 °C (40 °F)</bdi>", render_food(AR_RICE, ar_ctx))
def test_arabic_font_only_on_arabic(self):
    self.assertIn("lang-ar.css", render_food(AR_RICE, ar_ctx))
    self.assertNotIn("lang-ar.css", render_food(RICE, en_ctx))
```

- [ ] **Step 3: Run** `py -3 -m unittest tests.test_render -v` → new tests FAIL, old pass.
- [ ] **Step 4: Implement.** Replace every literal English UI string in `render.py` with `t(lang, key)`; FAQ JSON-LD and breadcrumbs use translated strings; arrows `→`/`›` come from catalog keys (`arrow`, `crumb_sep`) so Arabic gets `←`/`‹`. Arabic pages add `<link rel="stylesheet" href="…static/lang-ar.css">`. The 404 page stays English-only at `404.html` but gains links to `fr/` and `ar/` home pages.
- [ ] **Step 5: Run** `py -3 -m unittest discover -s tests -v` → all PASS.
- [ ] **Step 6: Commit** `git commit -m "Render every page in the page's language with hreflang, switcher and RTL markup"`

### Task 4: Build all languages, sitemap alternates, per-language checker data

**Files:**
- Modify: `kot/build.py`
- Test: `tests/test_build.py` (add cases; give the test data a FR/AR translation via a fixture module `tests/fixtures/tr_small.py`)

**Interfaces:**
- Consumes: Task 2 `localize_all`, Task 3 `make_ctx(lang=…)`.
- Produces: `build(out_dir, foods=None, leftout=None, guides=None, quick=None, translations=None) -> list[str]` returning **prefixed** paths for all languages; `translations=None` means `data.i18n.TRANSLATIONS`. `checker_data(foods, quick, lang="en")`.

- [ ] **Step 1: Write failing tests:**

```python
def test_every_page_in_three_languages(self):
    for p in ["", "food/cooked-rice/", "category/eggs/", "about/"]:
        for pre in ["", "fr/", "ar/"]:
            self.assertTrue((self.out / pre / p / "index.html").is_file(), pre + p)
def test_sitemap_has_alternates(self):
    sm = (self.out / "sitemap.xml").read_text(encoding="utf-8")
    self.assertIn('xmlns:xhtml="http://www.w3.org/1999/xhtml"', sm)
    self.assertIn(f'<loc>{config.BASE_URL}ar/food/eggs/</loc>', sm)
    self.assertIn(f'<xhtml:link rel="alternate" hreflang="fr" href="{config.BASE_URL}fr/food/eggs/"/>', sm)
def test_checker_json_per_language_same_numbers(self):
    en = json.loads((self.out / "checker.json").read_text(encoding="utf-8"))
    ar = json.loads((self.out / "ar/checker.json").read_text(encoding="utf-8"))
    self.assertEqual([d["places"]["fridge"]["maxHours"] if d["places"].get("fridge") else None for d in en],
                     [d["places"]["fridge"]["maxHours"] if d["places"].get("fridge") else None for d in ar])
    self.assertNotEqual(en[0]["name"], ar[0]["name"])
def test_missing_translation_fails_build(self):
    with self.assertRaises(ValueError): build(self.out2, [RICE, EGGS], [], [], [], translations={"fr": {}, "ar": {}})
```

- [ ] **Step 2: Run** `py -3 -m unittest tests.test_build -v` → FAIL.
- [ ] **Step 3: Implement.** Loop `for lang in LANGS`: localize, `make_ctx(..., lang=lang)`, render, write under `PREFIX[lang]`. Checker data is sorted by **English** name so slugs line up across languages; `checker.json` order unchanged for English. Source label in checker data comes from the catalog (`checker_source_page`).
- [ ] **Step 4: Run** full suite → PASS.
- [ ] **Step 5: Commit** `git commit -m "Build the site in English, French and Arabic with a multilingual sitemap"`

### Task 5: Checker script in three languages (`static/checker.js`)

**Files:**
- Modify: `static/checker.js`, `kot/render.py` (`render_home` emits the strings block)
- Test: `tests/js/checker.test.mjs`

**Interfaces:**
- Produces:
  - `render_home` writes `<script type="application/json" id="checker-i18n">{…}</script>` with keys used by the script (`pick_age`, `not_rec`, `frozen_safe`, `frozen_quality`, `counter_eat_now`, `out_too_long`, `fine`, `end_of_time`, `too_long`, `choose_food`, `where_kept`, `when_opened`, `everything_about`, `source`, `results`, `top_40`, `no_match`, `units` (per-unit singular/plural forms and the Arabic plural rules), `places`, `range`, `up_to`).
  - `export function setStrings(s)`, `export function fold(text)` (lowercase, strip Latin accents, `œ`→`oe`, `æ`→`ae`, Arabic: strip tashkeel `ً-ْ`, `أإآ`→`ا`, `ة`→`ه`, `ى`→`ي`, leading `ال` dropped per word for matching).
  - `matchItems` and `matchFoods` split words on `/[^\p{L}\p{N}]+/u` after `fold`.
  - `spanText(s)` uses the loaded strings; defaults to English when `setStrings` was never called (so the existing tests keep passing).

- [ ] **Step 1: Write failing node tests:**

```js
test("french accents fold", () => { assert.deepEqual(matchFoods(["Œufs", "Pâtes"], "oeuf", 5), ["Œufs"]); assert.deepEqual(matchFoods(["Pâtes"], "pates", 5), ["Pâtes"]); });
test("arabic article and hamza fold", () => { assert.deepEqual(matchFoods(["البيض", "الأرز المطبوخ"], "بيض", 5), ["البيض"]); assert.deepEqual(matchFoods(["الأرز المطبوخ"], "ارز", 5), ["الأرز المطبوخ"]); });
test("french verdict text", () => { setStrings(FR); assert.match(verdict(RICE, "fridge", 200).reason, /Jetez-le/); });
test("arabic span plural", () => { setStrings(AR); assert.equal(spanText({ min: 3, max: 5, unit: "days" }), "من 3 إلى 5 أيام"); });
test("english default unchanged", () => { setStrings(null); assert.equal(spanText({ min: 3, max: 5, unit: "days" }), "3–5 days"); });
```

(`FR`/`AR` fixtures: a JSON file `tests/js/strings.fr.json`/`.ar.json` written by a small test helper that dumps the catalog block, so JS and Python use one source of truth; a Python test `test_checker_strings_dumped` asserts the files match the catalog.)

- [ ] **Step 2: Run** `node --test tests/js/` → new tests FAIL.
- [ ] **Step 3: Implement.** DOM wiring reads `#checker-i18n` at startup and calls `setStrings`. Arabic span text must match Task 1's Python `span_text` exactly (same plural table, shipped in the strings block).
- [ ] **Step 4: Run** `node --test tests/js/` and `py -3 -m unittest discover -s tests` → PASS.
- [ ] **Step 5: Commit** `git commit -m "Checker speaks French and Arabic; search folds accents and Arabic letter forms"`

### Task 6: RTL styles, switcher style, Arabic font

**Files:**
- Modify: `static/site.css` (13 physical left/right rules → logical properties; `.lang-switch` styles)
- Create: `static/lang-ar.css` (`@font-face` Noto Naskh Arabic 400/700, `:lang(ar)` font stack, `font-size: 1.06em; line-height: 1.75`), `static/fonts/NotoNaskhArabic-Regular.woff2`, `static/fonts/NotoNaskhArabic-Bold.woff2`, `static/fonts/OFL.txt`
- Test: `tests/test_build.py::test_fonts_copied` (font files and OFL copied into `_site/static/fonts/`)

- [ ] **Step 1: Download fonts** (owner approved 2026-11-26) from the official `notofonts/arabic` GitHub release or Google Fonts' `google/fonts` repo (`ofl/notonaskharabic`), into a new empty folder in the scratchpad; check the file signatures (`wOF2`) before copying into `static/fonts/`. Include `OFL.txt`.
- [ ] **Step 2: Write failing test** `test_fonts_copied` → run → FAIL.
- [ ] **Step 3: Implement CSS.** Replace `left/right` with `inset-inline-start/end`, `margin-inline-*`, `padding-inline-*`, `text-align: start/end`, `border-inline-*`. `.lang-switch`: inline row in the header between the CTA and the menu, ≥ 44 px tap targets, current language bold, never hidden on phones. Arabic-only rule: icons that point (arrows in buttons) flip with `[dir="rtl"] .flip { transform: scaleX(-1) }`.
- [ ] **Step 4: Run** full Python suite → PASS. Visual check is Task 10.
- [ ] **Step 5: Commit** `git commit -m "Mirror the layout for Arabic, style the language switcher, self-host Noto Naskh Arabic"`

### Task 7: Multilingual checks in `scripts/check_site.py`

**Files:**
- Modify: `scripts/check_site.py`
- Test: `tests/test_check_site.py`

**Interfaces:**
- Produces: `check_languages(site: Path) -> list[str]` called from `check()`.

- [ ] **Step 1: Write failing tests** (build a tiny fake site in a temp dir):

```python
def test_missing_twin_fails(self): ...           # fr/food/x/ missing → "missing fr twin: food/x/"
def test_bad_hreflang_target_fails(self): ...    # hreflang href to a page that does not exist → error
def test_wrong_dir_fails(self): ...              # ar page without dir="rtl" → error
def test_cross_language_link_fails(self): ...    # fr page linking to ../../food/x/ (English) → "fr/…: links to another language"
def test_switcher_links_allowed(self): ...       # links inside nav.lang-switch are not flagged
def test_assets_allowed(self): ...               # ../../static/site.css from fr page is fine
```

- [ ] **Step 2: Run** `py -3 -m unittest tests.test_check_site -v` → FAIL.
- [ ] **Step 3: Implement.** Language of a page = first path segment if `fr`/`ar`, else `en`. Exempt: `static/`, `checker.json` of the same language, external URLs, `#` anchors, `nav.lang-switch` links, `404.html`.
- [ ] **Step 4: Run** → PASS.
- [ ] **Step 5: Commit** `git commit -m "Check twins, hreflang, direction and same-language links"`

### Task 8: French translations

**Files:**
- Create: `data/i18n/glossary.md`, `data/i18n/fr_foods.py` (21 foods), `data/i18n/fr_pages.py` (3 left-out, 2 guides), `data/i18n/fr_quick.py` (417 quick-food names + notes)
- Modify: `data/i18n/__init__.py`

- [ ] **Step 1: Glossary first.** Fixed terms in three columns (EN / FR / AR) for: keep, toss, use it today, fridge, freezer, pantry, counter, best quality, after opening, leftovers, best before, use by, germs, spoil, thaw, the "When in doubt, throw it out" line, USDA/FDA/FSIS (kept as acronyms, with a first-use gloss in about/sources).
- [ ] **Step 2: Translate** every text field. Rules: plain French (vous form), same sentence count roughly, keep every qualifier and number, `{temp:N}` markers unchanged, US context kept honest ("Les œufs vendus aux États-Unis sont lavés…"). Quick-food names in natural French grocery terms; brand-like items keep their usual French name.
- [ ] **Step 3: Run** `py -3 -m kot.build _site` with only FR filled (AR temporarily skipped via `LANGS` override in a local run) → completeness and number guards pass with zero errors.
- [ ] **Step 4: Self-review pass**: read every French food page in the built site against English, side by side; fix any softened or strengthened safety wording.
- [ ] **Step 5: Commit** `git commit -m "French translations of every Keep or Toss page"`

### Task 9: Arabic translations

**Files:**
- Create: `data/i18n/ar_foods.py`, `data/i18n/ar_pages.py`, `data/i18n/ar_quick.py`
- Modify: `data/i18n/__init__.py`

- [ ] **Step 1: Translate** every text field into plain Modern Standard Arabic (direct address, short sentences), using the glossary. Western digits. Units in prose follow the same plural rules as `unit_word` (e.g. "بعد ساعتين", "لمدة 3 أيام"). Names of foods as used on Moroccan shelves where an MSA word is stiff (with the MSA word in the search key).
- [ ] **Step 2: Run** `py -3 -m kot.build _site` → all three languages build, guards pass.
- [ ] **Step 3: Self-review pass** side by side with English, same as Task 8 Step 4.
- [ ] **Step 4: Commit** `git commit -m "Arabic translations of every Keep or Toss page"`

### Task 10: Full verification and preview

- [ ] **Step 1:** `py -3 -m unittest discover -s tests -v` → all pass. `node --test tests/js/` → all pass.
- [ ] **Step 2:** `py -3 -m kot.build _site` → "Built N pages" with N = 3 × the English count. `py -3 scripts/check_site.py _site` → no errors.
- [ ] **Step 3:** Serve `_site` locally (`.claude/launch.json` entry `kot-site`: `py -3 -m http.server 8765 -d _site`), open it in the browser pane and check: EN home unchanged; switcher on home, a food page, a left-out page, a guide, a category hub; FR checker gives French verdicts; AR pages mirror (menu, side column, breadcrumbs, verdict boxes), Arabic font loads, temperatures read correctly; phone width (375 px) in all three; no console errors.
- [ ] **Step 4:** Screenshots of EN/FR/AR food page and AR phone view for the owner. Update `README.md` (how to add a translation) and `LOG.md` (dated entry).
- [ ] **Step 5: Commit** `git commit -m "Document translations; log the multilingual release"`. Ask the owner before `git push`.
