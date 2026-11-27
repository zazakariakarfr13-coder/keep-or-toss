"""Answer-first HTML pages. Every internal link is relative so the site works on
github.io today and on a custom domain later.

Pages are rendered in ctx["lang"] ("en", "fr" or "ar"). Inside this module every page path is the
English path ("food/eggs/"); shell() adds the language folder ("fr/food/eggs/") where a URL needs it,
so relative links between pages of one language work unchanged."""
from __future__ import annotations

import json
import posixpath
import re
from html import escape

from kot import config, i18n
from kot.i18n import LANGS, LOCALE, PREFIX, SWITCH_LABEL, category_name, dir_of, fr_typo, place_name, t
from kot.schema import Food, Guide, LeftOut, Span

PLACE_LABEL = i18n.PLACE["en"]

ICONS = {
    "fridge": '<svg class="icon" viewBox="0 0 24 24" aria-hidden="true"><rect x="5" y="2" width="14" height="20" rx="2"/><path d="M5 9h14M8 5v2M8 12v4"/></svg>',
    "freezer": '<svg class="icon" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2v20M3.5 7l17 10M20.5 7l-17 10M9 3.5l3 2 3-2M9 20.5l3-2 3 2"/></svg>',
    "pantry": '<svg class="icon" viewBox="0 0 24 24" aria-hidden="true"><path d="M3 4h18M3 12h18M3 20h18"/><rect x="5" y="6" width="4" height="6"/><rect x="11" y="7" width="3" height="5"/><rect x="15" y="14" width="4" height="6"/></svg>',
    "counter": '<svg class="icon" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
}

VERDICT = {"toss": "toss", "keep": "keep", "depends": "today"}

_TEMP = re.compile(r"\{temp:(-?\d+)\}")
_INCH = re.compile(r"\{inch:(\d+(?:\.\d+)?)\}")


def fmt_inch(n: str, lang: str = "en") -> str:
    if lang == "en":
        return f"{n} inch" if float(n) == 1 else f"{n} inches"
    cm = f"{float(n) * 2.54:.1f}".rstrip("0").rstrip(".")
    return f"{cm.replace('.', ',')} cm" if lang == "fr" else f"{cm} سم"


# ---------- small helpers ----------

def url_for(kind: str, slug: str = "") -> str:
    prefix = {"food": "food", "leftout": "left-out", "guide": "guides", "category": "category"}
    if kind in prefix:
        return f"{prefix[kind]}/{slug}/"
    if kind == "home":
        return ""
    return f"{kind}/"


def site_path(lang: str, path: str) -> str:
    """The page's real path in the built site: "fr/" + "food/eggs/"."""
    return PREFIX[lang] + path


def rel(from_path: str, to_path: str) -> str:
    """Relative link between two site paths (directories end with '/')."""
    from_dir = from_path.rstrip("/") or "."
    target = to_path or "."
    r = posixpath.relpath(target, from_dir) if from_dir != "." else target
    if r == ".":
        r = "./"
    if (to_path == "" or to_path.endswith("/")) and not r.endswith("/"):
        r += "/"
    return "" if r == "./" and from_path == "" else r


def fmt_temp(f: int, lang: str = "en") -> str:
    return i18n.fmt_temp(f, lang)


def span_text(s: Span | None, lang: str = "en") -> str:
    return i18n.span_text(s, lang)


def expand(text: str, lang: str = "en") -> str:
    """Escape data, then expand {temp:N} markers (isolated left-to-right inside Arabic text)."""
    def temp(m):
        s = fmt_temp(int(m.group(1)), lang)
        return f"<bdi>{s}</bdi>" if lang == "ar" else s
    def inch(m):
        s = fmt_inch(m.group(1), lang)
        return f"<bdi>{s}</bdi>" if lang == "ar" else s
    out = _INCH.sub(inch, _TEMP.sub(temp, escape(text)))
    return fr_typo(out) if lang == "fr" else out


def expand_plain(text: str, lang: str = "en") -> str:
    """Expand {temp:N} markers without HTML escaping (for JSON data read as text). In Arabic the value is
    wrapped in Unicode left-to-right isolates (LRI ... PDI), the plain-text twin of <bdi>."""
    iso = (lambda s: f"⁦{s}⁩") if lang == "ar" else (lambda s: s)
    out = _INCH.sub(lambda m: iso(fmt_inch(m.group(1), lang)),
                    _TEMP.sub(lambda m: iso(fmt_temp(int(m.group(1)), lang)), text))
    return fr_typo(out) if lang == "fr" else out


def _txt(text: str, lang: str) -> str:
    """Escape a short data string (a name or title) with French spacing."""
    return fr_typo(escape(text)) if lang == "fr" else escape(text)


def make_ctx(foods, leftout, guides, share_images=frozenset(), quick=(), art=None, lang: str = "en") -> dict:
    sources = {}
    for item in [*foods, *leftout, *guides]:
        for s in item.sources:
            sources.setdefault(s.url, s)
    return {
        "lang": lang,
        "foods_by_slug": {f.slug: f for f in foods},
        "leftout_by_slug": {lo.slug: lo for lo in leftout},
        "guides_by_slug": {g.slug: g for g in guides},
        "all_sources": sorted(sources.values(), key=lambda s: (s.publisher, s.title)),
        "share_images": set(share_images),
        "quick_by_slug": {q.slug: q for q in quick},
        "art": dict(art or {}),
    }


def _lang(ctx: dict) -> str:
    return ctx.get("lang", "en")


def _page_art(slug: str, ctx: dict) -> str:
    """Decorative animated drawing for a page, if one exists (trusted SVG made by scripts/make_pins.py)."""
    svg = ctx.get("art", {}).get(slug)
    return f'<figure class="page-art-fig" aria-hidden="true">{svg}</figure>' if svg else ""


def _path_of(slug: str, ctx: dict) -> tuple[str, str]:
    """(site path, label) for any slug."""
    if slug in ctx["foods_by_slug"]:
        f = ctx["foods_by_slug"][slug]
        return url_for("food", slug), f.name
    if slug in ctx["leftout_by_slug"]:
        lo = ctx["leftout_by_slug"][slug]
        return url_for("leftout", slug), lo.question
    g = ctx["guides_by_slug"][slug]
    return url_for("guide", slug), g.title


def _short(title: str) -> str:
    """The part of a title before its colon (French titles use a spaced colon)."""
    return title.split(":")[0].rstrip()


# ---------- site menu (table of contents) ----------

def _menu(ctx: dict, L) -> str:
    """A ☰ menu: main titles with their pages listed underneath. <details> works without JavaScript."""
    lang = _lang(ctx)

    def link(href: str, name: str, cls: str = "") -> str:
        target = L(href)
        current = ' aria-current="page"' if target == "./" else ""
        klass = f' class="{cls}"' if cls else ""
        return f'<a{klass} href="{target}"{current}>{_txt(name, lang)}</a>'

    def group(title: str, inner: str) -> str:
        return f'<li class="menu-group"><span class="menu-h">{title}</span><ul>{inner}</ul></li>'

    foods = ctx.get("foods_by_slug", {}).values()
    cats = ""
    for c in config.CATEGORIES:
        in_cat = sorted((f for f in foods if f.category == c), key=lambda f: f.name)
        if in_cat:
            subs = "".join(f"<li>{link(url_for('food', f.slug), f.name)}</li>" for f in in_cat)
            cats += f'<li>{link(url_for("category", c), category_name(lang, c), "menu-sub")}<ul>{subs}</ul></li>'
    los = "".join(f"<li>{link(url_for('leftout', lo.slug), _short(lo.question))}</li>"
                  for lo in ctx.get("leftout_by_slug", {}).values())
    gds = "".join(f"<li>{link(url_for('guide', g.slug), _short(g.title))}</li>"
                  for g in ctx.get("guides_by_slug", {}).values())
    about = "".join(f"<li>{link(h, n)}</li>" for h, n in
                    [("about/", t(lang, "about_kot")), ("sources/", t(lang, "sources")), ("privacy/", t(lang, "privacy"))])
    body = (f'<li class="menu-group"><a class="menu-h" href="{L("")}#check">{t(lang, "check_a_food")}</a></li>'
            + (group(t(lang, "food_guides"), cats) if cats else "")
            + (group(t(lang, "left_out_q"), los) if los else "")
            + (group(t(lang, "guides"), gds) if gds else "")
            + group(t(lang, "about"), about))
    return (f'<details class="menu"><summary aria-label="{t(lang, "menu")}">'
            '<svg class="menu-icon" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>'
            f'<span>{t(lang, "menu")}</span></summary>'
            f'<nav class="menu-panel" aria-label="{t(lang, "site_contents")}"><ul class="menu-list">{body}</ul></nav></details>')


def switcher(path: str, lang: str, absolute: bool = False) -> str:
    """EN · FR · عربي — links to this same page in the other languages."""
    here = site_path(lang, path)
    items = []
    for other in LANGS:
        label = SWITCH_LABEL[other]
        if other == lang:
            items.append(f'<span aria-current="true">{label}</span>')
            continue
        to = site_path(other, path)
        href = config.BASE_URL + to if absolute else (rel(here, to) or "./")
        items.append(f'<a href="{href}" hreflang="{other}" lang="{other}">{label}</a>')
    return f'<nav class="lang-switch" aria-label="{t(lang, "language")}">' + "".join(items) + "</nav>"


# ---------- page shell ----------

def shell(path: str, title: str, description: str, body: str, ctx: dict, *,
          crumbs=None, jsonld=None, image_slug: str | None = None, absolute: bool = False,
          theme: str | None = None, side: dict | str | None = None) -> str:
    lang = _lang(ctx)
    here = site_path(lang, path)

    def L(to: str) -> str:
        """Link to another page of this language."""
        return config.BASE_URL + site_path(lang, to) if absolute else rel(path, to)

    def S(to: str) -> str:
        """Link to a shared file under static/ (one copy for every language)."""
        return config.BASE_URL + to if absolute else rel(here, to)

    page_title = f"{title} | {config.SITE_NAME}" if path else f"{config.SITE_NAME}: {title}"
    img = (f"static/img/share/{image_slug}.png" if image_slug in ctx.get("share_images", ())
           else "static/img/share/default.png")
    html_open = f'<html lang="{lang}" dir="rtl">' if dir_of(lang) == "rtl" else f'<html lang="{lang}">'
    head = [
        '<!doctype html>', html_open, '<head>', '<meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        f'<title>{_txt(page_title, lang)}</title>',
        f'<meta name="description" content="{_txt(description, lang)}">',
        f'<link rel="canonical" href="{config.BASE_URL}{here}">',
    ]
    if path != "404.html":
        head += [f'<link rel="alternate" hreflang="{other}" href="{config.BASE_URL}{site_path(other, path)}">'
                 for other in LANGS]
        head.append(f'<link rel="alternate" hreflang="x-default" href="{config.BASE_URL}{path}">')
    head += [
        f'<meta property="og:title" content="{_txt(title, lang)}">',
        f'<meta property="og:description" content="{_txt(description, lang)}">',
        '<meta property="og:type" content="website">',
        f'<meta property="og:locale" content="{LOCALE[lang]}">',
        f'<meta property="og:url" content="{config.BASE_URL}{here}">',
        f'<meta property="og:image" content="{config.BASE_URL}{img}">',
        '<meta name="twitter:card" content="summary_large_image">',
        '<meta name="theme-color" content="#0f6e8c">',
        f'<link rel="icon" href="{S("static/favicon.svg")}" type="image/svg+xml">',
        f'<link rel="stylesheet" href="{S("static/site.css")}">',
    ]
    if lang == "ar":
        head.append(f'<link rel="stylesheet" href="{S("static/lang-ar.css")}">')
    if config.GSC_TOKEN:
        head.append(f'<meta name="google-site-verification" content="{escape(config.GSC_TOKEN)}">')
    data = list(jsonld or [])
    if crumbs:
        data.append({
            "@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": i + 1, "name": name, "item": config.BASE_URL + site_path(lang, p)}
                for i, (name, p) in enumerate(crumbs)
            ],
        })
    for d in data:
        head.append('<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False).replace("</", "<\\/") + "</script>")
    if config.ANALYTICS_TOKEN:
        head.append('<script defer src="https://static.cloudflareinsights.com/beacon.min.js" '
                    f"data-cf-beacon='{{\"token\": \"{escape(config.ANALYTICS_TOKEN)}\"}}'></script>")
    head.append("</head>")

    crumb_html = ""
    if crumbs:
        items = [f'<a href="{L(p)}">{_txt(n, lang)}</a>' for n, p in crumbs[:-1]]
        items.append(f'<span aria-current="page">{_txt(crumbs[-1][0], lang)}</span>')
        crumb_html = f'<nav class="crumbs" aria-label="{t(lang, "breadcrumb")}">' + t(lang, "crumb_sep").join(items) + "</nav>"

    header = (
        '<header class="site-header"><div class="wrap">'
        f'<a class="logo" href="{L("")}" aria-label="{t(lang, "home_aria")}">'
        '<svg class="logo-mark" viewBox="0 0 32 32" aria-hidden="true"><rect x="6" y="2" width="20" height="28" rx="4"/>'
        '<path d="M6 12h20M10 6v3M10 16v5"/><path class="tick" d="M14 21l3 3 6-7"/></svg>'
        f'<span{"" if lang == "en" else " lang=\"en\" dir=\"ltr\""}>Keep <em>or</em> Toss</span></a>'
        f'<a class="header-cta" href="{L("")}#check">{t(lang, "check_a_food")}</a>'
        f'{switcher(path, lang, absolute) if path != "404.html" else ""}'
        f'{_menu(ctx, L)}'
        "</div></header>"
    )
    used = {f.category for f in ctx.get("foods_by_slug", {}).values()}
    cats = " · ".join(f'<a href="{L(url_for("category", c))}">{escape(category_name(lang, c))}</a>'
                      for c in config.CATEGORIES if c in used)
    footer = (
        '<footer class="site-footer"><div class="wrap">'
        f'<p class="cats">{cats}</p>'
        f'<p><a href="{L("about/")}">{t(lang, "about")}</a> · <a href="{L("sources/")}">{t(lang, "sources")}</a> · '
        f'<a href="{L("privacy/")}">{t(lang, "privacy")}</a> · <a href="{config.decoder_url(lang)}">{t(lang, "decoder")}</a></p>'
        f'<p class="small">{t(lang, "disclaimer")}</p>'
        "</div></footer>"
    )
    # close the menu on Escape or a click outside it (the menu itself works without this)
    footer += ("<script>document.addEventListener('click',e=>{const m=document.querySelector('details.menu[open]');"
               "if(m&&!m.contains(e.target))m.open=false});document.addEventListener('keydown',e=>{if(e.key!=='Escape')return;"
               "const m=document.querySelector('details.menu[open]');if(m){m.open=false;m.querySelector('summary').focus()}})</script>")
    body_open = f'<body class="theme-{theme}">' if theme else "<body>"
    if side == "home":  # the homepage lays out its own two columns (see render_home)
        page = f'<div class="wrap with-side home">{crumb_html}\n<main>\n{body}\n</main></div>'
    elif side is None:
        page = f'<div class="wrap">{crumb_html}\n<main>\n{body}\n</main></div>'
    else:
        body, aside = _side(body, side, L, lang)
        page = (f'<div class="wrap with-side">{crumb_html}\n<div class="layout"><main>\n{body}\n</main>\n'
                f"{aside}</div></div>")
    return "\n".join(head) + f"\n{body_open}\n{header}\n{page}\n{footer}\n</body>\n</html>\n"


_H2 = re.compile(r"<h2>(.*?)</h2>", re.S)


def _side(body: str, side: dict, L, lang: str = "en") -> tuple[str, str]:
    """Side column for wide screens: page card, checker, more links, and a pinned contents list.
    Headings get ids so the contents list can link to them. Hidden on narrow screens by site.css."""
    toc, seen = [], set()

    def add_id(m):
        text = re.sub(r"<[^>]+>", "", m.group(1)).strip()
        sid = re.sub(r"[\W_]+", "-", text.lower()).strip("-")[:48] or "section"
        while sid in seen:
            sid += "-2"
        seen.add(sid)
        toc.append((sid, text))
        return f'<h2 id="{sid}">{m.group(1)}</h2>'

    body = _H2.sub(add_id, body)
    boxes = [side.get("card", "")]
    boxes.append(f'<div class="side-box side-check"><p class="side-h">{t(lang, "check_a_food")}</p>'
                 f"<p>{t(lang, 'side_check_text')}</p>"
                 f'<a class="button" href="{L("")}#check">{t(lang, "open_checker")}</a></div>')
    more = side.get("more")
    if more and more[1]:
        items = "".join(f'<li><a href="{L(p)}">{_txt(n, lang)}</a></li>' for p, n in more[1])
        boxes.append(f'<nav class="side-box side-more" aria-label="{_txt(more[0], lang)}">'
                     f'<p class="side-h">{_txt(more[0], lang)}</p><ul>{items}</ul></nav>')
    stick = []
    if len(toc) >= 2:
        stick.append(f'<nav class="side-box side-toc" aria-label="{t(lang, "on_this_page")}"><p class="side-h">{t(lang, "on_this_page")}</p><ol>'
                     + "".join(f'<li><a href="#{i}">{t_}</a></li>' for i, t_ in toc) + "</ol></nav>")
    stick.append(f'<a class="side-box side-bridge" href="{config.decoder_url(lang)}"><span aria-hidden="true">🔍</span>'
                 f"<span><b>{t(lang, 'decoder')}</b><small>{_decoder_blurb(lang)}</small></span></a>")
    aside = (f'<aside class="side" aria-label="{t(lang, "more_on_kot")}"><div class="side-in">' + "".join(boxes)
             + '<div class="side-stick">' + "".join(stick) + "</div></div></aside>")
    return body, aside


def _decoder_blurb(lang: str) -> str:
    blurb = t(lang, "decoder_blurb")
    return blurb if lang == "en" else f"{blurb} {t(lang, 'decoder_note')}"


def _sources_html(sources, lang: str = "en") -> str:
    items = "".join(f'<li><a href="{escape(s.url)}" rel="noopener" lang="en" dir="ltr">{escape(s.publisher)}: {escape(s.title)}</a></li>'
                    if lang != "en" else
                    f'<li><a href="{escape(s.url)}" rel="noopener">{escape(s.publisher)}: {escape(s.title)}</a></li>'
                    for s in sources)
    note = f'<p class="small">{t(lang, "sources_in_english")}</p>' if lang != "en" else ""
    return f'<section class="sources"><h2>{t(lang, "sources")}</h2>{note}<ul>{items}</ul></section>'


def _disclaimer(lang: str = "en") -> str:
    return f'<p class="disclaimer">{t(lang, "disclaimer")}</p>'


def _related_html(path: str, links: list[tuple[str, str]], lang: str = "en") -> str:
    if not links:
        return ""
    items = "".join(f'<li><a href="{rel(path, p)}">{_txt(n, lang)}</a></li>' for p, n in links)
    return f'<section class="related"><h2>{t(lang, "related")}</h2><ul>{items}</ul></section>'


def _list(items: list[str], lang: str = "en") -> str:
    return "<ul>" + "".join(f"<li>{expand(i, lang)}</li>" for i in items) + "</ul>"


def _decoder_link(lang: str) -> str:
    return f'<a href="{config.decoder_url(lang)}">{t(lang, "decoder_link")}</a>'


# ---------- pages ----------

def render_food(food: Food, ctx: dict) -> str:
    lang = _lang(ctx)
    path = url_for("food", food.slug)
    rows = []
    for place in config.PLACES:
        if place not in food.storage:
            continue
        s = food.storage[place]
        cls = "place" + (" not-rec" if s is None else "")
        tag = f'<span class="tag">{t(lang, "best_quality")}</span>' if place == "freezer" and s is not None else ""
        note = f'<span class="note">{expand(s.note, lang)}</span>' if s is not None and s.note else ""
        rows.append(f'<li class="{cls}" data-place="{place}">{ICONS[place]}'
                    f'<span class="place-name">{place_name(lang, place)}</span>'
                    f'<span class="time">{span_text(s, lang)}</span>{tag}{note}</li>')
    answer = (f'<section class="answer" aria-label="{t(lang, "how_long_aria")}"><ul class="times">{"".join(rows)}</ul></section>')

    links = [_path_of(r, ctx) for r in food.related]
    links += [(url_for("leftout", lo.slug), lo.question)
              for lo in ctx["leftout_by_slug"].values() if lo.food == food.slug]

    q_bad, q_store, q_mistake, q_freeze = (t(lang, "q_bad"), t(lang, "q_store"), t(lang, "q_mistake"), t(lang, "q_freeze"))
    food_word = escape(food.name.lower()) if lang == "en" else escape(food.name)
    body = "\n".join([
        f"<h1>{_txt(food.question, lang)}</h1>",
        answer,
        f'<p class="why">{expand(food.why, lang)}</p>',
        _page_art(food.slug, ctx),
        f'<p class="cta"><a class="button" href="{rel(path, "")}?food={food.slug}#check">{t(lang, "check_my", food=food_word)}</a></p>',
        f"<section><h2>{q_bad}</h2>{_list(food.spoiled_signs, lang)}</section>",
        f"<section><h2>{q_store}</h2>{_list(food.how_to_store, lang)}</section>",
        f"<section><h2>{q_mistake}</h2><p>{expand(food.common_mistake, lang)}</p></section>",
        f"<section><h2>{q_freeze}</h2><p>{expand(food.freezing, lang)}</p></section>",
        _related_html(path, links, lang),
        f'<aside class="bridge">{t(lang, "bridge_food", link=_decoder_link(lang))}</aside>',
        _sources_html(food.sources, lang),
        _disclaimer(lang),
    ])
    faq = {
        "@context": "https://schema.org", "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in [(food.question, "; ".join(f"{place_name(lang, p)}: {span_text(s, lang)}" for p, s in food.storage.items())),
                         (q_bad, " ".join(food.spoiled_signs)), (q_store, " ".join(food.how_to_store)),
                         (q_mistake, food.common_mistake), (q_freeze, food.freezing)]
        ],
    }
    faq_json = _INCH.sub(lambda m: fmt_inch(m.group(1), lang),
                         _TEMP.sub(lambda m: fmt_temp(int(m.group(1)), lang), json.dumps(faq, ensure_ascii=False)))
    faq_text = json.loads(fr_typo(faq_json) if lang == "fr" else faq_json)
    crumbs = [(t(lang, "home"), ""), (category_name(lang, food.category), url_for("category", food.category)), (food.name, path)]
    glance = "".join(f'<li><span>{place_name(lang, p)}</span><b>{t(lang, "not_rec_lower") if st is None else span_text(st, lang)}</b></li>'
                     for p in config.PLACES if p in food.storage for st in [food.storage[p]])
    card = (f'<div class="side-box side-glance"><p class="side-h">{t(lang, "at_a_glance")}</p><p class="side-food">{_txt(food.name, lang)}</p>'
            f"<ul>{glance}</ul></div>")
    same = sorted((f for f in ctx["foods_by_slug"].values() if f.category == food.category and f.slug != food.slug),
                  key=lambda f: f.name)[:6]
    cat = category_name(lang, food.category)
    more = (t(lang, "more_in_cat", cat=cat.lower() if lang == "en" else cat), [(url_for("food", f.slug), f.name) for f in same])
    return shell(path, food.question, food.description, body, ctx, crumbs=crumbs, jsonld=[faq_text],
                 image_slug=food.slug, side={"card": card, "more": more})


def render_leftout(lo: LeftOut, ctx: dict) -> str:
    lang = _lang(ctx)
    path = url_for("leftout", lo.slug)
    cls, word = VERDICT[lo.verdict], t(lang, f"verdict_{lo.verdict}")
    food = ctx["foods_by_slug"][lo.food]
    food_word = escape(food.name.lower()) if lang == "en" else escape(food.name)
    body = "\n".join([
        f"<h1>{_txt(lo.question, lang)}</h1>",
        f'<section class="answer verdict verdict-{cls}" aria-label="{t(lang, "verdict")}"><p class="verdict-word">{word}</p>'
        f'<p class="verdict-line">{expand(lo.verdict_line, lang)}</p></section>',
        _page_art(lo.slug, ctx),
        f"<section><h2>{t(lang, 'q_risky')}</h2><p>{expand(lo.risk, lang)}</p></section>",
        f"<section><h2>{t(lang, 'q_next_time')}</h2>{_list(lo.next_time, lang)}</section>",
        f'<p class="cta"><a class="button" href="{rel(path, url_for("food", food.slug))}">{t(lang, "how_long_food", food=food_word)}</a></p>',
        _related_html(path, [_path_of(r, ctx) for r in lo.related], lang),
        _sources_html(lo.sources, lang),
        _disclaimer(lang),
    ])
    crumbs = [(t(lang, "home"), ""), (category_name(lang, food.category), url_for("category", food.category)), (lo.question, path)]
    card = (f'<div class="side-box side-verdict verdict-{cls}"><p class="side-h">{t(lang, "verdict")}</p>'
            f'<p class="side-word">{word}</p><p>{_txt(food.name, lang)}</p></div>')
    more = (t(lang, "related"), [_path_of(r, ctx) for r in lo.related][:6])
    return shell(path, lo.question, lo.description, body, ctx, crumbs=crumbs, image_slug=lo.slug,
                 side={"card": card, "more": more})


def render_guide(g: Guide, ctx: dict) -> str:
    lang = _lang(ctx)
    path = url_for("guide", g.slug)
    secs = []
    for s in g.sections:
        paras = "".join(f"<p>{expand(p, lang)}</p>" for p in s.paragraphs)
        bullets = _list(s.bullets, lang) if s.bullets else ""
        secs.append(f"<section><h2>{_txt(s.heading, lang)}</h2>{paras}{bullets}</section>")
    deco = ctx.get("art", {}).get(g.slug) if g.slug in config.THEMES else None
    body = "\n".join([
        *([f'<div class="page-deco" aria-hidden="true">{deco}</div>'] if deco else []),
        f"<h1>{_txt(g.title, lang)}</h1>",
        f'<section class="answer short-answer" aria-label="{t(lang, "short_answer")}"><p>{expand(g.answer, lang)}</p></section>',
        *secs,
        (f'<aside class="bridge">{t(lang, "bridge_guide", link=_decoder_link(lang))}</aside>' if g.kind == "bridge" else ""),
        _related_html(path, [_path_of(r, ctx) for r in g.related], lang),
        _sources_html(g.sources, lang),
        _disclaimer(lang),
    ])
    more = (t(lang, "related"), [_path_of(r, ctx) for r in g.related][:6])
    return shell(path, g.title, g.description, body, ctx, crumbs=[(t(lang, "home"), ""), (g.title, path)], image_slug=g.slug,
                 theme=config.THEMES.get(g.slug), side={"more": more})


def render_hub(category: str, foods: list[Food], ctx: dict) -> str:
    lang = _lang(ctx)
    path = url_for("category", category)
    name = category_name(lang, category)
    items = []
    for f in sorted(foods, key=lambda f: f.name):
        fridge = f.storage.get("fridge")
        hint = f' <span class="hint">{t(lang, "hint_fridge", span=span_text(fridge, lang))}</span>' if "fridge" in f.storage else ""
        items.append(f'<li><a href="{rel(path, url_for("food", f.slug))}">{_txt(f.name, lang)}</a>{hint}</li>')
    slugs = {f.slug for f in foods}
    los = [lo for lo in ctx["leftout_by_slug"].values() if lo.food in slugs]
    lo_html = ""
    if los:
        lo_html = f"<section><h2>{t(lang, 'left_out_q')}</h2><ul>" + "".join(
            f'<li><a href="{rel(path, url_for("leftout", lo.slug))}">{_txt(lo.question, lang)}</a></li>' for lo in los
        ) + "</ul></section>"
    title = t(lang, "hub_title", name=name)
    body = (f"<h1>{escape(title)}</h1>"
            f'<ul class="food-list">{"".join(items)}</ul>{lo_html}')
    desc = t(lang, "hub_desc", name=name.lower() if lang == "en" else name)
    others = [(url_for("category", c), category_name(lang, c)) for c in config.CATEGORIES
              if c != category and any(f.category == c for f in ctx["foods_by_slug"].values())]
    return shell(path, title, desc, body, ctx,
                 crumbs=[(t(lang, "home"), ""), (name, path)], image_slug=f"category-{category}",
                 side={"more": (t(lang, "other_categories"), others)})


def _hint(storage, lang: str = "en") -> str:
    """Short time hint for search results: the first place with a time."""
    for place in ("fridge", "pantry", "freezer", "counter"):
        span = storage.get(place)
        if span is not None:
            word = place if lang == "en" else place_name(lang, place).lower() if lang == "fr" else place_name(lang, place)
            return f"{word}: {span_text(span, lang)}" if lang != "fr" else fr_typo(f"{word} : {span_text(span, lang)}")
    return ""


def _search_items(ctx: dict) -> list[str]:
    """Every searchable thing on the site, as <li> rows: name, type badge, link. Pages rank above quick answers."""
    lang = _lang(ctx)
    rows = []  # (sort name, html)

    def row(name, key, kind, rank, href, extra="", food=""):
        data_food = f' data-food="{food}"' if food else ""
        rows.append((name.lower(), f'<li data-name="{escape(key.lower())}" data-type="{kind}" data-rank="{rank}">'
                                   f'<a class="r-name" href="{href}"{data_food}>{_txt(name, lang)}</a> '
                                   f'<span class="badge">{kind}</span>{extra}</li>'))

    for f in ctx["foods_by_slug"].values():
        row(f.name, f"{f.name} {f.question} {category_name(lang, f.category)}", t(lang, "badge_food"), 0, url_for("food", f.slug),
            f' <span class="hint">{escape(_hint(f.storage, lang))}</span>')
    for q in ctx.get("quick_by_slug", {}).values():
        row(q.name, f"{q.name} {category_name(lang, q.category)}", t(lang, "badge_quick"), 1, f"?food={q.slug}#check",
            f' <span class="hint">{escape(_hint(q.storage, lang))}</span>', food=q.slug)
    for lo in ctx["leftout_by_slug"].values():
        food = ctx["foods_by_slug"][lo.food].name
        row(lo.question, f"{lo.question} {food} {t(lang, 'key_leftout')}", t(lang, "badge_leftout"), 0,
            url_for("leftout", lo.slug))
    for g in ctx["guides_by_slug"].values():
        headings = " ".join(sec.heading for sec in g.sections)
        row(g.title, f"{g.title} {g.description} {headings}",
            t(lang, "badge_seasonal") if g.kind == "seasonal" else t(lang, "badge_guide"), 0, url_for("guide", g.slug))
    for c in config.CATEGORIES:
        if any(f.category == c for f in ctx["foods_by_slug"].values()):
            name = category_name(lang, c)
            row(t(lang, "all_guides", name=name), f"{name} {t(lang, 'key_category')}", t(lang, "badge_category"), 0,
                url_for("category", c))
    for kind, name, key in [("about", t(lang, "about_kot"), t(lang, "key_about")),
                            ("sources", t(lang, "sources"), t(lang, "key_sources")),
                            ("privacy", t(lang, "privacy"), t(lang, "key_privacy"))]:
        row(name, key, t(lang, "badge_info"), 0, url_for(kind))
    return [html for _, html in sorted(rows)]


def render_home(ctx: dict) -> str:
    lang = _lang(ctx)
    foods = sorted(ctx["foods_by_slug"].values(), key=lambda f: f.name)
    quick = ctx.get("quick_by_slug", {})
    n_foods = len(foods) + len(quick)
    used = [c for c in config.CATEGORIES if any(f.category == c for f in foods)]
    cats = "".join(f'<li><a href="{url_for("category", c)}">{escape(category_name(lang, c))}</a></li>' for c in used)
    items = _search_items(ctx)
    names = {**{f.slug: f.name for f in foods}, **{q.slug: q.name for q in quick.values()}}
    chips = "".join(f'<li><a class="chip" href="?food={slug}#check" data-food="{slug}">{_txt(names[slug], lang)}</a></li>'
                    for slug in config.POPULAR if slug in names)
    guides = "".join(f'<li><a href="{url_for("guide", g.slug)}">{_txt(g.title, lang)}</a></li>'
                     for g in ctx["guides_by_slug"].values())
    los = "".join(f'<li><a href="{url_for("leftout", lo.slug)}">{_txt(lo.question, lang)}</a></li>'
                  for lo in ctx["leftout_by_slug"].values())
    static = rel(site_path(lang, ""), "static/checker.js") if lang != "en" else "static/checker.js"
    body = "\n".join([
        f"<h1>{t(lang, 'home_h1')}</h1>",
        # two columns on wide screens (search list | checker and browse boxes); one column, same order, on phones
        '<div class="home-grid"><div class="home-main">',
        '<section class="finder" role="search">'
        f'<label class="search-label" for="food-search">{t(lang, "search_label", n=n_foods)}</label>'
        f'<input id="food-search" type="search" placeholder="{t(lang, "search_placeholder")}" autocomplete="off">'
        f'<p class="chips-label">{t(lang, "popular")}</p><ul class="chips">{chips}</ul>'
        '<p class="search-count" id="search-count" aria-live="polite"></p>'
        f'<ul class="food-list results" id="all-foods">{"".join(items)}</ul></section>',
        '</div><div class="home-aside">',
        f'<section class="answer checker" id="check" aria-label="{t(lang, "checker_aria")}">'
        f'<p class="lead">{t(lang, "checker_lead")}</p>'
        + ('<div class="checker-app" data-checker></div>' if lang == "en" else
           '<div class="checker-app" data-checker data-src="checker.json"></div>'
           '<script type="application/json" id="checker-i18n">'
           + json.dumps(i18n.checker_strings(lang), ensure_ascii=False).replace("</", "<\\/") + "</script>")
        +
        f'<noscript><p>{t(lang, "noscript")}</p></noscript>'
        "</section>",
        f'<section><h2>{t(lang, "full_guides")}</h2><ul class="cat-grid">{cats}</ul></section>',
        (f"<section><h2>{t(lang, 'left_out_q')}</h2><ul>{los}</ul></section>" if los else ""),
        (f"<section><h2>{t(lang, 'guides')}</h2><ul>{guides}</ul></section>" if guides else ""),
        f'<a class="home-bridge" href="{config.decoder_url(lang)}"><span aria-hidden="true">🔍</span>'
        f"<span><b>{t(lang, 'decoder')}</b><small>{_decoder_blurb(lang)}</small></span></a>",
        "</div></div>",
        _disclaimer(lang),
        f'<script type="module" src="{static}"></script>',
    ])
    desc = t(lang, "home_desc", n=n_foods)
    site = {"@context": "https://schema.org", "@type": "WebSite", "name": config.SITE_NAME,
            "url": config.BASE_URL + site_path(lang, ""), **({"inLanguage": lang} if lang != "en" else {})}
    return shell("", t(lang, "home_title"), desc, body, ctx, jsonld=[site], image_slug="default", side="home")


def render_static(kind: str, ctx: dict) -> str:
    lang = _lang(ctx)
    path = url_for(kind)
    if kind == "about":
        title, desc = t(lang, "about_kot"), t(lang, "about_desc")
        body = t(lang, "about_html", decoder=config.decoder_url(lang)) + f"<p>{t(lang, 'disclaimer')}</p>"
    elif kind == "sources":
        title, desc = t(lang, "sources"), t(lang, "sources_desc")
        attrs = ' lang="en" dir="ltr"' if lang != "en" else ""
        items = "".join(f'<li><a href="{escape(s.url)}" rel="noopener"{attrs}>{escape(s.publisher)}: {escape(s.title)}</a></li>'
                        for s in ctx["all_sources"])
        body = f"<h1>{t(lang, 'sources')}</h1><p>{t(lang, 'sources_intro')}</p><ul>{items}</ul>"
    else:
        title, desc = t(lang, "privacy"), t(lang, "privacy_desc")
        body = t(lang, "privacy_html")
    more = [(url_for(k), n) for k, n in [("about", t(lang, "about")), ("sources", t(lang, "sources")),
                                          ("privacy", t(lang, "privacy"))] if k != kind]
    more += [(url_for("guide", g.slug), g.title) for g in list(ctx["guides_by_slug"].values())[:4]]
    return shell(path, title, desc, body, ctx, crumbs=[(t(lang, "home"), ""), (title, path)],
                 side={"more": (t(lang, "more_on_kot"), more)})


def render_404(ctx: dict) -> str:
    """One 404 page for the whole site (GitHub Pages serves only the root one), with links to every language."""
    body = t("en", "not_found_html", check=config.BASE_URL + "#check", home=config.BASE_URL)
    body += (f'<p lang="fr">{t("fr", "not_found")} : <a href="{config.BASE_URL}fr/">{t("fr", "home")}</a></p>'
             f'<p lang="ar" dir="rtl">{t("ar", "not_found")}: <a href="{config.BASE_URL}ar/">{t("ar", "home")}</a></p>')
    return shell("404.html", t("en", "not_found"), t("en", "not_found_desc"), body, ctx, absolute=True)
