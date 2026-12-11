/* Trip-cost calculator tests — node tests/trip-cost.test.js
   Own-result cases: the numbers a family would act on. */
"use strict";
const assert = require("assert");
const { compute, checklistText } = require("../assets/js/trip-cost.js");
let n = 0;
function eq(actual, expected, msg) { assert.deepStrictEqual(actual, expected, msg); n++; console.log("ok - " + msg); }

// Family of 4 (2 adults, 2 kids): UK ETA + ESTA — everyone pays both.
let r = compute(["uk-eta", "esta"], { adult: 2, under18: 2, over70: 0 });
eq(r.travellers, 4, "family of 4 counted");
eq(r.lines.map(l => l.totalText), ["£80", "US$162.48"], "4x UK ETA £80, 4x ESTA US$162.48");
eq(r.totals.map(t => t.text), ["£80", "US$162.48"], "currencies kept separate, never added");

// ETIAS age exemption + future bucket: 2 adults, 1 child, 1 over-70.
r = compute(["etias", "ees"], { adult: 2, under18: 1, over70: 1 });
eq(r.lines[0].paying, 2, "ETIAS: only 18-70 pay");
eq(r.lines[0].totalText, "€40", "ETIAS future line €40");
eq(r.futureTotals.map(t => t.text), ["€40"], "ETIAS is future, not payable today");
eq(r.totals.map(t => t.text), ["€0"], "EES free line is the only payable total");

// NZeTA channel + Australia eVisitor route.
r = compute(["nzeta"], { adult: 1 }, { nzetaChannel: "app" });
eq(r.lines[0].totalText, "NZ$117", "NZeTA app total incl IVL");
r = compute(["nzeta"], { adult: 1 }, { nzetaChannel: "web" });
eq(r.lines[0].totalText, "NZ$123", "NZeTA web total incl IVL");
r = compute(["australia-eta"], { adult: 3 }, { australiaRoute: "evisitor" });
eq(r.lines[0].totalText, "AUD 0", "eVisitor route free");
r = compute(["australia-eta"], { adult: 3 }, { australiaRoute: "eta" });
eq(r.lines[0].totalText, "AUD 60", "Australia ETA 3 x AUD 20");

// K-ETA thousands formatting; duplicates and junk input are safe.
r = compute(["k-eta", "k-eta", "bogus"], { adult: 2 });
eq(r.lines.length, 1, "duplicate/unknown stops ignored");
eq(r.lines[0].totalText, "₩20,000", "K-ETA formatted with separator");
r = compute(["uk-eta"], { adult: -5, under18: "x", over70: 999 });
eq(r.travellers, 20, "counts clamped/sanitised");
r = compute([], { adult: 2 });
eq([r.lines.length, r.totals.length], [0, 0], "no stops, no totals");

// Checklist text carries the same numbers the screen shows.
r = compute(["uk-eta", "etias"], { adult: 2, under18: 1 });
const text = checklistText(r);
assert(text.includes("UK ETA: £20 x 3 paying = £60"), "checklist UK line"); n++;
assert(text.includes("FUTURE — not payable today"), "checklist flags ETIAS future"); n++;
assert(text.includes("no exchange rate applied"), "checklist honesty line"); n++;
console.log("ok - checklist matches screen numbers");
console.log(`\n${n}/${n} trip-cost tests passed`);
