/* ETA Atlas — EES-vs-ETIAS decision + when-to-apply planner.
   Pure functions are DOM-free and unit-tested (tests/guides.test.js).
   Facts are the ones already published on this site, checked 8 Dec 2026:
   EES live at Schengen borders since 10 Apr 2026, free, at the border;
   ETIAS not in operation, no launch date announced, €20 when it opens. */
(function (global) {
  "use strict";

  /* situation: 'eu' | 'visa-free' | 'visa-required'
     dest: 'schengen' | 'cyprus' */
  function eesEtias(situation, dest) {
    if (!situation || !dest) return null;
    if (situation === "eu") {
      return { headline: "Neither EES nor ETIAS applies to you",
        ees: "No — EU/EEA/Swiss passport holders are not registered in the EES.",
        etias: "No — ETIAS is only for visa-free visitors from outside Europe.",
        today: "Travel on your passport or ID card as usual. Nothing to apply for, nothing to pay." };
    }
    if (dest === "cyprus") {
      if (situation === "visa-free") {
        return { headline: "No EES in Cyprus — ETIAS will apply there one day, but not today",
          ees: "No — Cyprus is not in the Schengen area, so there is no EES registration.",
          etias: "In future — Cyprus is one of the 30 ETIAS countries. ETIAS is not in operation and no launch date has been announced.",
          today: "Nothing to apply for and nothing to pay today. Anyone selling you an ETIAS now is not official." };
      }
      return { headline: "A visa, not ETIAS — and no EES in Cyprus",
        ees: "No — Cyprus is not in the Schengen area, so there is no EES registration.",
        etias: "No — ETIAS is only for visa-free visitors. It never replaces a visa.",
        today: "Apply for the visa your nationality needs through the official channel. Pay nobody for ETIAS." };
    }
    /* Schengen destination */
    if (situation === "visa-free") {
      return { headline: "EES at the border today — ETIAS online one day, not yet",
        ees: "Yes — since 10 April 2026 your photo, fingerprints and entry/exit dates are recorded at the Schengen border. It is free and happens at the booth; there is no form to fill in before you travel.",
        etias: "Not yet — ETIAS is not in operation and no launch date has been announced. When it opens it will cost €20 (free under 18 and over 70) and last 3 years.",
        today: "Book and travel as before; allow a little extra time at the border for EES registration. Pay nothing for ETIAS — there is nothing to buy." };
    }
    return { headline: "Your visa + EES at the border — never ETIAS",
      ees: "Yes — short-stay visitors who need a visa are registered in the EES at the Schengen border: photo, fingerprints, entry and exit dates. It is free.",
      etias: "No — ETIAS is only for visa-free visitors. If your nationality needs a Schengen visa, ETIAS will never be an alternative to it.",
      today: "Apply for your Schengen visa through the official channel, then expect EES registration when you arrive. Pay nobody for ETIAS." };
  }

  /* Processing guidance exactly as published on each system guide
     (build.py SYSTEMS "processing", checked 8 Dec 2026). */
  var PROCESSING = {
    "etias": "Not open yet — nobody can apply today",
    "ees": "Happens at the border booth on your first entry",
    "uk-eta": "Usually minutes; GOV.UK advises applying at least 3 working days ahead",
    "esta": "Usually minutes; CBP advises applying at least 72 hours before departure",
    "canada-eta": "Most are approved by email within minutes",
    "australia-eta": "Usually granted quickly; apply before you book travel",
    "nzeta": "Allow 72 hours",
    "k-eta": "Usually within 72 hours",
    "eta-il": "Usually 24–72 hours; PIBA advises applying at least 72 hours before booking travel"
  };
  var NAMES = { "etias": "ETIAS", "ees": "EES", "uk-eta": "UK ETA", "esta": "ESTA",
    "canada-eta": "Canada eTA", "australia-eta": "Australia ETA", "nzeta": "NZeTA",
    "k-eta": "K-ETA", "eta-il": "ETA-IL" };

  var api = { eesEtias: eesEtias, PROCESSING: PROCESSING, NAMES: NAMES };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  global.EtaGuides = api;

  if (typeof document === "undefined") return;
  function $(id) { return document.getElementById(id); }
  function esc(s) { return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;"); }

  function initEes() {
    var sit = $("ee-situation"), dest = $("ee-dest"), box = $("ee-result");
    if (!sit || !dest || !box) return;
    function render() {
      var r = eesEtias(sit.value, dest.value);
      if (!r) {
        box.innerHTML = '<div class="verdict info"><h3>Pick your passport situation and destination</h3>' +
          "<p>Your answer — EES, ETIAS, both or neither — appears here instantly.</p></div>";
        return;
      }
      box.innerHTML = '<div class="verdict ok"><h3>' + esc(r.headline) + "</h3>" +
        "<p><strong>EES:</strong> " + esc(r.ees) + "</p>" +
        "<p><strong>ETIAS:</strong> " + esc(r.etias) + "</p>" +
        "<p><strong>What to do today:</strong> " + esc(r.today) + "</p></div>";
    }
    sit.addEventListener("change", render);
    dest.addEventListener("change", render);
    render();
  }

  function initWhen() {
    var sys = $("wa-system"), date = $("wa-date"), box = $("wa-result");
    if (!sys || !date || !box) return;
    function render() {
      var slug = sys.value;
      if (!slug) {
        box.innerHTML = '<div class="verdict info"><h3>Pick an authorisation and your travel date</h3>' +
          "<p>We show the official processing guidance and, where the government publishes a lead time, your apply-by date.</p></div>";
        return;
      }
      var name = NAMES[slug], proc = PROCESSING[slug], extra = "";
      if (slug === "etias") {
        extra = "<p><strong>Do not apply — and do not pay anyone.</strong> ETIAS is not in operation and no launch date has been announced; the EU will confirm the start several months in advance.</p>";
      } else if (slug === "ees") {
        extra = "<p><strong>There is no application.</strong> EES registration happens free at the Schengen border. Just allow a little extra time on your first entry.</p>";
      } else if (date.value && global.EtaApplyBy) {
        if (global.EtaApplyBy.isPastDate(date.value)) {
          extra = "<p><strong>That travel date is in the past</strong> — pick your real departure date.</p>";
        } else {
          var by = global.EtaApplyBy.applyByFor(slug, ["need"], date.value);
          if (by) {
            extra = "<p><strong>Apply by " + esc(global.EtaApplyBy.formatLong(by)) + "</strong> for travel on " +
              esc(global.EtaApplyBy.formatLong(date.value)) + " — " +
              esc(global.EtaApplyBy.windowLabel(slug).toLowerCase()) +
              ". Applying earlier is always safer: a refusal or a document request needs time to fix.</p>";
          } else {
            extra = "<p>This government publishes no fixed lead time anchored to your travel date, so we invent none. " +
              "Apply as soon as your trip is planned — and before booking anything non-refundable where the guidance above says so.</p>";
          }
        }
      } else {
        extra = "<p>Add your travel date to see your apply-by date where the government publishes a lead time.</p>";
      }
      box.innerHTML = '<div class="verdict warn"><h3>' + esc(name) + ": how long approval takes</h3>" +
        "<p>" + esc(proc) + ".</p>" + extra +
        '<p>Full guide: <a href="/systems/' + slug + '/">' + esc(name) + " — fee, validity &amp; official site</a>. " +
        'General information only — confirm on the official site.</p></div>';
    }
    sys.addEventListener("change", render);
    date.addEventListener("input", render);
    date.addEventListener("change", render);
    render();
  }

  function init() { initEes(); initWhen(); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})(typeof window !== "undefined" ? window : globalThis);
