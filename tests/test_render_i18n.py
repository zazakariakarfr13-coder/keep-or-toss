import re
import unittest
from pathlib import Path

from kot import config
from kot.render import make_ctx, render_food, render_guide, render_home, render_hub, render_leftout, render_static
from kot.translate import localize
from tests.test_render import CTX, FOOD, GUIDE, KETCHUP, LO

SNAPSHOT = (Path(__file__).parent / "fixtures" / "en_main_snapshot.html").read_text(encoding="utf-8")


def _food_tr(lang):
    word = {"fr": "Riz cuit", "ar": "الأرز المطبوخ"}[lang]
    return {"name": word, "question": f"{word} ?", "why": f"{word}.", "spoiled_signs": [f"{word} 1."[:-3] + "."],
            "how_to_store": [f"{word}."], "common_mistake": f"{word}.", "freezing": f"{word}.",
            "description": f"{word}.", "notes": {"fridge": f"{word} {{temp:40}}."}}


def _ctx(lang):
    foods = localize([FOOD], {FOOD.slug: _food_tr(lang)}, lang)
    los = localize([LO], {LO.slug: {"question": "Q", "verdict_line": "V.", "risk": "R.",
                                    "next_time": ["N 2."], "description": "D."}}, lang)
    gs = localize([GUIDE], {GUIDE.slug: {"title": "T", "description": "D.", "answer": "A.",
                                         "sections": [{"heading": "H", "paragraphs": ["P."], "bullets": []}]}}, lang)
    qs = localize([KETCHUP], {"ketchup": {"name": "Ketchup", "notes": {"fridge": "N."}}}, lang)
    return make_ctx(foods, los, gs, quick=qs, lang=lang), foods[0]


FR_CTX, FR_FOOD = _ctx("fr")
AR_CTX, AR_FOOD = _ctx("ar")


def main_of(html):
    return re.search(r"<main>.*</main>", html, re.S).group(0)


class I18nRenderTests(unittest.TestCase):
    def test_english_body_unchanged(self):
        self.assertEqual(main_of(render_food(FOOD, CTX)), SNAPSHOT)

    def test_html_lang_and_dir(self):
        self.assertIn('<html lang="ar" dir="rtl">', render_food(AR_FOOD, AR_CTX))
        self.assertIn('<html lang="fr">', render_food(FR_FOOD, FR_CTX))
        self.assertIn('<html lang="en">', render_food(FOOD, CTX))

    def test_hreflang_and_canonical(self):
        html = render_food(FR_FOOD, FR_CTX)
        for lang, pre in [("en", ""), ("fr", "fr/"), ("ar", "ar/"), ("x-default", "")]:
            self.assertIn(f'<link rel="alternate" hreflang="{lang}" href="{config.BASE_URL}{pre}food/cooked-rice/">', html)
        self.assertIn(f'<link rel="canonical" href="{config.BASE_URL}fr/food/cooked-rice/">', html)
        self.assertIn('<meta property="og:locale" content="fr_FR">', html)
        self.assertIn(f'<meta property="og:url" content="{config.BASE_URL}fr/food/cooked-rice/">', html)

    def test_english_has_hreflang_too(self):
        html = render_food(FOOD, CTX)
        self.assertIn(f'<link rel="alternate" hreflang="ar" href="{config.BASE_URL}ar/food/cooked-rice/">', html)
        self.assertIn(f'<link rel="canonical" href="{config.BASE_URL}food/cooked-rice/">', html)

    def test_switcher_links_to_twins(self):
        html = render_food(FR_FOOD, FR_CTX)
        self.assertIn('<a href="../../../food/cooked-rice/" hreflang="en" lang="en">EN</a>', html)
        self.assertIn('<span aria-current="true">FR</span>', html)
        self.assertIn('<a href="../../../ar/food/cooked-rice/" hreflang="ar" lang="ar">عربي</a>', html)
        en = render_food(FOOD, CTX)
        self.assertIn('<a href="../../fr/food/cooked-rice/" hreflang="fr" lang="fr">FR</a>', en)

    def test_home_switcher(self):
        self.assertIn('<a href="fr/" hreflang="fr" lang="fr">FR</a>', render_home(CTX))
        self.assertIn('<a href="../" hreflang="en" lang="en">EN</a>', render_home(FR_CTX))

    def test_french_pages_have_no_english_ui(self):
        pages = [render_food(FR_FOOD, FR_CTX), render_leftout(FR_CTX["leftout_by_slug"][LO.slug], FR_CTX),
                 render_guide(FR_CTX["guides_by_slug"][GUIDE.slug], FR_CTX), render_home(FR_CTX),
                 render_hub("leftovers", [FR_FOOD], FR_CTX), render_static("about", FR_CTX)]
        for html in pages:
            for s in ["How can you tell", "Check my", ">Related<", "aria-label=\"Breadcrumb\"", "When in doubt", "Check a food",
                      "Fridge", "On this page", "Why is it risky", "Food guide", ">Home<", "Leftovers &amp;"]:
                self.assertNotIn(s, html, s)

    def test_internal_links_stay_in_language(self):
        # outside the switcher, a French food page never climbs out of fr/ except to static/
        html = re.sub(r'<nav class="lang-switch".*?</nav>', "", render_food(FR_FOOD, FR_CTX), flags=re.S)
        for href in re.findall(r'href="([^"]+)"', html):
            if href.startswith("../../../"):
                self.assertTrue(href.startswith("../../../static/"), href)

    def test_arabic_temp_is_isolated(self):
        self.assertIn("<bdi>4 °C (40 °F)</bdi>", render_food(AR_FOOD, AR_CTX))
        self.assertIn("4 °C (40 °F)", render_food(FR_FOOD, FR_CTX))

    def test_arabic_style_only_on_arabic(self):
        self.assertIn("static/lang-ar.css", render_food(AR_FOOD, AR_CTX))
        self.assertNotIn("lang-ar.css", render_food(FOOD, CTX))
        self.assertNotIn("lang-ar.css", render_food(FR_FOOD, FR_CTX))

    def test_arabic_arrow(self):
        html = render_food(AR_FOOD, AR_CTX)
        self.assertIn("افحص: الأرز المطبوخ ←", html)

    def test_french_spacing(self):
        self.assertIn("Riz cuit ?", render_food(FR_FOOD, FR_CTX))

    def test_home_checker_link_and_script_paths(self):
        html = render_home(FR_CTX)
        self.assertIn('src="../static/checker.js"', html)
        self.assertIn('href="food/cooked-rice/"', html)


if __name__ == "__main__":
    unittest.main()


class CheckerHomeTests(unittest.TestCase):
    def test_home_carries_checker_strings(self):
        import json
        html = render_home(AR_CTX)
        block = re.search(r'<script type="application/json" id="checker-i18n">(.*?)</script>', html, re.S).group(1)
        self.assertEqual(json.loads(block)["word_toss"], "✕ تخلّص منه")
        self.assertIn('data-checker data-src="checker.json"', html)

    def test_english_home_has_no_strings_block(self):
        self.assertNotIn("checker-i18n", render_home(CTX))


class InchTests(unittest.TestCase):
    def test_inch_marker(self):
        from kot.render import expand
        self.assertEqual(expand("cut off at least {inch:1} around", "en"), "cut off at least 1 inch around")
        self.assertEqual(expand("au moins {inch:1} autour", "fr"), "au moins 2,5 cm autour")
        self.assertEqual(expand("{inch:1} على الأقل", "ar"), "<bdi>2.5 سم</bdi> على الأقل")


class PlainArabicTempTests(unittest.TestCase):
    def test_plain_arabic_temp_is_isolated(self):
        from kot.render import expand_plain
        self.assertEqual(expand_plain("على {temp:40} أو أبرد", "ar"), "على ⁦4 °C (40 °F)⁩ أو أبرد")
        self.assertEqual(expand_plain("Keep at {temp:40}.", "en"), "Keep at 40°F (4°C).")


class FaqMarkerTests(unittest.TestCase):
    def test_faq_expands_inch_marker(self):
        from tests.test_schema import make_food
        f = make_food(common_mistake="Cut off at least {inch:1} around it.")
        html = render_food(f, make_ctx([f], [], []))
        self.assertNotIn("{inch", html)
        self.assertIn("Cut off at least 1 inch around it.", html.split("</head>")[0])
