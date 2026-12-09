import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { fold, matchFoods, matchItems, setStrings, spanText, verdict } from "../../static/checker.js";

const load = (lang) => JSON.parse(readFileSync(new URL(`./strings.${lang}.json`, import.meta.url), "utf8"));
const FR = load("fr");
const AR = load("ar");

const rice = (text) => ({
  slug: "cooked-rice", name: text.name, category: "leftovers",
  places: {
    fridge: { min: 3, max: 4, unit: "days", maxHours: 96, basis: "safety", note: "", text: text.fridge },
    counter: { min: 0, max: 2, unit: "hours", maxHours: 2, basis: "safety", note: "", text: text.counter },
  },
});

test("fold strips French accents and ligatures", () => {
  assert.equal(fold("Œufs Pâtes Crème"), "oeufs pates creme");
});

test("fold evens out Arabic letter forms", () => {
  assert.equal(fold("الأرز"), fold("الارز"));
  assert.equal(fold("دجاجة"), fold("دجاجه"));
  assert.equal(fold("مُطبوخ"), "مطبوخ");
});

test("french search ignores accents", () => {
  assert.deepEqual(matchFoods(["Œufs", "Pâtes cuites", "Poulet cru"], "oeuf", 5), ["Œufs"]);
  assert.deepEqual(matchFoods(["Pâtes cuites"], "pates", 5), ["Pâtes cuites"]);
  assert.deepEqual(matchFoods(["Poulet cru"], "cru", 5), ["Poulet cru"]);
});

test("arabic search finds words with or without the article", () => {
  assert.deepEqual(matchFoods(["البيض", "الأرز المطبوخ", "الدجاج النيء"], "بيض", 5), ["البيض"]);
  assert.deepEqual(matchFoods(["الأرز المطبوخ"], "ارز", 5), ["الأرز المطبوخ"]);
  assert.deepEqual(matchFoods(["الأرز المطبوخ"], "مطبوخ", 5), ["الأرز المطبوخ"]);
  const items = [{ name: "الأرز المطبوخ", key: "الأرز المطبوخ بقايا", rank: 0 }];
  assert.equal(matchItems(items, "بقايا", 5).length, 1);
});

test("spanText uses the text made by the site generator", () => {
  setStrings(AR);
  assert.equal(spanText({ min: 3, max: 5, unit: "days", text: "من 3 إلى 5 أيام" }), "من 3 إلى 5 أيام");
  setStrings(null);
});

test("french verdicts", () => {
  setStrings(FR);
  const r = rice({ name: "Riz cuit", fridge: "3 à 4 jours", counter: "jusqu’à 2 heures" });
  assert.match(verdict(r, "fridge", 24).reason, /Bon à manger.*3 à 4 jours au réfrigérateur/);
  assert.match(verdict(r, "fridge", 200).reason, /Jetez-le/);
  assert.match(verdict(r, "counter", 3).reason, /Jetez-le/);
  assert.match(verdict(r, "fridge", undefined).reason, /Indiquez/);
  assert.match(verdict(r, "freezer", 1).reason, /Nos sources ne donnent pas de durée sûre.*Gardez-le plutôt au réfrigérateur/);
  setStrings(null);
});

test("arabic verdicts", () => {
  setStrings(AR);
  const r = rice({ name: "الأرز المطبوخ", fridge: "من 3 إلى 4 أيام", counter: "حتى ساعتين" });
  assert.match(verdict(r, "fridge", 24).reason, /من 3 إلى 4 أيام في الثلاجة/);
  assert.match(verdict(r, "fridge", 200).reason, /تخلّص منه/);
  assert.match(verdict(r, "freezer", 1).reason, /لا تذكر مصادرنا مدة آمنة.*احفظه في الثلاجة بدلًا من ذلك: يدوم هناك من 3 إلى 4 أيام/);
  assert.match(verdict({ ...r, places: { ...r.places, counter: null } }, "pantry", 1).reason, /غير مستحسن/);
  setStrings(null);
});

test("english stays the default", () => {
  setStrings(null);
  assert.equal(spanText({ min: 3, max: 5, unit: "days" }), "3–5 days");
  const r = rice({ name: "Cooked rice" });
  assert.match(verdict(r, "fridge", 24).reason, /^Fine to eat\. It lasts 3–4 days in the fridge\.$/);
});
