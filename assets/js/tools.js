/* ETA Atlas tools — Schengen 90/180 calculator, scam-site checker, passport-dates
   checker. Everything runs in the browser; nothing entered here is stored or sent. */
(function () {
  "use strict";
  function $(id) { return document.getElementById(id); }
  function parseDate(v) {
    if (!v) return null;
    var p = v.split("-");
    if (p.length !== 3) return null;
    var d = Date.UTC(+p[0], +p[1] - 1, +p[2]);
    return isNaN(d) ? null : d / 86400000; /* day number */
  }
  function fmt(day) {
    var d = new Date(day * 86400000);
    return d.toLocaleDateString("en-GB", { day: "numeric", month: "short", year: "numeric", timeZone: "UTC" });
  }
  function esc(s) {
    return String(s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }

  /* ------------------------------------------------ Schengen 90/180 calculator
     Rule (Schengen Borders Code, Regulation (EU) 2016/399, Art. 6): on any day of
     stay, the days present in the 180 days ending that day must not exceed 90.
     Entry day counts as day 1; exit day counts as a day of stay. */
  var sgOut = $("sg-result");
  if (sgOut) {
    var rowsBox = $("sg-rows");
    function addRow(entry, exit) {
      var row = document.createElement("div");
      row.className = "tool-row";
      row.innerHTML =
        '<label>Entered Schengen <input type="date" class="sg-in"></label>' +
        '<label>Left Schengen <input type="date" class="sg-out"></label>' +
        '<button type="button" class="row-x" aria-label="Remove trip">✕</button>';
      if (entry) row.querySelector(".sg-in").value = entry;
      if (exit) row.querySelector(".sg-out").value = exit;
      row.querySelector(".row-x").addEventListener("click", function () { row.remove(); calc(); });
      row.addEventListener("change", calc);
      rowsBox.appendChild(row);
    }
    $("sg-add").addEventListener("click", function () { addRow(); });
    $("sg-entry").addEventListener("change", calc);
    $("sg-exit").addEventListener("change", calc);
    addRow();

    function calc() {
      var past = new Set();
      var bad = false;
      rowsBox.querySelectorAll(".tool-row").forEach(function (r) {
        var a = parseDate(r.querySelector(".sg-in").value);
        var b = parseDate(r.querySelector(".sg-out").value);
        if (a === null && b === null) return;
        if (a === null || b === null || b < a) { bad = true; return; }
        for (var d = a; d <= b; d++) past.add(d);
      });
      var entry = parseDate($("sg-entry").value);
      if (bad) {
        sgOut.innerHTML = '<div class="verdict warn"><h3>Check your past trips</h3><p>Each past trip needs both an entry and an exit date, with the exit on or after the entry.</p></div>';
        return;
      }
      if (entry === null) {
        var used = 0, today = Math.floor(Date.now() / 86400000);
        for (var t = today - 179; t <= today; t++) if (past.has(t)) used++;
        sgOut.innerHTML = '<div class="verdict info"><h3>' + (past.size ?
          "Past trips recorded: " + past.size + " day(s) in Schengen. Add your planned entry date above and we will work out how long you can stay." :
          "Add any Schengen trips from the last 180 days, then your planned entry date.") + "</h3></div>";
        return;
      }
      function usedInWindow(day, planned) {
        var n = 0;
        for (var t = day - 179; t <= day; t++) if (past.has(t) || planned.has(t)) n++;
        return n;
      }
      var exit = parseDate($("sg-exit").value);
      if (exit !== null && exit < entry) {
        sgOut.innerHTML = '<div class="verdict warn"><h3>Check your planned trip</h3><p>Your planned exit is before entry — check the dates.</p></div>';
        return;
      }
      var planned = new Set();
      if (exit !== null && exit >= entry) {
        for (var d2 = entry; d2 <= exit; d2++) planned.add(d2);
        var firstBad = null, peak = 0, countAtFirstBad = 0;
        planned.forEach(function (day) {
          var u = usedInWindow(day, planned);
          if (u > peak) peak = u;
          if (u > 90 && firstBad === null) { firstBad = day; countAtFirstBad = u; }
        });
        if (firstBad !== null) {
          sgOut.innerHTML = '<div class="verdict bad"><h3>✕ This trip breaks the 90/180 rule.</h3>' +
            '<p>On ' + fmt(firstBad) + ' you would be at <strong>' + countAtFirstBad + ' days</strong> in the 180 days ending that day — over the 90-day limit.' +
            (peak > countAtFirstBad ? ' (later in the trip it reaches ' + peak + ' days)' : '') +
            ' Shorten the trip or move it later, and check again. Since April 2026 the EES records every entry and exit and counts these days automatically.</p></div>';
        } else {
          sgOut.innerHTML = '<div class="verdict ok"><h3>✓ This trip is within the 90/180 rule</h3>' +
            '<p>' + fmt(entry) + ' → ' + fmt(exit) + ' is ' + planned.size + ' day(s). At its heaviest point the rolling 180-day count reaches <strong>' + peak + ' of 90 days</strong>, so the trip complies — as long as the past trips above are complete.</p></div>';
        }
        return;
      }
      /* No exit given: find the longest legal stay from the entry date. */
      var sim = new Set(), day = entry, last = null;
      while (true) {
        sim.add(day);
        if (usedInWindow(day, sim) > 90) { sim.delete(day); break; }
        last = day; day++;
        if (sim.size > 400) break;
      }
      if (last === null) {
        sgOut.innerHTML = '<div class="verdict bad"><h3>✕ You cannot enter on ' + fmt(entry) + '</h3><p>Your past trips already use all 90 days in the window around that date. The earliest days free up as old trips pass the 180-day mark — try a later entry date.</p></div>';
      } else {
        sgOut.innerHTML = '<div class="verdict ok"><h3>✓ From ' + fmt(entry) + ' you can stay ' + sim.size + ' day(s)</h3>' +
          '<p>Your last legal day in Schengen on this trip is <strong>' + fmt(last) + '</strong> — you must leave by the end of that day. Add a planned exit date above to test a specific trip instead.</p></div>';
      }
    }
    calc();
  }

  /* ------------------------------------------------ Scam-site checker */
  var scOut = $("sc-result");
  if (scOut) {
    var OFFICIAL = [
      { host: "esta.cbp.dhs.gov", system: "US ESTA", fee: "US$40.62" },
      { host: "travel-europe.europa.eu", system: "ETIAS / EES (EU)", fee: "ETIAS is not open yet — €20 when it starts" },
      { host: "gov.uk", system: "UK ETA", fee: "£20" },
      { host: "canada.ca", system: "Canada eTA", fee: "CA$7" },
      { host: "nzeta.immigration.govt.nz", system: "NZeTA", fee: "NZ$17 in the app / NZ$23 online (+ NZ$100 IVL for most)" },
      { host: "immigration.govt.nz", system: "NZeTA / Immigration New Zealand", fee: "NZ$17 in the app / NZ$23 online (+ NZ$100 IVL for most)" },
      { host: "k-eta.go.kr", system: "K-ETA (South Korea)", fee: "₩10,000" },
      { host: "israel-entry.piba.gov.il", system: "ETA-IL (Israel)", fee: "₪25" },
      { host: "immi.homeaffairs.gov.au", system: "Australia ETA / eVisitor information", fee: "AUD 20 in the official ETA app" }
    ];
    var GOV_SUFFIX = [".gov", ".gov.uk", ".gc.ca", ".gov.au", ".govt.nz", ".go.kr", ".gov.il", ".europa.eu"];
    $("sc-check").addEventListener("click", runScam);
    $("sc-url").addEventListener("keydown", function (e) { if (e.key === "Enter") runScam(); });
    function runScam() {
      var raw = $("sc-url").value.trim();
      if (!raw) { scOut.innerHTML = '<div class="verdict warn"><h3>Paste an address first</h3><p>Copy the full address of the site you are unsure about and paste it above.</p></div>'; return; }
      var candidate = /^[a-z][a-z0-9+.-]*:\/\//i.test(raw) ? raw : "https://" + raw;
      var u;
      try { u = new URL(candidate); } catch (e) {
        scOut.innerHTML = '<div class="verdict warn"><h3>That does not look like a web address</h3><p>Check for spaces or missing parts, then try again.</p></div>'; return;
      }
      var host = u.hostname.toLowerCase();
      var reasons = [], level = null, hit = null;
      OFFICIAL.forEach(function (o) {
        if (host === o.host || host.endsWith("." + o.host)) hit = o;
      });
      /* Subdomain trick: official address buried inside someone else's domain */
      var buried = null;
      OFFICIAL.forEach(function (o) {
        if (!hit && host.indexOf(o.host + ".") === 0) buried = o;
        if (!hit && host.indexOf("." + o.host + ".") > -1) buried = o;
      });
      if (hit) {
        level = "ok";
        reasons.push("This is the official " + hit.system + " address. The official fee is " + hit.fee + " — if the page asks for more, leave and type the address again yourself.");
      } else {
        if (buried) reasons.push("⚠ Subdomain trick: the official address (" + buried.host + ") appears at the FRONT of this address, but the real domain is the part at the end — <strong>" + esc(host) + "</strong>. The official site is not in control of this page.");
        var govWord = /(^|[.-])gov([.-]|$)|government|official/.test(host);
        if (govWord) reasons.push("⚠ The address uses government-sounding words. Real government addresses end in a government suffix (" + GOV_SUFFIX.join(", ") + ") — words like “gov” or “official” inside a .com-style address mean nothing.");
        var systemWord = /esta|etias|eta|evisa|visa/.test(host);
        if (systemWord) reasons.push("⚠ The address is built around a permit name (ESTA/ETIAS/ETA/visa). That is the standard copycat pattern: the name of the system, plus words like apply/online/official, on a private domain.");
        var suffixOk = GOV_SUFFIX.some(function (s) { return host === s.slice(1) || host.endsWith(s); });
        if (suffixOk) reasons.push("The address ends in a government suffix, but it is not one of the official application addresses for the nine systems this site tracks. It may be a different genuine government page (for example a visa or embassy page) — check which system you actually need first.");
        if (/etias/.test(host)) reasons.push("⚠ ETIAS is NOT in operation — no start date has been set. Any site taking an ETIAS application or payment today is selling something that does not exist.");
        if (reasons.length === 0) reasons.push("This address is not one of the official application addresses for the nine systems this site tracks (Australia's ETA is app-only — it has no official website). It may be a legitimate travel business, but it is not the government — do not pay a government fee on it.");
        level = (buried || govWord || /etias/.test(host)) ? "bad" : "warn";
      }
      var cls = level === "ok" ? "ok" : level === "bad" ? "bad" : "warn";
      var title = level === "ok" ? "✓ Official address" : level === "bad" ? "✕ Do not use this site" : "⚠ Not an official address";
      scOut.innerHTML = '<div class="verdict ' + cls + '"><h3>' + title + ' — ' + esc(host) + '</h3><ul>' +
        reasons.map(function (r) { return "<li>" + r + "</li>"; }).join("") + "</ul>" +
        '<p>Apply only from our <a href="/official-links/">official links page</a>, where every address is the government one.</p></div>';
    }
    /* Price checker */
    var FEES = {
      "uk-eta": { label: "UK ETA", official: 20, unit: "£", note: "£20 on GOV.UK or in the UK ETA app." },
      "esta": { label: "US ESTA", official: 40.62, unit: "US$", note: "$40.62 on esta.cbp.dhs.gov." },
      "canada-eta": { label: "Canada eTA", official: 7, unit: "CA$", note: "CA$7 on canada.ca." },
      "australia-eta": { label: "Australia ETA", official: 20, unit: "AUD ", note: "AUD 20 service charge in the official app (the eVisitor is free)." },
      "nzeta": { label: "NZeTA", official: 117, unit: "NZ$", note: "NZ$117 total by app for most visitors (NZ$17 + NZ$100 IVL); NZ$123 online." },
      "k-eta": { label: "K-ETA", official: 10000, unit: "₩", note: "₩10,000 on k-eta.go.kr." },
      "eta-il": { label: "ETA-IL (Israel)", official: 25, unit: "₪", note: "₪25 on israel-entry.piba.gov.il." },
      "etias": { label: "ETIAS (Europe)", official: 0, unit: "€", note: "ETIAS is not in operation. There is no fee to pay today, to anyone." }
    };
    $("sc-price-check").addEventListener("click", function () {
      var f = FEES[$("sc-price-system").value];
      var amt = parseFloat($("sc-price-amt").value);
      var out = $("sc-price-result");
      if (!f || isNaN(amt)) { out.innerHTML = '<div class="verdict warn"><h3>Pick a system and type the price you were quoted</h3></div>'; return; }
      if (f.official === 0) {
        out.innerHTML = '<div class="verdict bad"><h3>✕ Scam — ETIAS is not open</h3><p>No start date has been set and nobody can sell you an ETIAS today. Do not pay; if you already have, contact your bank.</p></div>';
        return;
      }
      if (amt <= f.official * 1.05) {
        out.innerHTML = '<div class="verdict ok"><h3>✓ That matches the official fee</h3><p>' + f.note + ' Even so, pay it only on the official address — use the checker above to test the site.</p></div>';
      } else {
        var over = (amt - f.official);
        out.innerHTML = '<div class="verdict bad"><h3>✕ You are being overcharged</h3><p>The official ' + f.label + ' fee is <strong>' + f.unit + f.official + '</strong>. You were quoted <strong>' + f.unit + amt + '</strong> — about <strong>' + f.unit + (Math.round(over * 100) / 100) + ' extra</strong> for the same form. ' + f.note + '</p></div>';
      }
    });
  }

  /* ------------------------------------------------ Passport-dates checker */
  var ppOut = $("pp-result");
  if (ppOut) {
    var RULES = {
      schengen: { label: "Europe (Schengen area)", monthsAfterDeparture: 3, tenYear: true,
        rule: "Valid at least 3 months beyond the day you leave, and issued within the 10 years before the day you enter.",
        source: "Schengen Borders Code, Regulation (EU) 2016/399, Art. 6, and Your Europe (European Union)" },
      nz: { label: "New Zealand", monthsAfterDeparture: 3, tenYear: false,
        rule: "Valid at least 3 months beyond the day you leave. (1 month can be enough if your passport's issuing authority has consular representation in New Zealand — the 3-month test is the safe one.)",
        source: "Immigration New Zealand" },
      korea: { label: "South Korea", monthsAfterArrival: 6, tenYear: false,
        rule: "Valid at least 6 months beyond the day you arrive.", source: "Korea Immigration Service guidance" },
      israel: { label: "Israel", monthsAfterArrival: 6, tenYear: false,
        rule: "Valid at least 6 months beyond the day you arrive.", source: "Israel Population and Immigration Authority (PIBA) guidance" },
      uk: { label: "United Kingdom", monthsAfterDeparture: 0, tenYear: false,
        rule: "Valid for the whole of your stay — it must not expire before the day you leave.", source: "GOV.UK" },
      us: { label: "United States", monthsAfterDeparture: 0, tenYear: false,
        rule: "Valid for the whole of your stay if your passport is from a CBP Six-Month Club country (the UK, EU states, Canada, Australia, Japan and most others qualify); otherwise 6 months beyond your stay.",
        source: "US Customs and Border Protection (CBP)" },
      canada: { label: "Canada", monthsAfterDeparture: 0, tenYear: false,
        rule: "Valid for the duration of your stay.", source: "Immigration, Refugees and Citizenship Canada (IRCC)" },
      australia: { label: "Australia", monthsAfterDeparture: 0, tenYear: false,
        rule: "Valid for your travel — Australia sets no extra months beyond your stay, though your airline may ask for more.", source: "Australian Department of Home Affairs" }
    };
    function addMonths(day, m) {
      var d = new Date(day * 86400000);
      d.setUTCMonth(d.getUTCMonth() + m);
      return Math.floor(d.getTime() / 86400000);
    }
    function runPassport() {
      var dest = RULES[$("pp-dest").value];
      var issued = parseDate($("pp-issued").value);
      var expiry = parseDate($("pp-expiry").value);
      var arr = parseDate($("pp-arr").value);
      var dep = parseDate($("pp-dep").value);
      if (!dest || expiry === null || arr === null || dep === null || dep < arr) {
        ppOut.innerHTML = '<div class="verdict info"><h3>Fill in your passport expiry and your travel dates</h3><p>The rule for ' + (dest ? dest.label : "your destination") + ' will be applied to your exact dates. Nothing is stored or sent anywhere.</p></div>';
        return;
      }
      var problems = [], oks = [];
      var needUntil = dest.monthsAfterDeparture ? addMonths(dep, dest.monthsAfterDeparture)
        : dest.monthsAfterArrival ? addMonths(arr, dest.monthsAfterArrival) : dep;
      if (expiry >= needUntil) oks.push("Validity: your passport runs to " + fmt(expiry) + ", and " + dest.label + " needs it valid until at least " + fmt(needUntil) + " — ✓ with " + (expiry - needUntil) + " day(s) to spare.");
      else problems.push("Validity: your passport expires " + fmt(expiry) + ", but " + dest.label + " needs it valid until at least " + fmt(needUntil) + " — you are " + (needUntil - expiry) + " day(s) short. Renew before you travel.");
      if (dest.tenYear) {
        if (issued === null) {
          problems.push("Issue date: Schengen also requires your passport to have been issued within the 10 years before you enter (" + fmt(arr) + "). Add the issue date from your passport's photo page to test this.");
        } else {
          var ageLimit = addMonths(issued, 120);
          if (arr < ageLimit) oks.push("10-year rule: issued " + fmt(issued) + ", so it is within 10 years on your entry date — ✓.");
          else problems.push("10-year rule: your passport was issued " + fmt(issued) + " — more than 10 years before you enter on " + fmt(arr) + ". Schengen refuses passports older than 10 years at entry, even if the expiry date is later. Renew before you travel.");
        }
      }
      var cls = problems.length ? "bad" : "ok";
      var title = problems.length ? "✕ Renew your passport before this trip" : "✓ Your passport passes for " + dest.label;
      ppOut.innerHTML = '<div class="verdict ' + cls + '"><h3>' + title + '</h3>' +
        oks.concat(problems).map(function (x) { return "<p>" + x + "</p>"; }).join("") +
        '<p class="muted">Rule: ' + dest.rule + '<br>Source: ' + dest.source + '. Airlines sometimes apply stricter checks at the gate — confirm on the official site before you book.</p></div>';
    }
    ["pp-dest", "pp-issued", "pp-expiry", "pp-arr", "pp-dep"].forEach(function (id) {
      $(id).addEventListener("change", runPassport);
    });
    runPassport();
  }
})();
