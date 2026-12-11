/* ETA Atlas — family & multi-stop authorisation cost calculator.
   Pure compute() is DOM-free and unit-tested (tests/trip-cost.test.js).
   Fees are the official fees already published on this site, checked
   8 December 2026 (build.py SYSTEMS). Totals are kept per currency —
   no exchange rate is invented, so currencies are never added together.
   ETIAS is not in operation: its line is a FUTURE cost, never payable today. */
(function (global) {
  "use strict";
  var FEES = {
    "etias":         { name: "ETIAS (Europe)", currency: "EUR", symbol: "€", per: 20, future: true, exemptAges: true,
                       note: "Not in operation — nothing to pay today. When it opens: €20, free for under-18s and over-70s." },
    "ees":           { name: "EES (Schengen borders)", currency: "EUR", symbol: "€", per: 0,
                       note: "Free, at the border. Nothing to apply for." },
    "uk-eta":        { name: "UK ETA", currency: "GBP", symbol: "£", per: 20, note: "Per person, including children." },
    "esta":          { name: "ESTA (United States)", currency: "USD", symbol: "US$", per: 40.62,
                       note: "Per person. If refused you pay US$10.62 instead of US$40.62." },
    "canada-eta":    { name: "Canada eTA", currency: "CAD", symbol: "CA$", per: 7, note: "Per person, flying to or through Canada." },
    "australia-eta": { name: "Australia ETA / eVisitor", currency: "AUD", symbol: "AUD ", per: 20,
                       note: "AUD 20 app service charge for the ETA; the eVisitor is free for eligible passports." },
    "nzeta":         { name: "NZeTA + IVL (New Zealand)", currency: "NZD", symbol: "NZ$", per: 117, perWeb: 123,
                       note: "NZ$17 in the app (NZ$23 online) + NZ$100 IVL for most visitors." },
    "k-eta":         { name: "K-ETA (South Korea)", currency: "KRW", symbol: "₩", per: 10000,
                       note: "Per person. 22 countries are temporarily exempt until 31 Dec 2027 — check your passport page." },
    "eta-il":        { name: "ETA-IL (Israel)", currency: "ILS", symbol: "₪", per: 25, note: "Per person." }
  };

  function cleanCount(v) {
    var n = Math.floor(Number(v));
    if (!isFinite(n) || n < 0) return 0;
    return Math.min(n, 20);
  }
  function money(symbol, amount) {
    var rounded = Math.round(amount * 100) / 100;
    var text = (rounded % 1 === 0) ? String(rounded) : rounded.toFixed(2);
    if (rounded >= 1000) text = rounded.toLocaleString("en-GB", { maximumFractionDigits: 2 });
    return symbol + text;
  }

  /* selected: array of slugs. counts: {adult:18-70, under18, over70}.
     opts: {nzetaChannel:'app'|'web', australiaRoute:'eta'|'evisitor'} */
  function compute(selected, counts, opts) {
    opts = opts || {};
    var adult = cleanCount(counts && counts.adult);
    var under = cleanCount(counts && counts.under18);
    var over = cleanCount(counts && counts.over70);
    var travellers = adult + under + over;
    var lines = [], totals = {}, futureTotals = {};
    (selected || []).forEach(function (slug) {
      var f = FEES[slug];
      if (!f || lines.some(function (l) { return l.slug === slug; })) return;
      var per = f.per;
      if (slug === "nzeta" && opts.nzetaChannel === "web") per = f.perWeb;
      if (slug === "australia-eta" && opts.australiaRoute === "evisitor") per = 0;
      var paying = f.exemptAges ? adult : travellers;
      var total = Math.round(per * paying * 100) / 100;
      lines.push({ slug: slug, name: f.name, currency: f.currency, symbol: f.symbol,
                   per: per, paying: paying, travellers: travellers, total: total,
                   future: !!f.future, note: f.note,
                   perText: money(f.symbol, per), totalText: money(f.symbol, total) });
      var bucket = f.future ? futureTotals : totals;
      if (total > 0 || per === 0) {
        if (!bucket[f.currency]) bucket[f.currency] = { currency: f.currency, symbol: f.symbol, amount: 0 };
        bucket[f.currency].amount = Math.round((bucket[f.currency].amount + total) * 100) / 100;
      }
    });
    function finish(bucket) {
      return Object.keys(bucket).sort().map(function (k) {
        var b = bucket[k]; b.text = money(b.symbol, b.amount); return b;
      });
    }
    return { travellers: travellers, adult: adult, under18: under, over70: over,
             lines: lines, totals: finish(totals), futureTotals: finish(futureTotals) };
  }

  function checklistText(result) {
    var out = ["ETA Atlas — official authorisation costs for " + result.travellers +
               (result.travellers === 1 ? " traveller" : " travellers")];
    result.lines.forEach(function (l) {
      out.push("- " + l.name + ": " + l.perText + " x " + l.paying + " paying = " + l.totalText +
               (l.future ? " (FUTURE — not payable today)" : ""));
    });
    if (result.totals.length) out.push("Payable on official sites: " +
      result.totals.map(function (t) { return t.text; }).join(" + ") +
      " (currencies kept separate — no exchange rate applied)");
    out.push("Apply only on the official government sites linked at eta-atlas.pages.dev/official-links/");
    out.push("General information only, checked 8 December 2026 — confirm on the official site before you pay.");
    return out.join("\n");
  }

  var api = { FEES: FEES, compute: compute, checklistText: checklistText, money: money };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  global.EtaTripCost = api;

  if (typeof document === "undefined") return;
  function $(id) { return document.getElementById(id); }
  function esc(s) { return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;"); }
  function init() {
    var panel = $("tc-panel");
    if (!panel) return;
    var params = new URLSearchParams(location.search);
    if (params.get("systems")) {
      var wanted = params.get("systems").split(",");
      panel.querySelectorAll("input[name=tc-system]").forEach(function (cb) {
        cb.checked = wanted.indexOf(cb.value) !== -1;
      });
    }
    [["adult", "tc-adult"], ["under18", "tc-under"], ["over70", "tc-over"]].forEach(function (pair) {
      if (params.get(pair[0]) !== null) $(pair[1]).value = params.get(pair[0]);
    });
    if (params.get("nzeta") === "web") $("tc-nzeta").value = "web";
    if (params.get("au") === "evisitor") $("tc-au").value = "evisitor";

    function current() {
      var selected = [];
      panel.querySelectorAll("input[name=tc-system]:checked").forEach(function (cb) { selected.push(cb.value); });
      return compute(selected,
        { adult: $("tc-adult").value, under18: $("tc-under").value, over70: $("tc-over").value },
        { nzetaChannel: $("tc-nzeta").value, australiaRoute: $("tc-au").value });
    }
    function render() {
      var r = current(), box = $("tc-result");
      if (!r.lines.length || r.travellers === 0) {
        box.innerHTML = '<div class="verdict info"><h3>Pick your stops and travellers</h3>' +
          "<p>Tick every destination on this trip and enter how many people are travelling. " +
          "Your official-fee total appears here instantly — per currency, with nothing added by us.</p></div>";
        return;
      }
      var rows = r.lines.map(function (l) {
        return "<tr><td><strong>" + esc(l.name) + "</strong>" +
          (l.future ? ' <span class="chip chip-future">Not open yet</span>' : "") +
          '<br><span class="muted">' + esc(l.note) + "</span></td>" +
          "<td>" + l.perText + "</td><td>" + l.paying + " of " + l.travellers + "</td>" +
          "<td><strong>" + l.totalText + "</strong></td></tr>";
      }).join("");
      var payable = r.totals.length
        ? r.totals.map(function (t) { return t.text; }).join(" &nbsp;+&nbsp; ")
        : "Nothing to pay for the stops you picked";
      var future = r.futureTotals.length
        ? '<p><strong>Future cost, not payable today:</strong> ' +
          r.futureTotals.map(function (t) { return t.text; }).join(" + ") +
          " (ETIAS, when it opens — anyone charging you for it now is not official).</p>" : "";
      box.innerHTML =
        '<div class="verdict ok"><h3>Your official-fee total: ' + payable + "</h3>" +
        "<p>That is the government price for " + r.travellers +
        (r.travellers === 1 ? " traveller" : " travellers") +
        ". A site quoting much more is a middleman — test it in the " +
        '<a href="/tools/scam-checker/">scam checker</a>. Currencies are kept separate: ' +
        "we never invent an exchange rate.</p>" + future + "</div>" +
        '<div class="table-scroll"><table class="data-table"><thead><tr><th>Authorisation</th>' +
        "<th>Per person</th><th>Paying</th><th>Line total</th></tr></thead><tbody>" + rows + "</tbody></table></div>" +
        '<p><button type="button" class="btn" id="tc-copy">Copy this checklist</button> ' +
        '<button type="button" class="btn btn-light" id="tc-print">Print / save as PDF</button> ' +
        '<button type="button" class="btn btn-light" id="tc-share">Copy share link</button></p>' +
        '<p class="muted" id="tc-msg" aria-live="polite"></p>';
      $("tc-copy").addEventListener("click", function () { copy(checklistText(r), "Checklist copied."); });
      $("tc-print").addEventListener("click", function () { window.print(); });
      $("tc-share").addEventListener("click", function () {
        var q = new URLSearchParams({
          systems: r.lines.map(function (l) { return l.slug; }).join(","),
          adult: r.adult, under18: r.under18, over70: r.over70,
          nzeta: $("tc-nzeta").value, au: $("tc-au").value });
        copy(location.origin + location.pathname + "?" + q.toString(), "Share link copied — it carries only your picks, no personal data.");
      });
    }
    function copy(text, okMsg) {
      function done() { var m = $("tc-msg"); if (m) m.textContent = okMsg; }
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(text).then(done, function () { fallback(); });
      } else fallback();
      function fallback() {
        var ta = document.createElement("textarea");
        ta.value = text; document.body.appendChild(ta); ta.select();
        try { document.execCommand("copy"); done(); } catch (e) { /* leave text selectable */ }
        ta.remove();
      }
    }
    panel.addEventListener("input", render);
    panel.addEventListener("change", render);
    render();
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})(typeof window !== "undefined" ? window : globalThis);
