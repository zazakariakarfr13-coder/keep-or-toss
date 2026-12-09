import { test } from "node:test";
import assert from "node:assert/strict";
import { entryFor, matchFoods, matchItems, placesFor, spanText, verdict } from "../../static/checker.js";

const rice = {
  slug: "cooked-rice", name: "Cooked rice", category: "leftovers",
  places: {
    fridge: { min: 3, max: 4, unit: "days", maxHours: 96, basis: "safety", note: "" },
    freezer: { min: 1, max: 2, unit: "months", maxHours: 1440, basis: "quality", note: "" },
    counter: { min: 0, max: 2, unit: "hours", maxHours: 2, basis: "safety", note: "" },
  },
};
const chicken = {
  slug: "raw-chicken", name: "Raw chicken", category: "meat",
  places: { fridge: { min: 1, max: 2, unit: "days", maxHours: 48, basis: "safety", note: "" }, counter: null },
};

test("day 1 fridge is keep", () => {
  assert.equal(verdict(rice, "fridge", 24).verdict, "keep");
});

test("boundary day is use-today", () => {
  assert.equal(verdict(rice, "fridge", 80).verdict, "use-today");
  assert.equal(verdict(rice, "fridge", 96).verdict, "use-today");
});

test("past max is toss", () => {
  assert.equal(verdict(rice, "fridge", 97).verdict, "toss");
});

test("freezer past max keeps with quality note", () => {
  const v = verdict(rice, "freezer", 2000);
  assert.equal(v.verdict, "keep");
  assert.match(v.reason, /taste and texture fade/);
});

test("counter within 2h is use-today, after is toss", () => {
  assert.equal(verdict(rice, "counter", 1).verdict, "use-today");
  assert.equal(verdict(rice, "counter", 3).verdict, "toss");
});

test("future or missing date gives no verdict", () => {
  assert.equal(verdict(rice, "fridge", -5).verdict, null);
  assert.equal(verdict(rice, "fridge", NaN).verdict, null);
  assert.match(verdict(rice, "fridge", undefined).reason, /Pick when it was opened or cooked/);
});

test("every food offers all four places", () => {
  assert.deepEqual(placesFor(chicken), ["fridge", "freezer", "pantry", "counter"]);
});

test("not-recommended counter is toss", () => {
  const v = verdict(chicken, "counter", 1);
  assert.equal(v.verdict, "toss");
  assert.match(v.reason, /Not recommended/);
});

test("pantry with no time shares the counter's answer", () => {
  assert.equal(verdict(chicken, "pantry", 1).verdict, "toss");
  assert.equal(verdict(rice, "pantry", 1).verdict, "use-today");
  assert.equal(entryFor(rice, "pantry").shared, true);
  assert.equal(entryFor(rice, "counter").shared, false);
});

test("place with no data explains and points to a better place", () => {
  const v = verdict(chicken, "freezer", 24);
  assert.equal(v.verdict, null);
  assert.match(v.reason, /no safe time for raw chicken in the freezer\. Keep it in the fridge instead: it lasts 1–2 days there\./);
});

test("freezing not recommended is not a toss", () => {
  const avocado = { name: "Avocado", places: { fridge: { min: 3, max: 4, unit: "days", maxHours: 96 }, freezer: null } };
  const v = verdict(avocado, "freezer", 24);
  assert.equal(v.verdict, null);
  assert.match(v.reason, /Freezing is not recommended for avocado\. It stays safe/);
});

test("spanText handles years and singular units", () => {
  assert.equal(spanText({ min: 1, max: 2, unit: "years" }), "1–2 years");
  assert.equal(spanText({ min: 1, max: 1, unit: "years" }), "1 year");
  assert.equal(spanText({ min: 6, max: 6, unit: "months" }), "6 months");
});

test("pantry with years works in verdict", () => {
  const honey = { slug: "honey", name: "Honey", places: { pantry: { min: 2, max: 2, unit: "years", maxHours: 17520 } } };
  assert.equal(verdict(honey, "pantry", 24 * 30).verdict, "keep");
});

test("matchFoods ranks words that start with the query first, and limits results", () => {
  const names = ["Pineapple", "Apples", "Apple cider (fresh)", "Grapes", "Applesauce (jar)"];
  assert.deepEqual(matchFoods(names, "apple", 3), ["Apple cider (fresh)", "Apples", "Applesauce (jar)"]);
  assert.deepEqual(matchFoods(names, "", 3), []);
  assert.deepEqual(matchFoods(names, "zzz", 3), []);
  assert.ok(matchFoods(names, "apple", 10).includes("Pineapple"));
});

test("matchItems searches names and keywords, pages before quick answers", () => {
  const items = [
    { name: "White rice (uncooked)", key: "white rice (uncooked)", rank: 1 },
    { name: "Cooked rice", key: "cooked rice how long does cooked rice last", rank: 0 },
    { name: "Rice left out overnight", key: "rice left out overnight is it safe", rank: 0 },
    { name: "Ketchup", key: "ketchup", rank: 1 },
  ];
  assert.deepEqual(matchItems(items, "rice", 10).map((i) => i.name),
    ["Rice left out overnight", "Cooked rice", "White rice (uncooked)"]);
  assert.deepEqual(matchItems(items, "overnight", 10).map((i) => i.name), ["Rice left out overnight"]);
  assert.deepEqual(matchItems(items, "  ", 10), []);
});

test("a full guide whose name contains the word beats a quick answer that starts with it", () => {
  const items = [
    { name: "Rice milk", key: "rice milk", rank: 1 },
    { name: "Cooked rice", key: "cooked rice", rank: 0 },
  ];
  assert.deepEqual(matchItems(items, "rice", 10).map((i) => i.name), ["Cooked rice", "Rice milk"]);
});
