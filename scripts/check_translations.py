"""Check translations without building: every finished slug passes the guards; lists what is left.

Usage: py -3 scripts/check_translations.py [fr|ar]
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import data  # noqa: E402
from data.i18n import TRANSLATIONS  # noqa: E402
from kot.translate import localize  # noqa: E402


def main(argv: list[str]) -> int:
    langs = argv[1:] or ["fr", "ar"]
    items = [*data.ALL_FOODS, *data.ALL_LEFTOUT, *data.ALL_GUIDES, *data.ALL_QUICK]
    slugs = {i.slug for i in items}
    bad = 0
    for lang in langs:
        tr = TRANSLATIONS[lang]
        for slug in sorted(set(tr) - slugs):
            print(f"{lang}: unknown slug {slug}")
            bad += 1
        done = [i for i in items if i.slug in tr]
        for item in done:
            try:
                localize([item], {item.slug: tr[item.slug]}, lang)
            except ValueError as e:
                print(f"PROBLEM {e}")
                bad += 1
        left = [i.slug for i in items if i.slug not in tr]
        print(f"{lang}: {len(done)} done, {len(left)} left" + (f" (e.g. {', '.join(left[:5])})" if left else ""))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
