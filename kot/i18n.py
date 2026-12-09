"""Every word of the site's own interface, in English, French and Arabic, plus language-aware
time and temperature text. Page content (foods, guides) is translated in data/i18n/.

Rules for translators: keep every {placeholder} and every number exactly as in English; plain words,
short sentences; safety verbs keep their strength (toss = jetez / تخلّص منه). See data/i18n/glossary.md.
French text is written with ordinary spaces before ? ! ; : and gets the right narrow spaces from fr_typo().
"""
from __future__ import annotations

import re

from kot.schema import Span

LANGS: tuple[str, ...] = ("en", "fr", "ar")
PREFIX: dict[str, str] = {"en": "", "fr": "fr/", "ar": "ar/"}
LOCALE = {"en": "en_US", "fr": "fr_FR", "ar": "ar_AR"}
SWITCH_LABEL = {"en": "EN", "fr": "FR", "ar": "عربي"}


def dir_of(lang: str) -> str:
    return "rtl" if lang == "ar" else "ltr"


_FR_SPACE = re.compile(r" ([?!;:»])")


def fr_typo(text: str) -> str:
    """French spacing: narrow no-break space before ? ! ; » and a no-break space before a colon."""
    text = _FR_SPACE.sub(lambda m: (" " if m.group(1) == ":" else " ") + m.group(1), text)
    return text.replace("« ", "« ")


# ---------- categories and places ----------

CATEGORY = {
    "en": {"dairy": "Dairy", "eggs": "Eggs", "meat": "Meat & poultry", "seafood": "Fish & seafood",
           "leftovers": "Leftovers & cooked food", "produce": "Fruit & vegetables", "bakery": "Bread & bakery",
           "pantry": "Pantry", "condiments": "Sauces & condiments", "drinks": "Drinks"},
    "fr": {"dairy": "Produits laitiers", "eggs": "Œufs", "meat": "Viande et volaille",
           "seafood": "Poisson et fruits de mer", "leftovers": "Restes et plats cuisinés",
           "produce": "Fruits et légumes", "bakery": "Pain et viennoiserie", "pantry": "Épicerie sèche",
           "condiments": "Sauces et condiments", "drinks": "Boissons"},
    "ar": {"dairy": "الألبان ومشتقاتها", "eggs": "البيض", "meat": "اللحوم والدواجن",
           "seafood": "الأسماك وثمار البحر", "leftovers": "بقايا الطعام والأطباق المطبوخة",
           "produce": "الفواكه والخضر", "bakery": "الخبز والمخبوزات", "pantry": "المؤونة الجافة",
           "condiments": "الصلصات والتوابل", "drinks": "المشروبات"},
}

PLACE = {  # label in the answer card and lists
    "en": {"fridge": "Fridge", "freezer": "Freezer", "pantry": "Pantry", "counter": "Counter"},
    "fr": {"fridge": "Réfrigérateur", "freezer": "Congélateur", "pantry": "Placard",
           "counter": "Température ambiante"},
    "ar": {"fridge": "الثلاجة", "freezer": "المجمِّد", "pantry": "الخزانة", "counter": "حرارة الغرفة"},
}

PLACE_IN = {  # the place inside a sentence: "in the fridge"
    "en": {"fridge": "in the fridge", "freezer": "in the freezer", "pantry": "in the pantry",
           "counter": "on the counter"},
    "fr": {"fridge": "au réfrigérateur", "freezer": "au congélateur", "pantry": "dans le placard",
           "counter": "à température ambiante"},
    "ar": {"fridge": "في الثلاجة", "freezer": "في المجمِّد", "pantry": "في الخزانة",
           "counter": "في حرارة الغرفة"},
}


def category_name(lang: str, cat: str) -> str:
    return CATEGORY[lang][cat]


def place_name(lang: str, place: str) -> str:
    return PLACE[lang][place]


def place_word(lang: str, place: str) -> str:
    return PLACE_IN[lang][place]


# ---------- times ----------

_FR_UNIT = {"hours": ("heure", "heures"), "days": ("jour", "jours"), "weeks": ("semaine", "semaines"),
            "months": ("mois", "mois"), "years": ("an", "ans")}
# singular, dual (standing alone), dual (after a preposition), plural 3–10, singular accusative 11+
_AR_UNIT = {
    "hours": ("ساعة", "ساعتان", "ساعتين", "ساعات", "ساعةً"),
    "days": ("يوم", "يومان", "يومين", "أيام", "يومًا"),
    "weeks": ("أسبوع", "أسبوعان", "أسبوعين", "أسابيع", "أسبوعًا"),
    "months": ("شهر", "شهران", "شهرين", "أشهر", "شهرًا"),
    "years": ("سنة", "سنتان", "سنتين", "سنوات", "سنةً"),
}
_AR_FEM = {"hours", "years"}
_EN_UNIT = {"hours": "hour", "days": "day", "weeks": "week", "months": "month", "years": "year"}


def _num(x: float) -> str:
    return str(int(x)) if float(x).is_integer() else str(x)


def unit_word(n: float, unit: str, lang: str) -> str:
    """The unit word that goes after the number n."""
    if lang == "en":
        return _EN_UNIT[unit] if n == 1 else unit
    if lang == "fr":
        return _FR_UNIT[unit][0 if n < 2 else 1]
    sing, dual, _dual_gen, plural, acc = _AR_UNIT[unit]
    if n == 1:
        return sing
    if n == 2:
        return dual
    if 3 <= n <= 10:
        return plural
    return acc


def _ar_one(unit: str) -> str:
    return f"{_AR_UNIT[unit][0]} {'واحدة' if unit in _AR_FEM else 'واحد'}"


def span_text(s: Span | None, lang: str = "en") -> str:
    if s is None:
        return {"en": "Not recommended", "fr": "Déconseillé", "ar": "غير مستحسن"}[lang]
    lo, hi, unit = s.min, s.max, s.unit
    if lang == "en":
        u = unit_word(hi, unit, "en")
        if lo == 0:
            return f"up to {_num(hi)} {u}"
        if lo == hi:
            return f"{_num(hi)} {u}"
        return f"{_num(lo)}–{_num(hi)} {u}"
    if lang == "fr":
        u = unit_word(hi, unit, "fr")
        if lo == 0:
            return f"jusqu’à {_num(hi)} {u}"
        if lo == hi:
            return f"{_num(hi)} {u}"
        return f"{_num(lo)} à {_num(hi)} {u}"
    # Arabic: 1 and 2 are said with the word itself, as written Arabic does
    if lo == 0:
        if hi == 1:
            return f"حتى {_ar_one(unit)}"
        if hi == 2:
            return f"حتى {_AR_UNIT[unit][2]}"
        return f"حتى {_num(hi)} {unit_word(hi, unit, 'ar')}"
    if lo == hi:
        if hi == 1:
            return _ar_one(unit)
        if hi == 2:
            return _AR_UNIT[unit][1]
        return f"{_num(hi)} {unit_word(hi, unit, 'ar')}"
    if lo == 1 and hi == 2:
        return f"من {_AR_UNIT[unit][0]} إلى {_AR_UNIT[unit][2]}"
    return f"من {_num(lo)} إلى {_num(hi)} {unit_word(hi, unit, 'ar')}"


def fmt_temp(f: int, lang: str = "en") -> str:
    c = round((f - 32) * 5 / 9)
    if lang == "en":
        return f"{f}°F ({c}°C)"
    return f"{c} °C ({f} °F)"


# ---------- interface strings ----------

UI: dict[str, dict[str, str]] = {
    "en": {
        "language": "Language",
        "breadcrumb": "Breadcrumb",
        "checker_source_page": "USDA and FDA sources listed on its page",
        "checker_source_quick": "USDA FoodKeeper and FSIS food safety guidance",
        "home": "Home",
        "home_aria": "Keep or Toss home",
        "menu": "Menu",
        "site_contents": "Site contents",
        "check_a_food": "Check a food",
        "food_guides": "Food guides",
        "left_out_q": "Left out too long?",
        "guides": "Guides",
        "about": "About",
        "about_kot": "About Keep or Toss",
        "sources": "Sources",
        "privacy": "Privacy",
        "decoder": "Free Ingredient Decoder",
        "decoder_blurb": "Scan a barcode or paste a label to see what is inside.",
        "decoder_note": "The Ingredient Decoder is in English for now.",
        "side_check_text": "Pick a food and where it is stored. You get a keep-or-toss answer in seconds.",
        "open_checker": "Open the checker",
        "on_this_page": "On this page",
        "more_on_kot": "More on Keep or Toss",
        "related": "Related",
        "best_quality": "best quality",
        "how_long_aria": "How long it lasts",
        "q_bad": "How can you tell it has gone bad?",
        "q_store": "How should you store it?",
        "q_mistake": "What mistake do most people make?",
        "q_freeze": "Can you freeze it?",
        "check_my": "Check my {food} →",
        "bridge_food": "Reading labels? Try the free {link}.",
        "bridge_guide": "Want to read the rest of the label? Try the free {link}.",
        "decoder_link": "Ingredient Decoder",
        "at_a_glance": "At a glance",
        "not_rec_lower": "not recommended",
        "more_in_cat": "More {cat}",
        "verdict": "Verdict",
        "verdict_toss": "✕ TOSS",
        "verdict_keep": "✓ KEEP",
        "verdict_depends": "⏱ IT DEPENDS",
        "q_risky": "Why is it risky?",
        "q_next_time": "What should you do next time?",
        "how_long_food": "How long does {food} last? →",
        "short_answer": "Short answer",
        "hub_title": "{name}: how long does it last?",
        "hub_desc": "How long {name} last in the fridge, freezer and pantry, with clear keep-or-toss answers.",
        "hint_fridge": "fridge: {span}",
        "other_categories": "Other categories",
        "badge_food": "Food guide",
        "badge_quick": "Quick answer",
        "badge_leftout": "Left out",
        "badge_seasonal": "Seasonal",
        "badge_guide": "Guide",
        "badge_category": "Category",
        "badge_info": "Info",
        "all_guides": "{name}: all guides",
        "key_leftout": "left out overnight counter room temperature",
        "key_category": "category",
        "key_about": "about who why",
        "key_sources": "sources usda fda cdc",
        "key_privacy": "privacy cookies data",
        "home_h1": "Is it still OK to eat?",
        "search_label": "Search {n} foods, guides and answers",
        "search_placeholder": "Try: rice, overnight, best before",
        "popular": "Popular:",
        "checker_aria": "Is it still OK? checker",
        "checker_lead": "Pick a food, where you keep it, and when you opened or cooked it. "
                        "Get a clear answer: keep it, use it today, or toss it.",
        "noscript": "The checker needs JavaScript. The list above has the same times in plain text.",
        "full_guides": "Full guides by type",
        "home_title": "How long does food last?",
        "home_desc": "Is your food still safe to eat? Keep-or-toss answers for {n} foods in the fridge, "
                     "freezer and pantry, from official food safety sources.",
        "disclaimer": "General guidance, not a guarantee. When in doubt, throw it out.",
        "sources_in_english": "",
        "about_desc": "Who runs Keep or Toss, why it exists, and where the storage times come from.",
        "about_html": "<h1>About Keep or Toss</h1>"
                      "<p>Keep or Toss answers one question fast: is this food still OK to eat? "
                      "Every page puts the answer first, in plain words.</p>"
                      "<h2>Where do the times come from?</h2>"
                      "<p>Every time on this site comes from official food safety sources, mainly the USDA FoodKeeper, "
                      "FoodSafety.gov, USDA FSIS and the FDA. Each page lists its sources. When sources disagree, "
                      "we use the shorter, safer time.</p>"
                      "<h2>Who makes it?</h2>"
                      "<p>Keep or Toss is a small independent project from the makers of the free "
                      '<a href="{decoder}">Ingredient Decoder</a>. It is not run by any government agency or food brand.</p>',
        "sources_desc": "Every official food safety source used on Keep or Toss, in one list.",
        "sources_intro": "These are the official sources behind the storage times on this site.",
        "privacy_desc": "Keep or Toss uses no cookies and does not collect what you type into the checker.",
        "privacy_html": "<h1>Privacy</h1>"
                        "<p>Keep or Toss does not use cookies and does not ask for your name or email.</p>"
                        "<p>The checker runs only in your browser. What you pick is never sent anywhere.</p>"
                        "<p>We may count visits with Cloudflare Web Analytics, which does not use cookies "
                        "and does not track you across other sites.</p>",
        "not_found": "Page not found",
        "not_found_desc": "This page does not exist on Keep or Toss. Use the food checker or browse every food from the home page.",
        "not_found_html": "<h1>Page not found</h1><p>That page does not exist. "
                          'Try the <a href="{check}">food checker</a> or the <a href="{home}">home page</a>.</p>',
        "arrow": "→",
        "crumb_sep": " › ",
    },
    "fr": {
        "language": "Langue",
        "breadcrumb": "Fil d’Ariane",
        "checker_source_page": "les sources de l’USDA et de la FDA citées sur sa page",
        "checker_source_quick": "USDA FoodKeeper et les conseils de sécurité alimentaire de la FSIS",
        "home": "Accueil",
        "home_aria": "Accueil de Keep or Toss",
        "menu": "Menu",
        "site_contents": "Contenu du site",
        "check_a_food": "Vérifier un aliment",
        "food_guides": "Guides par aliment",
        "left_out_q": "Resté trop longtemps hors du frigo ?",
        "guides": "Guides",
        "about": "À propos",
        "about_kot": "À propos de Keep or Toss",
        "sources": "Sources",
        "privacy": "Confidentialité",
        "decoder": "Décodeur d’ingrédients gratuit",
        "decoder_blurb": "Scannez un code-barres ou collez une étiquette pour voir ce qu’il y a dedans.",
        "decoder_note": "Le Décodeur d’ingrédients est pour l’instant en anglais.",
        "side_check_text": "Choisissez un aliment et l’endroit où il est rangé. Vous savez en quelques secondes s’il faut le garder ou le jeter.",
        "open_checker": "Ouvrir le vérificateur",
        "on_this_page": "Sur cette page",
        "more_on_kot": "Plus sur Keep or Toss",
        "related": "À lire aussi",
        "best_quality": "qualité optimale",
        "how_long_aria": "Durée de conservation",
        "q_bad": "Comment savoir s’il est gâté ?",
        "q_store": "Comment le conserver ?",
        "q_mistake": "Quelle erreur fait-on le plus souvent ?",
        "q_freeze": "Peut-on le congeler ?",
        "check_my": "Vérifier : {food} →",
        "bridge_food": "Vous lisez les étiquettes ? Essayez le {link} gratuit.",
        "bridge_guide": "Vous voulez lire le reste de l’étiquette ? Essayez le {link} gratuit.",
        "decoder_link": "Décodeur d’ingrédients",
        "at_a_glance": "En bref",
        "not_rec_lower": "déconseillé",
        "more_in_cat": "Autres aliments : {cat}",
        "verdict": "Verdict",
        "verdict_toss": "✕ À JETER",
        "verdict_keep": "✓ À GARDER",
        "verdict_depends": "⏱ ÇA DÉPEND",
        "q_risky": "Pourquoi est-ce risqué ?",
        "q_next_time": "Que faire la prochaine fois ?",
        "how_long_food": "{food} : combien de temps ça se garde ? →",
        "short_answer": "En bref",
        "hub_title": "{name} : combien de temps ça se garde ?",
        "hub_desc": "Combien de temps se gardent les aliments « {name} » au frigo, au congélateur et au placard : garder ou jeter, une réponse claire.",
        "hint_fridge": "réfrigérateur : {span}",
        "other_categories": "Autres catégories",
        "badge_food": "Guide aliment",
        "badge_quick": "Réponse rapide",
        "badge_leftout": "Hors du frigo",
        "badge_seasonal": "De saison",
        "badge_guide": "Guide",
        "badge_category": "Catégorie",
        "badge_info": "Infos",
        "all_guides": "{name} : tous les guides",
        "key_leftout": "oublié laissé dehors toute la nuit hors du frigo température ambiante",
        "key_category": "catégorie",
        "key_about": "à propos qui pourquoi",
        "key_sources": "sources usda fda cdc",
        "key_privacy": "confidentialité cookies données",
        "home_h1": "Est-ce encore bon à manger ?",
        "search_label": "Chercher parmi {n} aliments, guides et réponses",
        "search_placeholder": "Essayez : riz, toute la nuit, à consommer de préférence",
        "popular": "Les plus cherchés :",
        "checker_aria": "Vérificateur : est-ce encore bon ?",
        "checker_lead": "Choisissez un aliment, l’endroit où vous le gardez et le moment où vous l’avez ouvert ou cuit. "
                        "Vous obtenez une réponse claire : le garder, le manger aujourd’hui ou le jeter.",
        "noscript": "Le vérificateur a besoin de JavaScript. La liste ci-dessus donne les mêmes durées en texte simple.",
        "full_guides": "Tous les guides par type",
        "home_title": "Combien de temps se garde un aliment ?",
        "home_desc": "Votre aliment est-il encore bon ? Garder ou jeter : des réponses pour {n} aliments au frigo, au congélateur et au placard, de sources officielles.",
        "disclaimer": "Conseils généraux, sans garantie. Dans le doute, jetez-le.",
        "sources_in_english": "Les sources officielles sont en anglais.",
        "about_desc": "Qui fait Keep or Toss, pourquoi le site existe et d’où viennent les durées de conservation.",
        "about_html": "<h1>À propos de Keep or Toss</h1>"
                      "<p>Keep or Toss répond vite à une seule question : cet aliment est-il encore bon à manger ? "
                      "Chaque page donne la réponse d’abord, avec des mots simples.</p>"
                      "<h2>D’où viennent les durées ?</h2>"
                      "<p>Toutes les durées de ce site viennent de sources officielles de sécurité alimentaire des États-Unis, "
                      "surtout USDA FoodKeeper, FoodSafety.gov, l’USDA FSIS et la FDA. Chaque page donne ses sources. "
                      "Quand les sources ne sont pas d’accord, nous retenons la durée la plus courte, donc la plus sûre.</p>"
                      "<h2>Qui fait ce site ?</h2>"
                      "<p>Keep or Toss est un petit projet indépendant, par les créateurs du "
                      '<a href="{decoder}">Décodeur d’ingrédients</a> gratuit. '
                      "Il n’est géré par aucune administration ni aucune marque alimentaire.</p>",
        "sources_desc": "Toutes les sources officielles de sécurité alimentaire utilisées sur Keep or Toss, en une seule liste.",
        "sources_intro": "Voici les sources officielles des durées de conservation de ce site. Elles sont en anglais.",
        "privacy_desc": "Keep or Toss n’utilise aucun cookie et ne collecte pas ce que vous saisissez dans le vérificateur.",
        "privacy_html": "<h1>Confidentialité</h1>"
                        "<p>Keep or Toss n’utilise pas de cookies et ne demande ni votre nom ni votre e-mail.</p>"
                        "<p>Le vérificateur fonctionne uniquement dans votre navigateur. Ce que vous choisissez n’est jamais envoyé.</p>"
                        "<p>Nous pouvons compter les visites avec Cloudflare Web Analytics, qui n’utilise pas de cookies "
                        "et ne vous suit pas sur d’autres sites.</p>",
        "not_found": "Page introuvable",
        "not_found_desc": "Cette page n’existe pas sur Keep or Toss. Utilisez le vérificateur ou parcourez tous les aliments depuis l’accueil.",
        "not_found_html": "<h1>Page introuvable</h1><p>Cette page n’existe pas. "
                          'Essayez le <a href="{check}">vérificateur</a> ou la <a href="{home}">page d’accueil</a>.</p>',
        "arrow": "→",
        "crumb_sep": " › ",
    },
    "ar": {
        "language": "اللغة",
        "breadcrumb": "مسار التنقل",
        "checker_source_page": "مصادر USDA وFDA المذكورة في صفحته",
        "checker_source_quick": "USDA FoodKeeper وإرشادات سلامة الغذاء من FSIS",
        "home": "الرئيسية",
        "home_aria": "الصفحة الرئيسية لموقع Keep or Toss",
        "menu": "القائمة",
        "site_contents": "محتويات الموقع",
        "check_a_food": "افحص طعامًا",
        "food_guides": "أدلة الأطعمة",
        "left_out_q": "تُرك خارج الثلاجة مدة طويلة؟",
        "guides": "أدلة",
        "about": "من نحن",
        "about_kot": "عن Keep or Toss",
        "sources": "المصادر",
        "privacy": "الخصوصية",
        "decoder": "مفكّك المكوّنات المجاني",
        "decoder_blurb": "امسح الرمز الشريطي أو الصق قائمة المكوّنات لتعرف ما بداخل المنتج.",
        "decoder_note": "مفكّك المكوّنات متاح بالإنجليزية حاليًا.",
        "side_check_text": "اختر الطعام ومكان حفظه، وستعرف في ثوانٍ هل تحتفظ به أم تتخلّص منه.",
        "open_checker": "افتح أداة الفحص",
        "on_this_page": "في هذه الصفحة",
        "more_on_kot": "المزيد على Keep or Toss",
        "related": "مواضيع ذات صلة",
        "best_quality": "لأفضل جودة",
        "how_long_aria": "مدة الحفظ",
        "q_bad": "كيف تعرف أنه فسد؟",
        "q_store": "كيف تحفظه؟",
        "q_mistake": "ما الخطأ الذي يقع فيه أغلب الناس؟",
        "q_freeze": "هل يمكن تجميده؟",
        "check_my": "افحص: {food} ←",
        "bridge_food": "تقرأ الملصقات؟ جرّب {link} المجاني.",
        "bridge_guide": "تريد قراءة بقية الملصق؟ جرّب {link} المجاني.",
        "decoder_link": "مفكّك المكوّنات",
        "at_a_glance": "باختصار",
        "not_rec_lower": "غير مستحسن",
        "more_in_cat": "المزيد من {cat}",
        "verdict": "الحكم",
        "verdict_toss": "✕ تخلّص منه",
        "verdict_keep": "✓ احتفظ به",
        "verdict_depends": "⏱ حسب الحالة",
        "q_risky": "لماذا هو خطر؟",
        "q_next_time": "ماذا تفعل في المرة القادمة؟",
        "how_long_food": "{food}: كم يدوم؟ ←",
        "short_answer": "الجواب باختصار",
        "hub_title": "{name}: كم تدوم؟",
        "hub_desc": "كم تدوم أطعمة فئة «{name}» في الثلاجة والمجمِّد والخزانة، مع أجوبة واضحة: احتفظ به أو تخلّص منه.",
        "hint_fridge": "الثلاجة: {span}",
        "other_categories": "فئات أخرى",
        "badge_food": "دليل طعام",
        "badge_quick": "جواب سريع",
        "badge_leftout": "خارج الثلاجة",
        "badge_seasonal": "موسمي",
        "badge_guide": "دليل",
        "badge_category": "فئة",
        "badge_info": "معلومات",
        "all_guides": "{name}: كل الأدلة",
        "key_leftout": "ترك نسي خارج الثلاجة طوال الليل حرارة الغرفة",
        "key_category": "فئة",
        "key_about": "من نحن لماذا",
        "key_sources": "مصادر usda fda cdc",
        "key_privacy": "خصوصية كوكيز بيانات",
        "home_h1": "هل ما زال صالحًا للأكل؟",
        "search_label": "ابحث في {n} طعامًا ودليلًا وجوابًا",
        "search_placeholder": "جرّب: أرز، طوال الليل، يُفضّل استهلاكه قبل",
        "popular": "الأكثر بحثًا:",
        "checker_aria": "أداة الفحص: هل ما زال صالحًا؟",
        "checker_lead": "اختر الطعام، ومكان حفظه، ومتى فتحته أو طبخته. "
                        "ستحصل على جواب واضح: احتفظ به، أو كُله اليوم، أو تخلّص منه.",
        "noscript": "أداة الفحص تحتاج إلى JavaScript. القائمة أعلاه فيها المدد نفسها نصًّا.",
        "full_guides": "كل الأدلة حسب النوع",
        "home_title": "كم يدوم الطعام؟",
        "home_desc": "هل ما زال طعامك آمنًا للأكل؟ أجوبة «احتفظ به أو تخلّص منه» لـ {n} طعامًا في الثلاجة "
                     "والمجمِّد والخزانة، من مصادر رسمية لسلامة الغذاء.",
        "disclaimer": "إرشادات عامة وليست ضمانًا. إذا شككت، فتخلّص منه.",
        "sources_in_english": "المصادر الرسمية باللغة الإنجليزية.",
        "about_desc": "من يدير Keep or Toss، ولماذا أُنشئ، ومن أين تأتي مدد الحفظ.",
        "about_html": "<h1>عن Keep or Toss</h1>"
                      "<p>يجيب Keep or Toss بسرعة عن سؤال واحد: هل ما زال هذا الطعام صالحًا للأكل؟ "
                      "كل صفحة تبدأ بالجواب، بكلمات بسيطة.</p>"
                      "<h2>من أين تأتي المدد؟</h2>"
                      "<p>كل مدة في هذا الموقع مأخوذة من مصادر رسمية أمريكية لسلامة الغذاء، أهمها USDA FoodKeeper "
                      "وFoodSafety.gov وUSDA FSIS وإدارة الغذاء والدواء الأمريكية (FDA). كل صفحة تذكر مصادرها. "
                      "وعندما تختلف المصادر، نأخذ المدة الأقصر، أي الأكثر أمانًا.</p>"
                      "<h2>من يصنعه؟</h2>"
                      "<p>Keep or Toss مشروع صغير مستقل من صانعي "
                      '<a href="{decoder}">مفكّك المكوّنات</a> المجاني. '
                      "لا تديره أي جهة حكومية ولا أي علامة تجارية غذائية.</p>",
        "sources_desc": "كل المصادر الرسمية لسلامة الغذاء المستعملة في Keep or Toss، في قائمة واحدة.",
        "sources_intro": "هذه هي المصادر الرسمية لمدد الحفظ في هذا الموقع، وهي باللغة الإنجليزية.",
        "privacy_desc": "لا يستعمل Keep or Toss ملفات تعريف الارتباط (كوكيز) ولا يجمع ما تكتبه في أداة الفحص.",
        "privacy_html": "<h1>الخصوصية</h1>"
                        "<p>لا يستعمل Keep or Toss ملفات تعريف الارتباط (كوكيز)، ولا يطلب اسمك ولا بريدك الإلكتروني.</p>"
                        "<p>تعمل أداة الفحص داخل متصفحك فقط، ولا يُرسَل ما تختاره إلى أي مكان.</p>"
                        "<p>قد نحسب عدد الزيارات باستعمال Cloudflare Web Analytics، وهي خدمة لا تستعمل الكوكيز "
                        "ولا تتتبّعك في مواقع أخرى.</p>",
        "not_found": "الصفحة غير موجودة",
        "not_found_desc": "هذه الصفحة غير موجودة في Keep or Toss. استعمل أداة الفحص أو تصفّح كل الأطعمة من الصفحة الرئيسية.",
        "not_found_html": "<h1>الصفحة غير موجودة</h1><p>هذه الصفحة غير موجودة. "
                          'جرّب <a href="{check}">أداة الفحص</a> أو <a href="{home}">الصفحة الرئيسية</a>.</p>',
        "arrow": "←",
        "crumb_sep": " ‹ ",
    },
}


def t(lang: str, key: str, **kw) -> str:
    text = UI[lang][key]
    if kw:
        text = text.format(**kw)
    return fr_typo(text) if lang == "fr" else text


# ---------- checker (static/checker.js) ----------
# Templates use {food}, {span}, {place_in}, {better}, {n}, {source}. Span texts come ready-made in
# checker.json (span_text above), so the script never builds Arabic plurals itself.

CHECKER: dict[str, dict] = {
    "en": {
        "lower_names": True,
        "pick_age": "Pick when it was opened or cooked.",
        "not_rec": "Not recommended: {food} should not be kept {place_in}.{better}",
        "better": " Store it in the fridge instead.",
        "freeze_no": "Freezing is not recommended for {food}. It stays safe, but the taste and texture suffer.{better}",
        "no_data": "Our sources give no safe time for {food} {place_in}.{instead}",
        "use_instead": " Keep it {place_in} instead: it lasts {span} there.",
        "same_room": "Pantry and counter are both room temperature, so the same time applies.",
        "frozen_ok": "Safe while frozen. Best quality within {span}.",
        "frozen_late": "Still safe while frozen; taste and texture fade after {span}.",
        "short_ok": "Eat it now or put it in the fridge. It is only safe {place_in} for {span}.",
        "short_late": "It has been out longer than {span}. Germs can grow without any smell or sign. Throw it out.",
        "fine": "Fine to eat. It lasts {span} {place_in}.",
        "end": "It is at the end of its safe time ({span} {place_in}). Eat it today or toss it.",
        "too_long": "It has been longer than {span} {place_in}. Throw it out, even if it looks fine.",
        "word_keep": "✓ KEEP", "word_today": "⏱ USE TODAY", "word_toss": "✕ TOSS",
        "choose_food": "Choose a food…", "food": "Food", "where_kept": "Where is it kept?",
        "when_opened": "When was it opened or cooked?", "unit": "Unit", "age_placeholder": "e.g. 3",
        "ago": {"hours": "hours ago", "days": "days ago", "weeks": "weeks ago", "months": "months ago"},
        "everything_about": "Everything about {food} →", "source": "Source: {source}.",
        "results_one": "1 result.", "results_many": "{n} results.", "results_top": "Top 40 results.",
        "no_match": "No match. Try a simpler word, like “chicken” or “cheese”.",
    },
    "fr": {
        "lower_names": False,
        "pick_age": "Indiquez quand il a été ouvert ou cuit.",
        "not_rec": "Déconseillé : cet aliment ({food}) ne se garde pas {place_in}.{better}",
        "better": " Gardez-le plutôt au réfrigérateur.",
        "freeze_no": "La congélation est déconseillée pour cet aliment ({food}). Il reste sans risque, mais le goût et la texture en souffrent.{better}",
        "no_data": "Nos sources ne donnent pas de durée sûre pour cet aliment ({food}) {place_in}.{instead}",
        "use_instead": " Gardez-le plutôt {place_in} : il s’y garde {span}.",
        "same_room": "Un placard est aussi à température ambiante : la même durée s’applique.",
        "frozen_ok": "Sans risque tant qu’il reste congelé. Qualité optimale pendant {span}.",
        "frozen_late": "Toujours sans risque tant qu’il reste congelé ; le goût et la texture se dégradent après {span}.",
        "short_ok": "Mangez-le maintenant ou mettez-le au réfrigérateur. Il ne reste sûr {place_in} que {span}.",
        "short_late": "Il est resté dehors plus de {span}. Les microbes peuvent se multiplier sans odeur ni signe visible. Jetez-le.",
        "fine": "Bon à manger. Il se garde {span} {place_in}.",
        "end": "Il arrive au bout de sa durée sûre ({span} {place_in}). Mangez-le aujourd’hui ou jetez-le.",
        "too_long": "Il est resté plus de {span} {place_in}. Jetez-le, même s’il a l’air bon.",
        "word_keep": "✓ À GARDER", "word_today": "⏱ À MANGER AUJOURD’HUI", "word_toss": "✕ À JETER",
        "choose_food": "Choisissez un aliment…", "food": "Aliment", "where_kept": "Où est-il rangé ?",
        "when_opened": "Ouvert ou cuit il y a combien de temps ?", "unit": "Unité", "age_placeholder": "ex. 3",
        "ago": {"hours": "heures", "days": "jours", "weeks": "semaines", "months": "mois"},
        "everything_about": "Tout savoir : {food} →", "source": "Source : {source}.",
        "results_one": "1 résultat.", "results_many": "{n} résultats.", "results_top": "Les 40 premiers résultats.",
        "no_match": "Aucun résultat. Essayez un mot plus simple, comme « poulet » ou « fromage ».",
    },
    "ar": {
        "lower_names": False,
        "pick_age": "اختر متى فُتح أو طُبخ.",
        "not_rec": "غير مستحسن: لا يُحفظ هذا الطعام ({food}) {place_in}.{better}",
        "better": " احفظه في الثلاجة بدلًا من ذلك.",
        "freeze_no": "لا يُستحسن تجميد هذا الطعام ({food}). يبقى آمنًا، لكن طعمه وقوامه يتضرّران.{better}",
        "no_data": "لا تذكر مصادرنا مدة آمنة لهذا الطعام ({food}) {place_in}.{instead}",
        "use_instead": " احفظه {place_in} بدلًا من ذلك: يدوم هناك {span}.",
        "same_room": "الخزانة أيضًا بحرارة الغرفة، لذا تنطبق المدة نفسها.",
        "frozen_ok": "آمن ما دام مجمَّدًا. أفضل جودة خلال {span}.",
        "frozen_late": "ما زال آمنًا ما دام مجمَّدًا، لكن الطعم والقوام يضعفان بعد {span}.",
        "short_ok": "كُله الآن أو ضعه في الثلاجة. هو آمن {place_in} مدة {span} فقط.",
        "short_late": "بقي خارج الثلاجة أكثر من {span}. قد تتكاثر الجراثيم دون أي رائحة أو علامة. تخلّص منه.",
        "fine": "صالح للأكل. يدوم {span} {place_in}.",
        "end": "وصل إلى نهاية مدته الآمنة ({span} {place_in}). كُله اليوم أو تخلّص منه.",
        "too_long": "مضى عليه أكثر من {span} {place_in}. تخلّص منه، حتى لو بدا سليمًا.",
        "word_keep": "✓ احتفظ به", "word_today": "⏱ كُله اليوم", "word_toss": "✕ تخلّص منه",
        "choose_food": "اختر طعامًا…", "food": "الطعام", "where_kept": "أين تحفظه؟",
        "when_opened": "منذ متى فُتح أو طُبخ؟", "unit": "الوحدة", "age_placeholder": "مثلًا 3",
        "ago": {"hours": "ساعات", "days": "أيام", "weeks": "أسابيع", "months": "أشهر"},
        "everything_about": "كل شيء عن: {food} ←", "source": "المصدر: {source}.",
        "results_one": "نتيجة واحدة.", "results_many": "عدد النتائج: {n}.", "results_top": "أول 40 نتيجة.",
        "no_match": "لا نتيجة. جرّب كلمة أبسط، مثل «دجاج» أو «جبن».",
    },
}


def checker_strings(lang: str) -> dict:
    """Everything static/checker.js needs to speak one language (embedded as JSON on the home page)."""
    s = dict(CHECKER[lang])
    if lang == "fr":
        s = {k: (fr_typo(v) if isinstance(v, str) else v) for k, v in s.items()}
    s.update(lang=lang, places=dict(PLACE[lang]), place_in=dict(PLACE_IN[lang]), categories=dict(CATEGORY[lang]),
             not_rec_span=span_text(None, lang))
    return s


if __name__ == "__main__":  # py -3 -m kot.i18n dump tests/js   (refresh the strings the JS tests read)
    import json
    import sys
    from pathlib import Path
    if len(sys.argv) == 3 and sys.argv[1] == "dump":
        for lang in ("fr", "ar"):
            Path(sys.argv[2], f"strings.{lang}.json").write_text(
                json.dumps(checker_strings(lang), ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
