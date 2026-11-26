import re
import unittest

from kot.i18n import LANGS, PREFIX, UI, dir_of, fmt_temp, span_text, t, unit_word
from kot.schema import Span


class I18nTests(unittest.TestCase):
    def test_langs_and_prefix(self):
        self.assertEqual(LANGS, ("en", "fr", "ar"))
        self.assertEqual(PREFIX, {"en": "", "fr": "fr/", "ar": "ar/"})

    def test_catalogs_have_same_keys(self):
        self.assertEqual(set(UI["en"]), set(UI["fr"]))
        self.assertEqual(set(UI["en"]), set(UI["ar"]))

    def test_catalog_placeholders_match(self):
        for k, v in UI["en"].items():
            want = set(re.findall(r"\{(\w+)\}", v))
            for lang in ("fr", "ar"):
                self.assertEqual(want, set(re.findall(r"\{(\w+)\}", UI[lang][k])), (lang, k))

    def test_catalog_numbers_match(self):
        for k, v in UI["en"].items():
            want = sorted(re.findall(r"\d+", v))
            for lang in ("fr", "ar"):
                self.assertEqual(want, sorted(re.findall(r"\d+", UI[lang][k])), (lang, k))

    def test_t_formats_and_fails_on_unknown(self):
        self.assertEqual(t("en", "menu"), "Menu")
        with self.assertRaises(KeyError):
            t("fr", "no-such-key")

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
        self.assertEqual(span_text(Span(1, 2, "years"), "fr"), "1 à 2 ans")
        self.assertEqual(span_text(None, "fr"), "Déconseillé")

    def test_span_text_ar_plurals(self):
        self.assertEqual(unit_word(1, "days", "ar"), "يوم")
        self.assertEqual(unit_word(2, "days", "ar"), "يومان")
        self.assertEqual(unit_word(5, "days", "ar"), "أيام")
        self.assertEqual(unit_word(12, "months", "ar"), "شهرًا")
        self.assertEqual(span_text(Span(3, 5, "days"), "ar"), "من 3 إلى 5 أيام")
        self.assertEqual(span_text(Span(0, 2, "hours"), "ar"), "حتى ساعتين")
        self.assertEqual(span_text(Span(1, 1, "weeks"), "ar"), "أسبوع واحد")
        self.assertEqual(span_text(Span(0, 12, "months"), "ar"), "حتى 12 شهرًا")
        self.assertEqual(span_text(None, "ar"), "غير مستحسن")

    def test_dir(self):
        self.assertEqual(dir_of("ar"), "rtl")
        self.assertEqual(dir_of("fr"), "ltr")
        self.assertEqual(dir_of("en"), "ltr")


if __name__ == "__main__":
    unittest.main()


class CheckerStringsTests(unittest.TestCase):
    def test_checker_catalogs_have_same_keys(self):
        from kot.i18n import CHECKER
        self.assertEqual(set(CHECKER["en"]), set(CHECKER["fr"]))
        self.assertEqual(set(CHECKER["en"]), set(CHECKER["ar"]))

    def test_js_test_strings_are_current(self):
        import json
        from pathlib import Path
        from kot.i18n import checker_strings
        for lang in ("fr", "ar"):
            f = Path(__file__).parent / "js" / f"strings.{lang}.json"
            self.assertEqual(json.loads(f.read_text(encoding="utf-8")), checker_strings(lang),
                             f"run: py -3 -m kot.i18n dump tests/js")
