/* ETA Atlas — apply-by dates, group verdicts and .ics export.
   Pure, DOM-free module (same testable pattern as my-routes.js) so the maths
   can be unit-tested in Node and reused by checker.js for BOTH the date the
   verdict card displays and the date written into the downloaded .ics file —
   one function, never re-derived in two places.

   APPLICATION WINDOWS: only the lead times ETA Atlas already publishes on
   each system's own guide page (build.py SYSTEMS "processing", verified
   3 Dec 2026 from official sources) are encoded here. No new travel facts:
   - uk-eta: "GOV.UK advises applying at least 3 working days ahead"
   - esta:   "CBP advises applying at least 72 hours before departure"
   - nzeta:  "Allow 72 hours"
   - k-eta:  "Apply on k-eta.go.kr at least 72 hours before departure"
   Systems whose published guidance carries no travel-anchored window get
   NO apply-by date: canada-eta (decisions within minutes), australia-eta
   and eta-il (their published advice is anchored to booking, not travel),
   etias and ees (nothing to apply for). */
(function (global) {
  "use strict";

  var WINDOWS = {
    "uk-eta": { kind: "working", days: 3, label: "GOV.UK advises applying at least 3 working days ahead" },
    "esta": { kind: "calendar", days: 3, label: "CBP advises applying at least 72 hours before departure" },
    "nzeta": { kind: "calendar", days: 3, label: "Allow 72 hours for processing before you fly" },
    "k-eta": { kind: "calendar", days: 3, label: "Apply at least 72 hours before departure" }
  };

  /* The one honesty line the site already uses (homepage + every guide). */
  var OFFICIAL_LINE = "Information, not an official source. ETA Atlas is an independent guide — always confirm on the official site before you apply or book.";

  /* The checker's own verdict lookup — the single code path used by the
     individual checker and by every row of the group grid. */
  function verdictFor(matrix, passport, system) {
    if (!matrix || !passport || !system) return null;
    var row = matrix[passport];
    if (!row || !row[system]) return null;
    return row[system];
  }

  function groupVerdicts(matrix, passports, system) {
    return (passports || []).map(function (p) {
      return { passport: p, system: system, verdict: verdictFor(matrix, p, system) };
    });
  }

  function parseISODate(v) {
    if (typeof v !== "string") return null;
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(v);
    if (!m) return null;
    var d = Date.UTC(+m[1], +m[2] - 1, +m[3]);
    if (isNaN(d)) return null;
    var back = new Date(d);
    if (back.getUTCFullYear() !== +m[1] || back.getUTCMonth() !== +m[2] - 1 || back.getUTCDate() !== +m[3]) return null;
    return d / 86400000; /* day number, UTC — same convention as tools.js */
  }

  function toISODate(day) {
    var d = new Date(day * 86400000);
    function pad(n) { return (n < 10 ? "0" : "") + n; }
    return d.getUTCFullYear() + "-" + pad(d.getUTCMonth() + 1) + "-" + pad(d.getUTCDate());
  }

  function formatLong(iso) {
    var day = parseISODate(iso);
    if (day === null) return "";
    return new Date(day * 86400000).toLocaleDateString("en-GB", { weekday: "long", day: "numeric", month: "long", year: "numeric", timeZone: "UTC" });
  }

  /* The apply-by date for a route, or null when the verdict carries no
     application window (system has no published window, the verdict is not
     an "apply" verdict, or no travel date was given). Working-day counting
     steps back one calendar day at a time and counts only Mon–Fri, so the
     apply-by date itself always lands on a working day. */
  function applyByFor(system, verdict, travelISO) {
    var w = WINDOWS[system];
    if (!w || !verdict || verdict[0] !== "need") return null;
    var day = parseISODate(travelISO);
    if (day === null) return null;
    if (w.kind === "calendar") return toISODate(day - w.days);
    var remaining = w.days;
    while (remaining > 0) {
      day -= 1;
      var dow = new Date(day * 86400000).getUTCDay();
      if (dow !== 0 && dow !== 6) remaining -= 1;
    }
    return toISODate(day);
  }

  function windowLabel(system) {
    var w = WINDOWS[system];
    return w ? w.label : "";
  }

  function pad2(n) { return (n < 10 ? "0" : "") + n; }

  /* Today as an ISO date (UTC) — the reference point for the past-date
     guard. A travel date strictly before today is in the past: no
     apply-by line and no .ics are offered for it. */
  function todayISO() {
    var n = new Date();
    return n.getUTCFullYear() + "-" + pad2(n.getUTCMonth() + 1) + "-" + pad2(n.getUTCDate());
  }

  function isPastDate(iso, todayIso) {
    var d = parseISODate(iso);
    var t = parseISODate(todayIso || todayISO());
    if (d === null || t === null) return false;
    return d < t;
  }

  function icsEscape(s) {
    return String(s).replace(/\\/g, "\\\\").replace(/;/g, "\\;").replace(/,/g, "\\,").replace(/\r?\n/g, "\\n");
  }

  function icsDate(iso) { return iso.replace(/-/g, ""); }

  /* UTF-8 octet length of one character (surrogate pairs count once). */
  function charOctets(code, next) {
    if (code < 0x80) return 1;
    if (code < 0x800) return 2;
    if (code >= 0xD800 && code <= 0xDBFF && next !== undefined && next >= 0xDC00 && next <= 0xDFFF) return 4;
    return 3;
  }

  function utf8Length(s) {
    var n = 0;
    for (var i = 0; i < s.length; i++) {
      var w = charOctets(s.charCodeAt(i), i + 1 < s.length ? s.charCodeAt(i + 1) : undefined);
      n += w;
      if (w === 4) i++;
    }
    return n;
  }

  /* RFC 5545 §3.1 folding: no content line may exceed 75 octets.
     Longer lines are split into physical lines joined by CRLF + one
     space; the continuation space counts toward the 75, and a split
     never falls inside a multi-byte UTF-8 character. Unfolding (removing
     every CRLF+space) restores the original line exactly. */
  function foldLine(line) {
    if (utf8Length(line) <= 75) return [line];
    var out = [], cur = "", curLen = 0;
    for (var i = 0; i < line.length; i++) {
      var w = charOctets(line.charCodeAt(i), i + 1 < line.length ? line.charCodeAt(i + 1) : undefined);
      var ch = w === 4 ? line.substr(i, 2) : line[i];
      if (w === 4) i++;
      if (curLen + w > 75) { out.push(cur); cur = " " + ch; curLen = 1 + w; }
      else { cur += ch; curLen += w; }
    }
    if (cur) out.push(cur);
    return out;
  }

  function foldLines(lines) {
    var out = [];
    lines.forEach(function (l) { foldLine(l).forEach(function (p) { out.push(p); }); });
    return out;
  }

  /* A one-day, all-day calendar event on the apply-by date. The event text
     states the route and carries the site's own official-source line. */
  function buildICS(opts) {
    if (isPastDate(opts.travel)) return null; /* past-date guard: no .ics for a dead deadline */
    var applyBy = applyByFor(opts.system, opts.verdict, opts.travel);
    if (!applyBy) return null;
    var next = toISODate(parseISODate(applyBy) + 1);
    var now = new Date();
    function pad(n) { return (n < 10 ? "0" : "") + n; }
    var stamp = now.getUTCFullYear() + pad(now.getUTCMonth() + 1) + pad(now.getUTCDate()) +
      "T" + pad(now.getUTCHours()) + pad(now.getUTCMinutes()) + pad(now.getUTCSeconds()) + "Z";
    var dest = opts.destName || opts.systemName;
    var route = opts.passportName + " passport → " + dest;
    var lines = [
      "BEGIN:VCALENDAR",
      "VERSION:2.0",
      "PRODID:-//ETA Atlas//Apply-by export//EN",
      "CALSCALE:GREGORIAN",
      "BEGIN:VEVENT",
      "UID:apply-by-" + opts.passport + "-" + opts.system + "-" + icsDate(applyBy) + "@eta-atlas.pages.dev",
      "DTSTAMP:" + stamp,
      "DTSTART;VALUE=DATE:" + icsDate(applyBy),
      "DTEND;VALUE=DATE:" + icsDate(next),
      "SUMMARY:" + icsEscape("Apply by: " + opts.systemName + " (" + route + ")"),
      "DESCRIPTION:" + icsEscape(
        route + " — " + (opts.verdict ? opts.verdict[1] : "") + "\n" +
        "Travel date: " + formatLong(opts.travel) + ". " + windowLabel(opts.system) + ".\n" +
        OFFICIAL_LINE),
      "END:VEVENT",
      "END:VCALENDAR"
    ];
    return { date: applyBy, text: foldLines(lines).join("\r\n") + "\r\n" };
  }

  var api = {
    WINDOWS: WINDOWS,
    OFFICIAL_LINE: OFFICIAL_LINE,
    verdictFor: verdictFor,
    groupVerdicts: groupVerdicts,
    applyByFor: applyByFor,
    windowLabel: windowLabel,
    isPastDate: isPastDate,
    todayISO: todayISO,
    foldLine: foldLine,
    utf8Length: utf8Length,
    buildICS: buildICS,
    formatLong: formatLong,
    parseISODate: parseISODate,
    toISODate: toISODate
  };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  global.EtaApplyBy = api;
})(typeof window !== "undefined" ? window : globalThis);
