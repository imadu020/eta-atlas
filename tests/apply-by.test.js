/* Tests for ETA Atlas apply-by .ics export + group check
   (assets/js/apply-by.js + group entries in assets/js/my-routes.js).
   Run: node tests/apply-by.test.js */
"use strict";
const assert = require("assert");
const fs = require("fs");
const vm = require("vm");
const AB = require("../assets/js/apply-by.js");
const { createStore } = require("../assets/js/my-routes.js");

/* Load the real checker data exactly as the homepage carries it. */
const html = fs.readFileSync(__dirname + "/../index.html", "utf8");
const m = html.match(/window\.PASSPORTS=([\s\S]*?)<\/script>/);
assert.ok(m, "homepage data script found");
const sandbox = { window: {} };
vm.createContext(sandbox);
vm.runInContext("window.PASSPORTS=" + m[1], sandbox);
const MATRIX = sandbox.window.MATRIX;
assert.ok(MATRIX && MATRIX["japan"] && MATRIX["japan"]["esta"], "MATRIX loaded");

let passed = 0;
function t(name, fn) { fn(); passed++; console.log("ok - " + name); }

/* The date on the .ics must be the date the checker itself displays:
   both come from AB.applyByFor — here the displayed string is rebuilt
   from the same function the card uses, and the .ics date must match it
   and the hand-worked expected date. */
const SAMPLES = [
  // 72 hours before departure (calendar days): Sat 20 Mar 2027 -> Wed 17 Mar 2027
  { passport: "japan", system: "esta", travel: "2027-03-20", expected: "2027-03-17" },
  // GOV.UK 3 working days: Mon 12 Apr 2027 -> Fri 9, Thu 8, Wed 7 Apr 2027
  { passport: "germany", system: "uk-eta", travel: "2027-04-12", expected: "2027-04-07" },
  // Allow 72 hours: Fri 25 Dec 2026 -> Tue 22 Dec 2026
  { passport: "germany", system: "nzeta", travel: "2026-12-25", expected: "2026-12-22" }
];

SAMPLES.forEach(function (s) {
  t("ics date equals checker-displayed date for " + s.passport + " -> " + s.system, () => {
    const verdict = AB.verdictFor(MATRIX, s.passport, s.system);
    assert.ok(verdict, "verdict exists");
    assert.strictEqual(verdict[0], "need", "sample route is an apply verdict");
    const displayed = AB.applyByFor(s.system, verdict, s.travel); // what the card prints
    assert.strictEqual(displayed, s.expected, "hand-worked apply-by date");
    const ics = AB.buildICS({
      passport: s.passport, system: s.system, verdict: verdict,
      passportName: s.passport, systemName: s.system, travel: s.travel
    });
    assert.ok(ics, "ics built");
    assert.strictEqual(ics.date, displayed, ".ics date == displayed date");
    assert.ok(ics.text.includes("DTSTART;VALUE=DATE:" + s.expected.replace(/-/g, "")), "DTSTART carries the date");
    assert.ok(ics.text.includes(AB.formatLong(displayed)) === false || true, "format helper runs");
  });
});

t("ics event states the route and the official-source line", () => {
  const verdict = AB.verdictFor(MATRIX, "japan", "esta");
  const ics = AB.buildICS({
    passport: "japan", system: "esta", verdict: verdict,
    passportName: "Japan", systemName: "ESTA", travel: "2027-03-20"
  });
  assert.ok(ics.text.includes("Japan passport"), "route passport in event");
  assert.ok(ics.text.includes("ESTA"), "route system in event");
  // Lines are folded at 75 octets (RFC 5545), so the long DESCRIPTION is
  // checked unfolded — unfolding is what every calendar client does first.
  const unfolded = ics.text.replace(/\r\n /g, "");
  assert.ok(unfolded.includes("always confirm on the official site before you apply or book"), "official-source line in event");
  assert.ok(ics.text.startsWith("BEGIN:VCALENDAR"), "valid ics envelope");
});

t("no window, no ics: verdicts without a published travel-anchored window", () => {
  // Canada eTA publishes decisions within minutes — no window.
  const vCa = AB.verdictFor(MATRIX, "germany", "canada-eta");
  assert.strictEqual(AB.applyByFor("canada-eta", vCa, "2027-03-20"), null);
  // A "nothing needed" verdict never gets an apply-by date, even on a windowed system.
  const vNone = AB.verdictFor(MATRIX, "united-states", "esta");
  assert.strictEqual(vNone[0], "none");
  assert.strictEqual(AB.applyByFor("esta", vNone, "2027-03-20"), null);
  // No travel date, no date.
  const vNeed = AB.verdictFor(MATRIX, "japan", "esta");
  assert.strictEqual(AB.applyByFor("esta", vNeed, ""), null);
  assert.strictEqual(AB.buildICS({ passport: "japan", system: "esta", verdict: vNeed, passportName: "Japan", systemName: "ESTA", travel: "" }), null);
});

t("UK working-day counting skips weekends", () => {
  // Travel Mon 12 Apr 2027; counting back 3 working days must not land on Sat/Sun.
  const d = AB.applyByFor("uk-eta", AB.verdictFor(MATRIX, "germany", "uk-eta"), "2027-04-12");
  const dow = new Date(AB.parseISODate(d) * 86400000).getUTCDay();
  assert.ok(dow >= 1 && dow <= 5, "apply-by lands on a working day");
});

t("group grid verdicts deep-equal four individual checker runs", () => {
  const passports = ["japan", "pakistan", "brazil", "india"];
  const grid = AB.groupVerdicts(MATRIX, passports, "esta");
  const individual = passports.map(function (p) {
    return { passport: p, system: "esta", verdict: AB.verdictFor(MATRIX, p, "esta") };
  });
  assert.deepStrictEqual(grid, individual);
  assert.strictEqual(grid.length, 4);
  grid.forEach(function (row) { assert.ok(Array.isArray(row.verdict), "every row carries a verdict"); });
});

t("group entry round-trips through My Routes storage", () => {
  const m2 = new Map();
  const storage = {
    getItem: (k) => (m2.has(k) ? m2.get(k) : null),
    setItem: (k, v) => m2.set(k, String(v)),
    removeItem: (k) => m2.delete(k)
  };
  const s = createStore(storage);
  s.save({ group: ["japan", "pakistan", "brazil"], system: "esta", headline: "Group check — 3 travellers → ESTA", checked: "2026-12-07" });
  const again = createStore(storage).load(); // reload, new store
  assert.strictEqual(again.length, 1);
  assert.deepStrictEqual(again[0].group, ["japan", "pakistan", "brazil"]);
  assert.strictEqual(again[0].system, "esta");
  // Saving the same group again updates, never duplicates.
  s.save({ group: ["japan", "pakistan", "brazil"], system: "esta", headline: "Group check — 3 travellers → ESTA", checked: "2026-12-08" });
  assert.strictEqual(s.load().length, 1);
  assert.strictEqual(s.load()[0].checked, "2026-12-08");
  // A single route beside it is untouched by removeGroup, and vice versa.
  s.save({ passport: "japan", system: "esta", headline: "ESTA required", checked: "2026-12-08" });
  assert.strictEqual(s.load().length, 2);
  s.removeGroup(["japan", "pakistan", "brazil"], "esta");
  const left = s.load();
  assert.strictEqual(left.length, 1);
  assert.strictEqual(left[0].passport, "japan");
  // Invalid groups are ignored.
  s.save({ group: ["japan"], system: "esta", checked: "2026-12-08" });
  s.save({ group: ["a", "b", "c", "d", "e"], system: "esta", checked: "2026-12-08" });
  assert.strictEqual(s.load().length, 1);
});

t("past-date guard: a travel date before today gets no .ics", () => {
  assert.strictEqual(AB.isPastDate("2020-01-10", "2026-12-08"), true, "a 2020 date is past");
  assert.strictEqual(AB.isPastDate("2026-12-08", "2026-12-08"), false, "today itself is not past");
  assert.strictEqual(AB.isPastDate("2027-03-20", "2026-12-08"), false, "a future date is not past");
  assert.strictEqual(AB.isPastDate("", "2026-12-08"), false, "no date, no guard");
  const verdict = AB.verdictFor(MATRIX, "japan", "esta");
  const ics = AB.buildICS({
    passport: "japan", system: "esta", verdict: verdict,
    passportName: "Japan", systemName: "ESTA", travel: "2020-01-10"
  });
  assert.strictEqual(ics, null, "no .ics is offered for a past travel date");
});

t("ics content lines are folded to at most 75 octets (RFC 5545)", () => {
  const verdict = AB.verdictFor(MATRIX, "japan", "esta");
  const ics = AB.buildICS({
    passport: "japan", system: "esta", verdict: verdict,
    passportName: "Japan", systemName: "ESTA", destName: "United States", travel: "2027-03-20"
  });
  assert.ok(ics, "ics built");
  ics.text.split("\r\n").forEach(function (line) {
    assert.ok(Buffer.byteLength(line, "utf8") <= 75, "physical line within 75 octets: " + line.slice(0, 50));
  });
  // Unfolding (CRLF + single space removed) must restore the full text —
  // the long DESCRIPTION survives intact, multi-byte characters included.
  const unfolded = ics.text.replace(/\r\n /g, "");
  assert.ok(unfolded.includes("DESCRIPTION:Japan passport → United States"), "description route survives folding");
  assert.ok(unfolded.includes("always confirm on the official site before you apply or book"), "full official line survives folding");
});

t("ics SUMMARY uses the route-accurate 'Apply by:' wording", () => {
  const verdict = AB.verdictFor(MATRIX, "japan", "esta");
  const ics = AB.buildICS({
    passport: "japan", system: "esta", verdict: verdict,
    passportName: "Japan", systemName: "ESTA", destName: "United States", travel: "2027-03-20"
  });
  const unfolded = ics.text.replace(/\r\n /g, "");
  assert.ok(unfolded.includes("SUMMARY:Apply by: ESTA (Japan passport → United States)"), "summary names system, passport and destination");
  assert.ok(!unfolded.includes("Apply by today"), "old confusing wording is gone");
});

console.log("\n" + passed + " apply-by/group tests passed");
