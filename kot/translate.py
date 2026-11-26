"""Overlay text-only translations on the English data.

A translation never holds times, places, sources or links: those always come from the English object,
so a French or Arabic page cannot show a different number. Every translated string must also carry
exactly the same numbers, {temp:N} markers, % signs and URLs as its English string, or the build stops.
"""
from __future__ import annotations

import dataclasses
import re
from collections import Counter

from kot.schema import Food, Guide, LeftOut, QuickFood, Section

TEXT_FIELDS: dict[type, tuple[str, ...]] = {
    Food: ("name", "question", "why", "spoiled_signs", "how_to_store", "common_mistake", "freezing", "description"),
    LeftOut: ("question", "verdict_line", "risk", "next_time", "description"),
    Guide: ("title", "description", "answer"),
    QuickFood: ("name",),
}

_TEMP = re.compile(r"\{(?:temp|inch):-?\d+(?:\.\d+)?\}")
_URL = re.compile(r"https?://\S+")
_NUM = re.compile(r"\d+(?:[.,]\d+)?")


# Written Arabic says 1 and 2 of a unit with the word itself ("ساعتين" = 2 hours, "يوم واحد" = 1 day).
# Count those as the digits they stand for, so the number check still compares them with English.
_AR_TWO = re.compile("(?:ساعت|يوم|أسبوع|شهر|سنت|مرت|دقيقت|درجت)(?:ين|ان)(?![ء-ي])")
_AR_ONE = re.compile("[ء-ي]+ (?:واحد|واحدة)(?![ء-ي])")


def number_tokens(text: str) -> Counter:
    text = _AR_ONE.sub(" 1 ", _AR_TWO.sub(" 2 ", text))
    c: Counter = Counter()
    for m in _URL.findall(text):
        c["url:" + m.rstrip(".,)")] += 1
    text = _URL.sub(" ", text)
    for m in _TEMP.findall(text):
        c[m] += 1
    text = _TEMP.sub(" ", text)
    for m in _NUM.findall(text):
        c[m.replace(",", ".")] += 1
    c["%"] += text.count("%")
    if not c["%"]:
        del c["%"]
    return c


def _same_numbers(where: str, en: str, xx: str) -> None:
    a, b = number_tokens(en), number_tokens(xx)
    if a != b:
        raise ValueError(f"{where}: numbers differ: {dict(a)} vs {dict(b)}")


def _text_list(where: str, en: list[str], xx) -> list[str]:
    if not isinstance(xx, list) or not all(isinstance(s, str) for s in xx):
        raise ValueError(f"{where}: must be a list of strings")
    if len(xx) != len(en):
        raise ValueError(f"{where}: {len(xx)} items, English has {len(en)}")
    for i, (a, b) in enumerate(zip(en, xx)):
        _same_numbers(f"{where}[{i}]", a, b)
    return list(xx)


def _text(where: str, en: str, xx) -> str:
    if not isinstance(xx, str) or not xx.strip():
        raise ValueError(f"{where}: must be a non-empty string")
    _same_numbers(where, en, xx)
    return xx


def _storage(where: str, storage: dict, notes: dict) -> dict:
    want = {p for p, s in storage.items() if s is not None and s.note}
    if set(notes) != want:
        raise ValueError(f"{where}.notes: places {sorted(notes)} but English has notes for {sorted(want)}")
    out = {}
    for p, s in storage.items():
        out[p] = s if s is None or not s.note else dataclasses.replace(s, note=_text(f"{where}.notes.{p}", s.note, notes[p]))
    return out


def _one(item, entry: dict | None, lang: str):
    slug = item.slug
    where = f"{lang}/{slug}"
    if entry is None:
        raise ValueError(f"{where}: missing translation")
    changes = {}
    for field in TEXT_FIELDS[type(item)]:
        if field not in entry:
            raise ValueError(f"{where}: missing {field}")
        en = getattr(item, field)
        changes[field] = (_text_list(f"{where}.{field}", en, entry[field]) if isinstance(en, list)
                          else _text(f"{where}.{field}", en, entry[field]))
    if isinstance(item, (Food, QuickFood)):
        changes["storage"] = _storage(where, item.storage, entry.get("notes", {}))
    if isinstance(item, Guide):
        secs = entry.get("sections")
        if not isinstance(secs, list) or len(secs) != len(item.sections):
            raise ValueError(f"{where}.sections: {len(secs or [])} sections, English has {len(item.sections)}")
        changes["sections"] = [
            Section(_text(f"{where}.sections[{i}].heading", s.heading, x.get("heading")),
                    _text_list(f"{where}.sections[{i}].paragraphs", s.paragraphs, x.get("paragraphs")),
                    _text_list(f"{where}.sections[{i}].bullets", s.bullets, x.get("bullets", [])))
            for i, (s, x) in enumerate(zip(item.sections, secs))
        ]
    return dataclasses.replace(item, **changes)


def localize(items: list, tr: dict, lang: str, check_unknown: bool = True) -> list:
    if check_unknown:
        unknown = set(tr) - {i.slug for i in items}
        if unknown:
            raise ValueError(f"{lang}: unknown slug(s) in translation: {sorted(unknown)}")
    return [_one(i, tr.get(i.slug), lang) for i in items]


def localize_all(foods, leftout, guides, quick, lang: str, translations: dict | None = None):
    """(foods, leftout, guides, quick) in `lang`. English returns the same lists unchanged."""
    if lang == "en":
        return foods, leftout, guides, quick
    if translations is None:
        from data.i18n import TRANSLATIONS as translations
    tr = translations.get(lang, {})
    unknown = set(tr) - {i.slug for i in [*foods, *leftout, *guides, *quick]}
    if unknown:
        raise ValueError(f"{lang}: unknown slug(s) in translation: {sorted(unknown)}")
    return tuple(localize(items, tr, lang, check_unknown=False) for items in (foods, leftout, guides, quick))
