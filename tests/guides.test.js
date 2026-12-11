/* Guides tests — node tests/guides.test.js (EES/ETIAS matrix + apply-by reuse) */
"use strict";
const assert = require("assert");
const { eesEtias, PROCESSING } = require("../assets/js/guides.js");
const applyBy = require("../assets/js/apply-by.js");
let n = 0;
function has(text, needle, msg) { assert(text.includes(needle), msg + " :: " + text); n++; console.log("ok - " + msg); }

let r = eesEtias("visa-free", "schengen");
has(r.headline, "EES at the border today", "visa-free Schengen: EES now");
has(r.etias, "not in operation", "visa-free Schengen: ETIAS not yet");
has(r.today, "Pay nothing for ETIAS", "visa-free Schengen: pay nothing today");

r = eesEtias("visa-required", "schengen");
has(r.headline, "never ETIAS", "visa-required Schengen: visa + EES, never ETIAS");
has(r.ees, "registered in the EES", "visa-required still EES-registered");

r = eesEtias("eu", "schengen");
has(r.headline, "Neither", "EU passport: neither system");
r = eesEtias("eu", "cyprus");
has(r.headline, "Neither", "EU passport in Cyprus: neither system");

r = eesEtias("visa-free", "cyprus");
has(r.ees, "no EES registration", "Cyprus: no EES");
has(r.etias, "30 ETIAS countries", "Cyprus: future ETIAS country");
r = eesEtias("visa-required", "cyprus");
has(r.headline, "A visa, not ETIAS", "visa-required Cyprus: visa route");

assert.strictEqual(eesEtias("", "schengen"), null, "no situation, no verdict"); n++;
assert.strictEqual(eesEtias("visa-free", ""), null, "no destination, no verdict"); n++;
console.log("ok - placeholders give no verdict");

// Processing table covers all nine systems, matching build.py wording.
assert.strictEqual(Object.keys(PROCESSING).length, 9, "9 systems"); n++;
has(PROCESSING["uk-eta"], "3 working days", "UK ETA guidance");
has(PROCESSING["esta"], "72 hours", "ESTA guidance");

// When-to-apply planner reuses the homepage apply-by maths exactly:
// ESTA travel Fri 2027-01-15 -> apply by Tue 2027-01-12 (72h).
assert.strictEqual(applyBy.applyByFor("esta", ["need"], "2027-01-15"), "2027-01-12"); n++;
console.log("ok - ESTA apply-by = travel minus 72h");
// UK ETA: travel Mon 2027-01-18 -> 3 working days back = Wed 2027-01-13.
assert.strictEqual(applyBy.applyByFor("uk-eta", ["need"], "2027-01-18"), "2027-01-13"); n++;
console.log("ok - UK ETA apply-by skips the weekend");
// Canada has no published travel-anchored window: no invented date.
assert.strictEqual(applyBy.applyByFor("canada-eta", ["need"], "2027-01-15"), null); n++;
console.log("ok - Canada: no invented lead time");
console.log(`\n${n}/${n} guides tests passed`);
