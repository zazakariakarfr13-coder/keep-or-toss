"""Test translations: the English text copied into fr and ar, with a language tag on names
so tests can tell the languages apart. Numbers stay identical, so the guards pass."""
from kot.schema import Food, Guide, LeftOut, QuickFood
from kot.translate import TEXT_FIELDS


def _entry(item, tag):
    e = {f: (list(getattr(item, f)) if isinstance(getattr(item, f), list) else getattr(item, f))
         for f in TEXT_FIELDS[type(item)]}
    if "name" in e:
        e["name"] = f"{e['name']} {tag}"
    if isinstance(item, (Food, QuickFood)):
        e["notes"] = {p: s.note for p, s in item.storage.items() if s is not None and s.note}
    if isinstance(item, Guide):
        e["sections"] = [{"heading": s.heading, "paragraphs": list(s.paragraphs), "bullets": list(s.bullets)}
                         for s in item.sections]
    return e


def mirror(*lists):
    items = [i for lst in lists for i in lst]
    return {lang: {i.slug: _entry(i, tag) for i in items} for lang, tag in (("fr", "(fr)"), ("ar", "(ar)"))}
