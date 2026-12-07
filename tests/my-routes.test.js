/* Persistence tests for ETA Atlas "My routes" (assets/js/my-routes.js).
   Run: node tests/my-routes.test.js */
"use strict";
const assert = require("assert");
const { createStore, KEY } = require("../assets/js/my-routes.js");

function fakeStorage() {
  const m = new Map();
  return {
    getItem: (k) => (m.has(k) ? m.get(k) : null),
    setItem: (k, v) => m.set(k, String(v)),
    removeItem: (k) => m.delete(k),
    _map: m,
  };
}

let passed = 0;
function t(name, fn) { fn(); passed++; console.log("ok - " + name); }

t("starts empty", () => {
  assert.deepStrictEqual(createStore(fakeStorage()).load(), []);
});

t("save then load round-trips a route", () => {
  const s = createStore(fakeStorage());
  s.save({ passport: "pakistan", system: "uk-eta", headline: "UK visa required", checked: "2026-12-07" });
  const routes = s.load();
  assert.strictEqual(routes.length, 1);
  assert.strictEqual(routes[0].passport, "pakistan");
  assert.strictEqual(routes[0].system, "uk-eta");
  assert.strictEqual(routes[0].checked, "2026-12-07");
});

t("routes survive a reload (new store, same storage)", () => {
  const storage = fakeStorage();
  createStore(storage).save({ passport: "japan", system: "esta", headline: "ESTA required", checked: "2026-12-01" });
  const again = createStore(storage).load();
  assert.strictEqual(again.length, 1);
  assert.strictEqual(again[0].passport, "japan");
  assert.ok(storage._map.has(KEY));
});

t("saving the same route again updates it instead of duplicating", () => {
  const s = createStore(fakeStorage());
  s.save({ passport: "japan", system: "esta", headline: "ESTA required", checked: "2026-12-01" });
  s.save({ passport: "japan", system: "esta", headline: "ESTA required", checked: "2026-12-07" });
  const routes = s.load();
  assert.strictEqual(routes.length, 1);
  assert.strictEqual(routes[0].checked, "2026-12-07");
});

t("newest saved route comes first", () => {
  const s = createStore(fakeStorage());
  s.save({ passport: "japan", system: "esta", headline: "A", checked: "2026-12-01" });
  s.save({ passport: "japan", system: "uk-eta", headline: "B", checked: "2026-12-02" });
  assert.strictEqual(s.load()[0].system, "uk-eta");
});

t("remove deletes only the named route", () => {
  const s = createStore(fakeStorage());
  s.save({ passport: "japan", system: "esta", headline: "A", checked: "2026-12-01" });
  s.save({ passport: "japan", system: "uk-eta", headline: "B", checked: "2026-12-02" });
  s.remove("japan", "esta");
  const routes = s.load();
  assert.strictEqual(routes.length, 1);
  assert.strictEqual(routes[0].system, "uk-eta");
});

t("clear empties the list and the storage key", () => {
  const storage = fakeStorage();
  const s = createStore(storage);
  s.save({ passport: "japan", system: "esta", headline: "A", checked: "2026-12-01" });
  s.clear();
  assert.deepStrictEqual(s.load(), []);
  assert.ok(!storage._map.has(KEY));
});

t("corrupt or non-list stored data loads as empty, never throws", () => {
  const storage = fakeStorage();
  storage.setItem(KEY, "{not json");
  assert.deepStrictEqual(createStore(storage).load(), []);
  storage.setItem(KEY, JSON.stringify({ nope: true }));
  assert.deepStrictEqual(createStore(storage).load(), []);
  storage.setItem(KEY, JSON.stringify([{ passport: 5 }, { passport: "japan", system: "esta", checked: "2026-12-01" }]));
  const routes = createStore(storage).load();
  assert.strictEqual(routes.length, 1);
  assert.strictEqual(routes[0].passport, "japan");
});

t("invalid saves are ignored", () => {
  const s = createStore(fakeStorage());
  s.save({ passport: "", system: "esta", checked: "2026-12-01" });
  s.save({ passport: "japan", system: "esta", checked: "07/12/2026" });
  s.save(null);
  assert.deepStrictEqual(s.load(), []);
});

t("list is capped at 30 routes", () => {
  const s = createStore(fakeStorage());
  for (let i = 0; i < 35; i++) {
    s.save({ passport: "p" + i, system: "esta", headline: "A", checked: "2026-12-01" });
  }
  assert.strictEqual(s.load().length, 30);
});

t("a storage backend that throws still never breaks the checker", () => {
  const bad = { getItem() { throw new Error("blocked"); }, setItem() { throw new Error("blocked"); }, removeItem() { throw new Error("blocked"); } };
  const s = createStore(bad);
  assert.deepStrictEqual(s.load(), []);
  s.save({ passport: "japan", system: "esta", checked: "2026-12-01" }); // must not throw
  assert.deepStrictEqual(s.load(), []); // nothing could be persisted, so nothing loads
  assert.deepStrictEqual(s.clear(), []);
});

console.log("\n" + passed + " persistence tests passed");
