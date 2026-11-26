import copy
import unittest

from kot.schema import QuickFood, Span
from kot.translate import localize, localize_all, number_tokens
from tests.test_render import make_guide
from tests.test_schema import make_food, make_leftout

FOOD = make_food(storage={"fridge": Span(3, 4, "days", "Keep at {temp:40}."), "freezer": Span(1, 2, "months")},
                 why="Cool it within 2 hours.")


def fr_food():
    return {
        "name": "Riz cuit", "question": "Combien de temps se garde le riz cuit ?",
        "why": "Refroidissez-le en moins de 2 heures.", "spoiled_signs": ["Il sent l’aigre."],
        "how_to_store": ["Refroidissez-le vite et mettez-le au frigo."],
        "common_mistake": "Laisser la casserole sur le feu toute la nuit.", "freezing": "Congelez-le à plat.",
        "description": "Combien de temps se garde le riz cuit.", "notes": {"fridge": "À {temp:40}."},
    }


class TranslateTests(unittest.TestCase):
    def test_number_tokens(self):
        self.assertEqual(number_tokens("Up to 2 hours at {temp:40}, 1.5% or 1,5 %"),
                         number_tokens("Jusqu’à 2 heures à {temp:40}, 1,5 % ou 1.5%"))
        self.assertNotEqual(number_tokens("2 hours"), number_tokens("3 heures"))

    def test_arabic_dual_and_one_count_as_numbers(self):
        self.assertEqual(number_tokens("within 2 hours"), number_tokens("خلال ساعتين"))
        self.assertEqual(number_tokens("1 to 2 days"), number_tokens("من يوم واحد إلى يومين"))
        self.assertEqual(number_tokens("for 1 week"), number_tokens("لمدة أسبوع واحد"))
        self.assertEqual(number_tokens("2 years"), number_tokens("سنتان"))
        self.assertEqual(number_tokens("more than 2 hours, use"), number_tokens("أكثر من ساعتين، استعمل"))
        self.assertNotEqual(number_tokens("within 2 hours"), number_tokens("خلال ساعة"))
        self.assertNotEqual(number_tokens("1 hour"), number_tokens("ساعتين"))

    def test_localize_replaces_text_keeps_numbers(self):
        out = localize([FOOD], {FOOD.slug: fr_food()}, "fr")[0]
        self.assertEqual(out.name, "Riz cuit")
        self.assertEqual(out.storage["fridge"].max, 4)
        self.assertEqual(out.storage["fridge"].unit, "days")
        self.assertEqual(out.storage["fridge"].note, "À {temp:40}.")
        self.assertEqual(out.storage["freezer"].note, "")
        self.assertEqual(out.sources, FOOD.sources)
        self.assertEqual(FOOD.name, "Cooked rice", "English object must not change")

    def test_missing_field_fails(self):
        tr = fr_food(); del tr["why"]
        with self.assertRaisesRegex(ValueError, "fr/cooked-rice: missing why"):
            localize([FOOD], {FOOD.slug: tr}, "fr")

    def test_missing_slug_fails(self):
        with self.assertRaisesRegex(ValueError, "fr/cooked-rice: missing"):
            localize([FOOD], {}, "fr")

    def test_unknown_slug_in_translation_fails(self):
        with self.assertRaisesRegex(ValueError, "unknown slug"):
            localize([FOOD], {FOOD.slug: fr_food(), "nope": fr_food()}, "fr")

    def test_list_length_mismatch_fails(self):
        tr = fr_food(); tr["spoiled_signs"] = []
        with self.assertRaisesRegex(ValueError, "spoiled_signs: 0 items, English has 1"):
            localize([FOOD], {FOOD.slug: tr}, "fr")

    def test_number_mismatch_fails(self):
        tr = fr_food(); tr["why"] = "Refroidissez-le en moins de 3 heures."
        with self.assertRaisesRegex(ValueError, "why: numbers differ"):
            localize([FOOD], {FOOD.slug: tr}, "fr")

    def test_temp_marker_must_survive(self):
        tr = fr_food(); tr["notes"] = {"fridge": "À 4 °C."}
        with self.assertRaisesRegex(ValueError, "numbers differ"):
            localize([FOOD], {FOOD.slug: tr}, "fr")

    def test_note_for_place_without_english_note_fails(self):
        tr = fr_food(); tr["notes"] = {"fridge": "À {temp:40}.", "freezer": "Bonus."}
        with self.assertRaisesRegex(ValueError, "notes"):
            localize([FOOD], {FOOD.slug: tr}, "fr")

    def test_leftout_and_guide(self):
        lo, g = make_leftout(), make_guide()
        tr = {lo.slug: {"question": "Riz oublié ?", "verdict_line": "Jetez-le.", "risk": "Toxines.",
                        "next_time": ["Au frigo en moins de 2 heures."], "description": "Riz oublié."},
              g.slug: {"title": "DLC ou DDM", "description": "Les dates.", "answer": "La DLC concerne la sécurité.",
                       "sections": [{"heading": "La DLC ?", "paragraphs": ["Le dernier jour sûr."], "bullets": []}]}}
        lo2 = localize([lo], {lo.slug: tr[lo.slug]}, "fr")[0]
        g2 = localize([g], {g.slug: tr[g.slug]}, "fr")[0]
        self.assertEqual(lo2.verdict, "toss")
        self.assertEqual(lo2.next_time, ["Au frigo en moins de 2 heures."])
        self.assertEqual(g2.sections[0].heading, "La DLC ?")
        self.assertEqual(g2.kind, "bridge")

    def test_guide_section_count_must_match(self):
        g = make_guide()
        tr = {g.slug: {"title": "x", "description": "x", "answer": "x", "sections": []}}
        with self.assertRaisesRegex(ValueError, "sections"):
            localize([g], tr, "fr")

    def test_quick_food(self):
        q = QuickFood("ketchup", "Ketchup", "condiments", {"fridge": Span(6, 6, "months", "After opening.")}, "USDA")
        out = localize([q], {"ketchup": {"name": "Ketchup", "notes": {"fridge": "Après ouverture."}}}, "fr")[0]
        self.assertEqual(out.storage["fridge"].note, "Après ouverture.")

    def test_english_is_identity(self):
        foods = [FOOD]
        self.assertIs(localize_all(foods, [], [], [], "en")[0], foods)

    def test_localize_all_uses_given_translations(self):
        out = localize_all([FOOD], [], [], [], "fr", {"fr": {FOOD.slug: fr_food()}})
        self.assertEqual(out[0][0].name, "Riz cuit")


if __name__ == "__main__":
    unittest.main()
