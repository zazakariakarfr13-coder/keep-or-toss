import json
import tempfile
import unittest
from pathlib import Path

from kot import config
from kot.build import build
from kot.schema import QuickFood, Span
from tests.test_render import make_guide
from tests.test_schema import make_food, make_leftout
from tests.fixtures.tr_small import mirror

RICE = make_food(storage={"fridge": Span(3, 4, "days", "Don't skip {temp:40}."), "freezer": Span(1, 2, "months"), "counter": None})
EGGS = make_food(slug="eggs", name="Eggs", category="eggs", question="How long do eggs last?",
                 storage={"fridge": Span(3, 5, "weeks")})


class BuildTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.out = Path(self.tmp.name) / "_site"
        self.quick = [QuickFood("ketchup", "Ketchup", "condiments", {"fridge": Span(6, 6, "months")}, "USDA FoodKeeper")]
        args = ([RICE, EGGS], [make_leftout()], [make_guide()], self.quick)
        self.paths = build(self.out, *args, translations=mirror(*args))

    def tearDown(self):
        self.tmp.cleanup()

    def test_build_writes_pages(self):
        for p in ["", "food/cooked-rice/", "food/eggs/", "left-out/rice-left-out-overnight/",
                  "guides/best-before-vs-use-by/", "category/leftovers/", "category/eggs/",
                  "about/", "sources/", "privacy/"]:
            self.assertTrue((self.out / p / "index.html").is_file(), p)
            self.assertIn(p, self.paths)
        self.assertTrue((self.out / "404.html").is_file())
        self.assertFalse((self.out / "category/dairy").exists(), "unused category hub must not be built")
        self.assertTrue((self.out / "static/site.css").is_file())

    def test_sitemap_lists_every_page_with_base_url(self):
        sm = (self.out / "sitemap.xml").read_text(encoding="utf-8")
        for p in self.paths:
            self.assertIn(f"<loc>{config.BASE_URL}{p}</loc>", sm)
        self.assertNotIn("404", sm)

    def test_checker_json_matches_data(self):
        data = json.loads((self.out / "checker.json").read_text(encoding="utf-8"))
        rice = next(d for d in data if d["slug"] == "cooked-rice")
        self.assertEqual(rice["name"], "Cooked rice")
        self.assertEqual(rice["places"]["fridge"]["maxHours"], 96)
        self.assertEqual(rice["places"]["fridge"]["basis"], "safety")
        self.assertEqual(rice["places"]["freezer"]["basis"], "quality")
        self.assertIsNone(rice["places"]["counter"])
        self.assertNotIn("pantry", rice["places"])
        self.assertEqual(rice["places"]["fridge"]["note"], "Don't skip 40°F (4°C).")

    def test_checker_json_has_quick_foods_without_pages(self):
        data = json.loads((self.out / "checker.json").read_text(encoding="utf-8"))
        k = next(d for d in data if d["slug"] == "ketchup")
        self.assertFalse(k["page"])
        self.assertIn("FoodKeeper", k["source"])
        self.assertTrue(next(d for d in data if d["slug"] == "cooked-rice")["page"])
        self.assertFalse((self.out / "food/ketchup").exists(), "quick foods must not get pages")

    def test_every_page_in_three_languages(self):
        for p in ["", "food/cooked-rice/", "category/eggs/", "about/", "left-out/rice-left-out-overnight/"]:
            for pre in ["", "fr/", "ar/"]:
                self.assertTrue((self.out / pre / p / "index.html").is_file(), pre + p)
                self.assertIn(pre + p, self.paths)
        self.assertFalse((self.out / "fr/404.html").exists(), "one 404 page for the whole site")
        self.assertFalse((self.out / "fr/static").exists(), "static files are shared")

    def test_sitemap_has_alternates(self):
        sm = (self.out / "sitemap.xml").read_text(encoding="utf-8")
        self.assertIn('xmlns:xhtml="http://www.w3.org/1999/xhtml"', sm)
        self.assertIn(f"<loc>{config.BASE_URL}ar/food/eggs/</loc>", sm)
        self.assertIn(f'<xhtml:link rel="alternate" hreflang="fr" href="{config.BASE_URL}fr/food/eggs/"/>', sm)
        self.assertIn(f'<xhtml:link rel="alternate" hreflang="x-default" href="{config.BASE_URL}food/eggs/"/>', sm)
        self.assertEqual(sm.count("<url>"), len(self.paths))

    def test_checker_json_per_language_same_numbers(self):
        en = json.loads((self.out / "checker.json").read_text(encoding="utf-8"))
        for lang in ("fr", "ar"):
            xx = json.loads((self.out / lang / "checker.json").read_text(encoding="utf-8"))
            self.assertEqual([d["slug"] for d in en], [d["slug"] for d in xx])
            self.assertEqual([{k: (v and v["maxHours"]) for k, v in d["places"].items()} for d in en],
                             [{k: (v and v["maxHours"]) for k, v in d["places"].items()} for d in xx])
        fr = json.loads((self.out / "fr/checker.json").read_text(encoding="utf-8"))
        self.assertEqual(next(d for d in fr if d["slug"] == "cooked-rice")["name"], "Cooked rice (fr)")
        self.assertEqual(next(d for d in fr if d["slug"] == "cooked-rice")["places"]["fridge"]["note"],
                         "Don’t skip 4 °C (40 °F).".replace("’", "'").replace(" ", " "))

    def test_english_checker_json_has_no_language_tag(self):
        en = json.loads((self.out / "checker.json").read_text(encoding="utf-8"))
        self.assertEqual(next(d for d in en if d["slug"] == "cooked-rice")["name"], "Cooked rice")

    def test_missing_translation_fails_build(self):
        with self.assertRaisesRegex(ValueError, "fr/cooked-rice: missing"):
            build(Path(self.tmp.name) / "bad2", [RICE], [], [], [], translations={"fr": {}, "ar": {}})

    def test_build_fails_on_invalid_data(self):
        with self.assertRaises(ValueError):
            build(Path(self.tmp.name) / "bad", [make_food(related=["nope"])], [], [])


if __name__ == "__main__":
    unittest.main()


class CheckerTextTests(unittest.TestCase):
    def test_checker_rows_carry_span_text_per_language(self):
        with tempfile.TemporaryDirectory() as d:
            out = Path(d) / "s"
            args = ([RICE, EGGS], [], [], [])
            build(out, *args, translations=mirror(*args))
            ar = json.loads((out / "ar/checker.json").read_text(encoding="utf-8"))
            en = json.loads((out / "checker.json").read_text(encoding="utf-8"))
            self.assertEqual(next(d for d in ar if d["slug"] == "cooked-rice")["places"]["fridge"]["text"], "من 3 إلى 4 أيام")
            self.assertEqual(next(d for d in en if d["slug"] == "cooked-rice")["places"]["fridge"]["text"], "3–4 days")


class FontTests(unittest.TestCase):
    def test_fonts_copied(self):
        with tempfile.TemporaryDirectory() as d:
            out = Path(d) / "s"
            build(out, [RICE], [], [], translations=mirror([RICE]))
            for f in ["NotoNaskhArabic-400.woff2", "NotoNaskhArabic-700.woff2", "OFL.txt"]:
                self.assertTrue((out / "static/fonts" / f).is_file(), f)
            self.assertEqual((out / "static/fonts/NotoNaskhArabic-400.woff2").read_bytes()[:4], b"wOF2")
            css = (out / "static/lang-ar.css").read_text(encoding="utf-8")
            self.assertIn("NotoNaskhArabic-400.woff2", css)
            self.assertIn("font-display: swap", css)
