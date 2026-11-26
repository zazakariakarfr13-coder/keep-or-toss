"""French and Arabic text for every page, keyed by slug. See kot/translate.py for the rules and
data/i18n/glossary.md for the fixed words. Each module in fr/ and ar/ holds a TR dict."""
import importlib
import pkgutil
from pathlib import Path


def _collect(lang: str) -> dict:
    out: dict = {}
    folder = Path(__file__).parent / lang
    for m in sorted(pkgutil.iter_modules([str(folder)]), key=lambda m: m.name):
        tr = importlib.import_module(f"data.i18n.{lang}.{m.name}").TR
        dup = set(out) & set(tr)
        if dup:
            raise ValueError(f"{lang}: slug(s) translated twice: {sorted(dup)}")
        out.update(tr)
    return out


TRANSLATIONS: dict[str, dict] = {"fr": _collect("fr"), "ar": _collect("ar")}
