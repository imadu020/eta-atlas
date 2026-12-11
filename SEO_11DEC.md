# ETA Atlas — Enhancement + SEO/Query Pass, 11 Dec 2026

Live: https://eta-atlas.pages.dev (verified 200 before starting; 55 pages → 58 pages).
All completions are agent-claimed, awaiting Imad's rendered-eye verdict.
Facts on site remain checked 8 December 2026 against official sources; no new
travel facts were introduced — new pages reuse only fees/processing guidance
already published on the system guides. General information only, disclaimer
visible on every new page. Halal screen: clean (no gambling/lottery/prediction,
alcohol, astrology, numerology, fortune-telling, dating, adult, riba content).

## Evidence base (honest)
Live GSC/Bing query data is PARKED (websites-account login unavailable), so this
pass used keyword/competitor research instead — 8 web searches, 11 Dec 2026:
"do I need ETA ESTA ETIAS checker", "Schengen 90/180 calculator", "UK ETA vs ESTA
vs ETIAS", "how to check if ETA website is official", "passport validity 6 months
rule", "how long does UK ETA/ESTA/eTA approval take", "ETA for transit layover",
"EES vs ETIAS difference". Ranking competitors studied: travelfrugally entry-rules
checker, roamledger + nextmigrate comparisons, OfficialOrNot scam checker,
schengendoc/ardesse/gomate Schengen calculators, galaxyoftools/voyfaro passport
checkers, visaglobe/visaclick ESTA-vs-eTA-vs-ETA, alwayspacked/innovatesolution
EES-vs-ETIAS explainers. Their fees corroborate ours (UK ETA £20, ESTA US$40.62,
eTA CA$7, ETIAS €20 not in operation).

## Gaps found → closed (ideas only, no clutter copied)
1. Competitors answer "EES vs ETIAS — do I need both?" with dedicated explainers;
   we had only separate system pages. → New interactive guide (below).
2. "How long does approval take / when to apply" is a top query family; our
   apply-by maths existed only inside the homepage checker. → New planner page
   reusing the exact same apply-by function (never re-derived).
3. Nobody totals a family's multi-stop official fees honestly per currency
   (commercial rivals quote marked-up bundles). → New trip-cost calculator.
4. SEO defects: scam-checker meta description 230 chars; passport-check 164;
   system/passport descriptions truncated mid-sentence with "..." at 160;
   9 titles over 70 chars (homepage 77, tools index 84, UAE passport 84…);
   no og:image:alt; WebPage schema without dateModified/inLanguage;
   system/passport pages had no next-step internal links to tools/guides;
   sticky mobile CTA covered result buttons on tool pages.

## Built
- `/tools/trip-cost/` — Family & multi-stop cost calculator: tick stops, enter
  travellers by age band (ETIAS under-18/over-70 exemption applied; everyone
  else pays), NZeTA app/web and Australia ETA/eVisitor routes, live per-currency
  totals (no invented exchange rate), ETIAS shown as future/not-payable,
  copyable checklist, print/PDF, share link carrying only the picks.
- `/guides/ees-vs-etias/` — Two-pick decision (passport situation × Schengen/
  Cyprus) + side-by-side table + FAQ schema. Visa-required travellers are told
  ETIAS never replaces a visa; ETIAS "pay nothing today" throughout.
- `/guides/when-to-apply/` — Processing-time table for all 9 systems +
  apply-by planner reusing `apply-by.js`; systems with no published
  travel-anchored lead time say so instead of inventing a date.
- Internal linking: homepage 4th tool card + guide strip; tools index (now
  four tools) + guide strip; compare, every system page and every passport
  page gained next-step guide strips; footer links to all three new pages.
- SEO fixes: every title ≤70 chars, every meta description ≤160 with no
  ellipsis truncation, query-led titles (homepage "Do I Need an ETA, ESTA or
  ETIAS? Free Checker"), og/twitter image alt fleet-wide, WebPage schema
  dateModified + inLanguage, sitemap exact (58 URLs, lastmod 2026-12-11),
  robots unchanged, `_headers` gains X-Frame-Options + 1-day asset cache.
- Mobile: sticky CTA hidden on tool/guide pages (was covering result buttons);
  new inputs ≥44px, labels + aria-live results, print stylesheet for checklist.
- Privacy page updated for the new tools/share links.
- Ads: settled formats/keys/placements untouched — `assets/js/ads.js` diff is
  zero lines; new pages carry the standard page-top 728 + page-bottom
  300+Native slots and the settled footer Sponsored link. No Popunder/Social
  Bar. Ads audit passes on all 58 content pages.

## Own-result verification (release-blocking test)
- `node tests/trip-cost.test.js` 18/18 — family of 4 UK+US = £80 + US$162.48;
  ETIAS age exemption (2 of 4 pay, €40 future bucket); NZeTA NZ$117/NZ$123;
  eVisitor AUD 0 vs ETA AUD 60; checklist text matches screen numbers.
- `node tests/guides.test.js` 18/18 — full EES/ETIAS matrix (EU / visa-free /
  visa-required × Schengen / Cyprus); ESTA apply-by = travel−72h; UK ETA
  apply-by skips weekend; Canada gets no invented lead time.
- Existing suites still green: schengen 6/6, apply-by 11/11, my-routes 11/11,
  ads audit 58 pages.
- Rendered screenshots (headless Chromium, local build): trip-cost desktop
  1280px with share-link state restored (£80 + US$162.48 shown), trip-cost
  mobile 390px, EES-vs-ETIAS mobile 390px — stranger completes each job unaided.
- Full audit script: 58 pages, 1 H1 each, canonicals exact, all JSON-LD parses,
  zero broken internal links, sitemap == page set exactly, halal scan clean.

## Queries targeted
- "do I need an ETA / ESTA / ETIAS" (homepage title), "ETA cost calculator /
  how much does ETA cost for a family" (trip-cost), "EES vs ETIAS / do I need
  both" (guide), "how long does UK ETA / ESTA approval take / when to apply"
  (when-to-apply), "passport validity checker 3/6 month rule", "is this ETA
  site a scam", "[passport] ETA ESTA ETIAS answers" (32 passport pages),
  "ETIAS vs UK ETA vs ESTA vs eTA compared". Rank #1 is the aim, never promised.

## Top how-to queries for the tutorial-video lane
1. How to check if you need an ETA, ESTA or ETIAS for your trip (free checker)
2. How to tell if an ETA/ESTA website is official or a scam before you pay
3. How to count your Schengen 90/180 days (entry and exit days both count)
4. EES vs ETIAS: what happens at the Europe border now, and what to pay (nothing)
5. How much a family trip's ETAs really cost at official fees — and when to apply

## Deferrals
- Live GSC/Bing query data: parked until websites login returns; re-run this
  pass query-led then. Sri Lanka ETA / Thailand TDAC expansion: out of current
  9-system scope, owner's call. Facts re-verification against officials was
  done 8 Dec; next dated re-check should confirm K-ETA exemption + ETIAS status.
- Commit / IndexNow / live verification: recorded below after push.

## Shipped
- Commit 4137061781826a46493cbbd6cd7c7d80123d408c on main, pushed and
  ls-remote-verified. Live-verified 200 with new content: /, /tools/trip-cost/,
  /guides/ees-vs-etias/, /guides/when-to-apply/, /tools/, /compare/,
  /systems/etias/, /passports/pakistan/, /sitemap.xml (58 URLs).
- IndexNow: 58 URLs submitted, Bing endpoint HTTP 200 (api.indexnow.org
  dropped the first connection; retry via bing.com/indexnow succeeded).
