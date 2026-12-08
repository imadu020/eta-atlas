/* Tests for ETA Atlas Schengen 90/180 calculator
   (assets/js/tools.js — Schengen section only).
   Run: node tests/schengen.test.js

   Expected breach counts are computed independently below (a separate
   reimplementation of the 90/180 rolling-window rule), not copied from
   the code under test, and are also pinned to the hand-worked values in
   REVIEW_8DEC.md / the Phase 2 brief. */
"use strict";
const assert = require("assert");
const fs = require("fs");
const vm = require("vm");

const code = fs.readFileSync(__dirname + "/../assets/js/tools.js", "utf8");

/* ---------------------------------------------------------- DOM stub
   Minimal stub for the Schengen section only: sg-result, sg-rows,
   sg-add, sg-entry, sg-exit. Scam / passport sections get null from
   getElementById and are skipped by tools.js. */
function makeEl(id) {
  return {
    id: id || "", value: "", innerHTML: "", className: "", listeners: {},
    addEventListener: function (t, f) { (this.listeners[t] = this.listeners[t] || []).push(f); },
    fire: function (t) { (this.listeners[t] || []).slice().forEach(function (f) { f({}); }); },
    querySelector: function () { return null; },
    querySelectorAll: function () { return []; }
  };
}
function makeRow(rowsBox) {
  const sgIn = makeEl(), sgOut = makeEl(), btn = makeEl();
  const row = {
    className: "", _html: "", listeners: {},
    addEventListener: function (t, f) { (this.listeners[t] = this.listeners[t] || []).push(f); },
    querySelector: function (sel) {
      if (sel === ".sg-in") return sgIn;
      if (sel === ".sg-out") return sgOut;
      if (sel === ".row-x") return btn;
      return null;
    },
    remove: function () {
      const i = rowsBox._children.indexOf(this);
      if (i >= 0) rowsBox._children.splice(i, 1);
    }
  };
  Object.defineProperty(row, "innerHTML", {
    get: function () { return this._html; },
    set: function (v) { this._html = v; }
  });
  return row;
}
function createEnv() {
  const els = {};
  const sgResult = makeEl("sg-result");
  const sgRows = makeEl("sg-rows");
  sgRows._children = [];
  sgRows.appendChild = function (r) { this._children.push(r); };
  sgRows.querySelectorAll = function (sel) {
    return sel === ".tool-row" ? this._children.slice() : [];
  };
  const sgAdd = makeEl("sg-add"), sgEntry = makeEl("sg-entry"), sgExit = makeEl("sg-exit");
  els["sg-result"] = sgResult; els["sg-rows"] = sgRows;
  els["sg-add"] = sgAdd; els["sg-entry"] = sgEntry; els["sg-exit"] = sgExit;
  const documentStub = {
    getElementById: function (id) { return els[id] || null; },
    createElement: function () { return makeRow(sgRows); }
  };
  const sandbox = { document: documentStub, console: console, URL: URL };
  vm.createContext(sandbox);
  vm.runInContext(code, sandbox);
  return {
    sgRows: sgRows, sgAdd: sgAdd, sgEntry: sgEntry, sgExit: sgExit, sgResult: sgResult,
    run: function (pastTrips, entry, exit) {
      while (this.sgRows._children.length < pastTrips.length) this.sgAdd.fire("click");
      pastTrips.forEach((tr, i) => {
        const r = this.sgRows._children[i];
        r.querySelector(".sg-in").value = tr[0];
        r.querySelector(".sg-out").value = tr[1];
      });
      this.sgEntry.value = entry || "";
      this.sgExit.value = exit || "";
      this.sgEntry.fire("change"); // triggers calc()
      return this.sgResult.innerHTML;
    }
  };
}

/* --------------------------------------- independent reimplementation */
function dayNum(v) {
  const p = v.split("-");
  return Date.UTC(+p[0], +p[1] - 1, +p[2]) / 86400000;
}
function fmt(day) {
  return new Date(day * 86400000).toLocaleDateString("en-GB",
    { day: "numeric", month: "short", year: "numeric", timeZone: "UTC" });
}
function independent(pastTrips, entry, exit) {
  const days = new Set();
  pastTrips.forEach(function (tr) {
    for (let d = dayNum(tr[0]); d <= dayNum(tr[1]); d++) days.add(d);
  });
  for (let d = dayNum(entry); d <= dayNum(exit); d++) days.add(d);
  let firstBad = null, countAtFirstBad = 0, peak = 0;
  for (let d = dayNum(entry); d <= dayNum(exit); d++) {
    let n = 0;
    for (let t = d - 179; t <= d; t++) if (days.has(t)) n++;
    if (n > peak) peak = n;
    if (n > 90 && firstBad === null) { firstBad = d; countAtFirstBad = n; }
  }
  return { firstBad: firstBad, firstBadStr: firstBad === null ? null : fmt(firstBad), countAtFirstBad: countAtFirstBad, peak: peak };
}
function breachFrom(html) {
  const m = html.match(/On ([^<]+) you would be at <strong>(\d+) days<\/strong> in the 180 days ending that day/);
  assert.ok(m, "breach message has the required shape: " + html);
  return { date: m[1], count: parseInt(m[2], 10) };
}

let passed = 0;
function t(name, fn) { fn(); passed++; console.log("ok - " + name); }

t("breach: 100-day trip, no past trips — count at breach is 91, not peak 100", () => {
  const exp = independent([], "2027-01-01", "2027-04-10");
  assert.strictEqual(exp.firstBadStr, "1 Apr 2027");
  assert.strictEqual(exp.countAtFirstBad, 91);
  assert.strictEqual(exp.peak, 100);
  const html = createEnv().run([], "2027-01-01", "2027-04-10");
  assert.ok(html.includes('class="verdict bad"'), "bad verdict");
  assert.ok(html.includes("This trip breaks the 90/180 rule"), "breaks wording");
  const got = breachFrom(html);
  assert.strictEqual(got.date, "1 Apr 2027");
  assert.strictEqual(got.count, 91, "message reports count on breach day");
  assert.strictEqual(got.count, exp.countAtFirstBad);
  assert.ok(html.includes("(later in the trip it reaches 100 days)"), "higher later peak mentioned truthfully");
  assert.ok(!html.includes("you would be at <strong>100 days</strong>"), "peak no longer shown as breach-day count");
});

t("breach: past 90 days + planned 1-10 Jan 2027 — count at breach is 91, not peak 100", () => {
  const past = [["2026-09-17", "2026-12-15"]];
  const exp = independent(past, "2027-01-01", "2027-01-10");
  assert.strictEqual(exp.firstBadStr, "1 Jan 2027");
  assert.strictEqual(exp.countAtFirstBad, 91);
  assert.strictEqual(exp.peak, 100);
  const html = createEnv().run(past, "2027-01-01", "2027-01-10");
  const got = breachFrom(html);
  assert.strictEqual(got.date, "1 Jan 2027");
  assert.strictEqual(got.count, 91);
  assert.strictEqual(got.count, exp.countAtFirstBad);
  assert.ok(html.includes("(later in the trip it reaches 100 days)"));
});

t("breach: day-91 simple case 1 Jan-1 Apr 2027 — breach 1 Apr, count 91", () => {
  const exp = independent([], "2027-01-01", "2027-04-01");
  assert.strictEqual(exp.firstBadStr, "1 Apr 2027");
  assert.strictEqual(exp.countAtFirstBad, 91);
  assert.strictEqual(exp.peak, 91);
  const html = createEnv().run([], "2027-01-01", "2027-04-01");
  const got = breachFrom(html);
  assert.strictEqual(got.date, "1 Apr 2027");
  assert.strictEqual(got.count, 91);
  assert.ok(!html.includes("later in the trip"), "no later-peak clause when peak == breach count");
});

t("legal: exactly-90 trip is OK with peak 90 (output byte-identical to pre-fix)", () => {
  const html = createEnv().run([], "2027-01-01", "2027-03-31");
  assert.strictEqual(html,
    '<div class="verdict ok"><h3>✓ This trip is within the 90/180 rule</h3>' +
    '<p>1 Jan 2027 → 31 Mar 2027 is 90 day(s). At its heaviest point the rolling 180-day count reaches ' +
    '<strong>90 of 90 days</strong>, so the trip complies — as long as the past trips above are complete.</p></div>');
});

t("longest-stay mode: past 60 days, entry 1 Feb 2027, no exit — 30 days, last legal day 2 Mar 2027", () => {
  const html = createEnv().run([["2026-11-17", "2027-01-15"]], "2027-02-01", "");
  assert.ok(html.includes("you can stay 30 day(s)"), "30 days: " + html);
  assert.ok(html.includes("2 Mar 2027"), "last legal day 2 Mar 2027");
  assert.strictEqual(html,
    '<div class="verdict ok"><h3>✓ From 1 Feb 2027 you can stay 30 day(s)</h3>' +
    '<p>Your last legal day in Schengen on this trip is <strong>2 Mar 2027</strong> — you must leave by the end of that day. ' +
    'Add a planned exit date above to test a specific trip instead.</p></div>');
});

t("validation: planned exit before entry warns and does not fall back to longest-stay", () => {
  const html = createEnv().run([], "2027-02-10", "2027-02-01");
  assert.ok(html.includes('class="verdict warn"'), "warn verdict: " + html);
  assert.ok(html.includes("exit is before entry — check the dates"), "same-style warning wording: " + html);
  assert.ok(!html.includes("you can stay"), "no longest-stay fallback");
  assert.ok(!html.includes("within the 90/180 rule"), "no legal-trip verdict");
});

console.log("\n" + passed + " schengen tests passed");
