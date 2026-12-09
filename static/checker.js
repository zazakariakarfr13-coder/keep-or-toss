// "Is it still OK?" checker. Pure logic first (tested with node --test), DOM wiring after.
// Words come from a JSON block on the page (#checker-i18n, made by kot/i18n.py); English is built in.

const UNIT_HOURS = { hours: 1, days: 24, weeks: 168, months: 720, years: 8760 };

const EN = {
  lang: "en", lower_names: true,
  pick_age: "Pick when it was opened or cooked.",
  not_rec: "Not recommended: {food} should not be kept {place_in}.{better}",
  better: " Store it in the fridge instead.",
  frozen_ok: "Safe while frozen. Best quality within {span}.",
  frozen_late: "Still safe while frozen; taste and texture fade after {span}.",
  short_ok: "Eat it now or put it in the fridge. It is only safe {place_in} for {span}.",
  short_late: "It has been out longer than {span}. Germs can grow without any smell or sign. Throw it out.",
  fine: "Fine to eat. It lasts {span} {place_in}.",
  end: "It is at the end of its safe time ({span} {place_in}). Eat it today or toss it.",
  too_long: "It has been longer than {span} {place_in}. Throw it out, even if it looks fine.",
  word_keep: "✓ KEEP", word_today: "⏱ USE TODAY", word_toss: "✕ TOSS",
  choose_food: "Choose a food…", food: "Food", where_kept: "Where is it kept?",
  when_opened: "When was it opened or cooked?", unit: "Unit", age_placeholder: "e.g. 3",
  ago: { hours: "hours ago", days: "days ago", weeks: "weeks ago", months: "months ago" },
  everything_about: "Everything about {food} →", source: "Source: {source}.",
  results_one: "1 result.", results_many: "{n} results.", results_top: "Top 40 results.",
  no_match: "No match. Try a simpler word, like “chicken” or “cheese”.",
  freeze_no: "Freezing is not recommended for {food}. It stays safe, but the taste and texture suffer.{better}",
  no_data: "Our sources give no safe time for {food} {place_in}.{instead}",
  use_instead: " Keep it {place_in} instead: it lasts {span} there.",
  same_room: "Pantry and counter are both room temperature, so the same time applies.",
  places: { fridge: "Fridge", freezer: "Freezer", pantry: "Pantry", counter: "Counter" },
  place_in: { fridge: "in the fridge", freezer: "in the freezer", pantry: "in the pantry", counter: "on the counter" },
  categories: {}, not_rec_span: "Not recommended",
};
let S = EN;

export function setStrings(s) { S = s ? { ...EN, ...s } : EN; }

const fill = (tpl, vals) => tpl.replace(/\{(\w+)\}/g, (m, k) => (k in vals ? vals[k] : m));

// Lowercase, drop French accents and Arabic short vowels, and even out letter forms, so "oeuf" finds
// "Œufs" and "ارز" finds "الأرز". Arabic words also lose a leading "ال" (the).
export function fold(text) {
  return String(text).toLowerCase()
    .replace(/œ/g, "oe").replace(/æ/g, "ae")
    .normalize("NFD").replace(/[̀-ͯ]/g, "").normalize("NFC")
    .replace(/[ً-ْٰـ]/g, "")
    .replace(/[أإآٱ]/g, "ا").replace(/ة/g, "ه").replace(/ى/g, "ي")
    .replace(/(^|[^\p{L}\p{N}])ال(?=\p{L}{2})/gu, "$1");
}

const words = (s) => s.split(/[^\p{L}\p{N}]+/u);

export function matchItems(items, query, limit) {
  // items: [{name, key, rank}]; name matches beat keyword matches; pages (rank 0) beat quick answers (rank 1).
  const q = fold(query.trim());
  if (!q) return [];
  const scored = [];
  for (const it of items) {
    const n = fold(it.name);
    const k = fold(it.key || it.name);
    let score = -1;
    if (n.startsWith(q)) score = 0;
    else if (words(n).some((w) => w.startsWith(q))) score = 1;
    else if (n.includes(q)) score = 2;
    else if (words(k).some((w) => w.startsWith(q))) score = 3;
    // quick answers (rank 1) sit 1.5 steps lower, so a guide with the word in its name comes first
    if (score >= 0) scored.push([score + (it.rank ? 1.5 : 0), it]);
  }
  scored.sort((a, b) => a[0] - b[0] || a[1].name.localeCompare(b[1].name));
  return scored.slice(0, limit).map((x) => x[1]);
}

export function matchFoods(names, query, limit) {
  const q = fold(query.trim());
  if (!q) return [];
  const scored = [];
  for (const name of names) {
    const n = fold(name);
    let score = -1;
    if (n.startsWith(q)) score = 0;
    else if (words(n).some((w) => w.startsWith(q))) score = 1;
    else if (n.includes(q)) score = 2;
    if (score >= 0) scored.push([score, name]);
  }
  scored.sort((a, b) => a[0] - b[0] || a[1].localeCompare(b[1]));
  return scored.slice(0, limit).map((x) => x[1]);
}

const PLACES = ["fridge", "freezer", "pantry", "counter"];
const ROOM = { pantry: "counter", counter: "pantry" }; // both room temperature

// Every food offers all four places; the verdict explains the ones without a stored time.
export function placesFor() {
  return PLACES;
}

// The stored time for a place. Pantry and counter share one when only one of them is known.
export function entryFor(food, place) {
  const s = food.places[place];
  if (s !== undefined || !ROOM[place]) return { s, shared: false };
  const other = food.places[ROOM[place]];
  return other === undefined ? { s: undefined, shared: false } : { s: other, shared: other !== null };
}

export function spanText(s) {
  if (s.text) return s.text; // made by the site generator in the page's language
  const unit = s.max === 1 ? s.unit.slice(0, -1) : s.unit;
  if (s.min === 0) return `up to ${s.max} ${unit}`;
  if (s.min === s.max) return `${s.max} ${unit}`;
  return `${s.min}–${s.max} ${unit}`;
}

export function verdict(food, place, ageHours) {
  if (typeof ageHours !== "number" || Number.isNaN(ageHours) || ageHours < 0) {
    return { verdict: null, reason: S.pick_age };
  }
  const foodName = S.lower_names ? food.name.toLowerCase() : food.name;
  const place_in = S.place_in[place] || place;
  const { s } = entryFor(food, place);
  if (s === null) {
    const better = food.places.fridge ? S.better : "";
    if (place === "freezer") return { verdict: null, reason: fill(S.freeze_no, { food: foodName, better }) };
    return { verdict: "toss", reason: fill(S.not_rec, { food: foodName, place_in, better }) };
  }
  if (!s) {
    const best = ["fridge", "pantry", "freezer", "counter"].find((p) => food.places[p]);
    const instead = best ? fill(S.use_instead, { place_in: S.place_in[best] || best, span: spanText(food.places[best]) }) : "";
    return { verdict: null, reason: fill(S.no_data, { food: foodName, place_in, instead }) };
  }
  const span = spanText(s);
  const v = { span, place_in };
  if (place === "freezer") {
    return { verdict: "keep", reason: fill(ageHours <= s.maxHours ? S.frozen_ok : S.frozen_late, v) };
  }
  if (s.maxHours <= 24) {
    if (ageHours <= s.maxHours) return { verdict: "use-today", reason: fill(S.short_ok, v) };
    return { verdict: "toss", reason: fill(S.short_late, v) };
  }
  if (ageHours <= s.maxHours - 24) return { verdict: "keep", reason: fill(S.fine, v) };
  if (ageHours <= s.maxHours) return { verdict: "use-today", reason: fill(S.end, v) };
  return { verdict: "toss", reason: fill(S.too_long, v) };
}

const WORD = () => ({ keep: ["keep", S.word_keep], "use-today": ["today", S.word_today], toss: ["toss", S.word_toss] });

function el(tag, attrs = {}, text = "") {
  const n = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs)) n.setAttribute(k, v);
  if (text) n.textContent = text;
  return n;
}

export async function initChecker(root) {
  const res = await fetch(root.dataset.src ? new URL(root.dataset.src, location.href) : new URL("../checker.json", import.meta.url));
  const foods = await res.json();
  const bySlug = Object.fromEntries(foods.map((f) => [f.slug, f]));

  const form = el("form", { class: "checker-form", novalidate: "" });
  const foodSel = el("select", { id: "ck-food" });
  foodSel.append(el("option", { value: "" }, S.choose_food));
  const groups = {};
  const sorted = S.lang === "en" ? foods : [...foods].sort((a, b) => a.name.localeCompare(b.name, S.lang));
  for (const f of sorted) {
    if (!groups[f.category]) {
      groups[f.category] = el("optgroup", { label: S.categories[f.category] || f.category[0].toUpperCase() + f.category.slice(1) });
      foodSel.append(groups[f.category]);
    }
    groups[f.category].append(el("option", { value: f.slug }, f.name));
  }
  const placeSel = el("select", { id: "ck-place" });
  const ageNum = el("input", { id: "ck-age", type: "number", min: "0", step: "1", inputmode: "numeric", placeholder: S.age_placeholder });
  const ageUnit = el("select", { id: "ck-unit", "aria-label": S.unit });
  for (const u of ["hours", "days", "weeks", "months"]) ageUnit.append(el("option", { value: u }, S.ago[u]));
  ageUnit.value = "days";

  const field = (label, forId, ...controls) => {
    const d = el("div");
    d.append(el("label", { for: forId }, label));
    if (controls.length > 1) {
      const row = el("div", { class: "age-row" });
      row.append(...controls);
      d.append(row);
    } else d.append(controls[0]);
    return d;
  };
  form.append(field(S.food, "ck-food", foodSel), field(S.where_kept, "ck-place", placeSel),
    field(S.when_opened, "ck-age", ageNum, ageUnit));
  const out = el("div", { class: "checker-result", "aria-live": "polite" });
  root.append(form, out);

  const fillPlaces = () => {
    const f = bySlug[foodSel.value];
    placeSel.replaceChildren();
    if (!f) return;
    for (const p of placesFor(f)) placeSel.append(el("option", { value: p }, S.places[p] || p));
  };
  const show = () => {
    out.replaceChildren();
    out.className = "checker-result";
    const f = bySlug[foodSel.value];
    if (!f || ageNum.value === "") return;
    const hours = Number(ageNum.value) * UNIT_HOURS[ageUnit.value];
    const v = verdict(f, placeSel.value, hours);
    if (!v.verdict) { out.append(el("p", {}, v.reason)); return; }
    const [cls, word] = WORD()[v.verdict];
    out.className = `checker-result verdict verdict-${cls}`;
    out.append(el("p", { class: "verdict-word" }, word), el("p", {}, v.reason));
    const { s, shared } = entryFor(f, placeSel.value);
    if (s?.note) out.append(el("p", { class: "note" }, s.note));
    if (shared) out.append(el("p", { class: "note" }, S.same_room));
    if (f.page) {
      out.append(el("p"));
      out.lastChild.append(el("a", { href: `food/${f.slug}/` }, fill(S.everything_about, { food: S.lower_names ? f.name.toLowerCase() : f.name })));
    } else {
      out.append(el("p", { class: "source" }, fill(S.source, { source: f.source })));
    }
  };
  foodSel.addEventListener("change", () => { fillPlaces(); show(); });
  for (const c of [placeSel, ageNum, ageUnit]) c.addEventListener("input", show);
  form.addEventListener("submit", (e) => { e.preventDefault(); show(); });

  const select = (slug) => {
    if (!bySlug[slug]) return;
    foodSel.value = slug;
    fillPlaces();
    show();
    history.replaceState(null, "", `?food=${slug}#check`);
    root.closest("section").scrollIntoView({ behavior: "smooth", block: "start" });
    (ageNum.value === "" ? ageNum : placeSel).focus({ preventScroll: true });
  };
  const pre = new URLSearchParams(location.search).get("food");
  if (pre && bySlug[pre]) { foodSel.value = pre; fillPlaces(); }
  return { select };
}

function initSearch(api) {
  const input = document.getElementById("food-search");
  const list = document.getElementById("all-foods");
  const count = document.getElementById("search-count");
  if (!input || !list) return;
  const items = [...list.children].map((li) => ({
    li, name: li.querySelector(".r-name").textContent, key: li.dataset.name, rank: Number(li.dataset.rank || 0),
  }));
  const render = () => {
    const hits = matchItems(items, input.value, 40);
    input.closest(".finder")?.classList.toggle("searching", input.value.trim() !== "");
    for (const it of items) it.li.hidden = true;
    for (const it of hits) { it.li.hidden = false; list.append(it.li); }
    if (count) {
      count.textContent = !input.value.trim() ? ""
        : hits.length ? (hits.length === 40 ? S.results_top : hits.length === 1 ? S.results_one : fill(S.results_many, { n: hits.length }))
        : S.no_match;
    }
  };
  render();
  input.addEventListener("input", render);
  input.addEventListener("keydown", (e) => {
    if (e.key !== "Enter") return;
    const first = items.find((it) => !it.li.hidden);
    if (first) { e.preventDefault(); first.li.querySelector(".r-name").click(); }
  });
  if (api) {
    document.addEventListener("click", (e) => {
      const a = e.target.closest("a[data-food]");
      if (!a) return;
      e.preventDefault();
      api.select(a.dataset.food);
    });
  }
}

if (typeof document !== "undefined") {
  const block = document.getElementById("checker-i18n");
  if (block) setStrings(JSON.parse(block.textContent));
  const root = document.querySelector("[data-checker]");
  if (root) initChecker(root).then(initSearch);
  else initSearch(null);
}
