/* Own-result tests: copy checklist must match on-screen verdict exactly. */
const assert = require("assert");
const { verdict, checklist } = require("../assets/js/without-eta.js");
const uk = { slug:"uk-eta", name:"UK ETA", dest:"United Kingdom", live:true, fee:"£20",
  processing:"Usually minutes; GOV.UK advises applying at least 3 working days ahead",
  official:"https://www.gov.uk/guidance/apply-for-an-electronic-travel-authorisation-eta",
  official_label:"gov.uk", visa_url:"https://www.gov.uk/check-uk-visa" };
const etias = { slug:"etias", name:"ETIAS", dest:"Europe — 30 countries", live:false,
  fee:"€20 (free for under-18s and over-70s)", processing:"Not open yet",
  official:"https://travel-europe.europa.eu/etias", official_label:"travel-europe.europa.eu", visa_url:"" };
let n = 0;
for (const stage of ["not-applied","airport","transit","refused"]) {
  const v = verdict(uk, stage), c = checklist(uk, stage);
  assert(v.headline && v.steps.length >= 3, stage);
  assert(c.includes(v.headline), "copy=headline " + stage);
  v.steps.forEach(s => assert(c.includes(s), "copy=step " + stage));
  n++;
}
assert(verdict(uk,"airport").headline.includes("cannot override")); n++;
assert(verdict(uk,"refused").steps.join(" ").includes("gov.uk/check-uk-visa")); n++;
assert(verdict(etias,"not-applied").headline.includes("not in operation")); n++;
assert(!checklist(etias,"airport").includes("Apply now")); n++;
assert.strictEqual(verdict(null,"airport"), null); n++;
console.log("without-eta: " + n + "/" + n + " passed");
