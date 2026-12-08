# ETA Atlas — Deep Review, 8 Dec 2026

Programme #24 (Masterpiece Programme). Phase 1: five parallel audit workers (inventory, logic/own-result, official-source facts, competitors, stranger/mobile/ads). Phase 2 fixes follow this review. Owner's rendered-eye verdict remains the final acceptance test.

## Verdict in one line

The data layer is the most accurate in its class — every fee, validity and status on the site matched official government sources as of 8 Dec 2026, the verdict engine is provably exact (288/288 cells), and the Schengen calculator's rolling-window maths matched an independent reimplementation on every verdict. The defects are in **what the verdict card doesn't give you** (no official apply link; visa verdicts strand the user), **stranger labelling** (destinations named by permit, not country), and **mobile/CLS polish**. One real logic wording bug: the Schengen overstay message states the wrong day-count.

## Phase 1a — Inventory & counts (Worker A)

- 56 HTML files = 55 sitemap URLs + 404.html (correctly excluded). Zero orphans, zero missing.
- Headline counts TRUE: **32 passports × 9 systems = 288 answers** (32 passport dirs verified by listing).
- Fees/validity/status internally consistent across homepage, /systems/, /compare/, /official-links/, system pages and /changes/ — no divergence anywhere.
- Live site == repo on all 15 sampled URLs (all 9 system pages, 3 tools, homepage, Pakistan passport page, robots.txt).
- SEO baseline strong: 56/56 unique titles, 56/56 unique descriptions, canonicals all correct, OG complete, JSON-LD valid on 55/56.
- SEO gaps: **Twitter title/description/image missing on all 56 pages** (only twitter:card present); 404.html carries an indexable canonical and no JSON-LD; sitemap lastmod uniform (2026-12-04); homepage JSON-LD lacks WebSite type.
- Wording defect: scam checker claims verdicts against "**nine official government addresses**" — there are 9 systems but fewer distinct addresses (ETIAS and EES share travel-europe.europa.eu; Australia ETA is app-only with no web address).

## Phase 1c — Official-source fact verification (Worker C, government sources only)

Every flagship fact on the site was re-verified against official sources dated to 8 Dec 2026:

| Scheme | Official position (8 Dec 2026) | Site says | Match |
|---|---|---|---|
| UK ETA | £20, 2 yrs, enforced strictly since 25 Feb 2026, 85 nationalities; Europeans since 2 Apr 2025 | £20, 2 yrs, enforced 25 Feb 2026 | ✅ |
| ETIAS | **Not in operation; NO launch date announced** (Q4 2026 target withdrawn during 2026); fee €20 (Reg. (EU) 2025/1411), 3 yrs, free <18/>70 | €20, 3 yrs, "not in operation" | ✅ (one wording fix — below) |
| EES | Live; progressive from 12 Oct 2025, **fully operational 10 Apr 2026**, 29 countries, free, at the border | Live since 10 April 2026 | ✅ |
| ESTA | $40 statutory from 30 Sep 2025 (PL 119-21), inflation-adjusted: **$40.62 per CBP's current help page** ($10.62 if denied); 2 yrs, 90 days | US$40.62 (US$10.62 if refused), 2 yrs | ✅ |
| Canada eTA | CAD $7, up to 5 yrs, air only, US LPRs exempt; expanded-eTA for eligible visa-required nationals | CA$7, up to 5 yrs, air only, conditional verdicts present | ✅ |
| Australia ETA/eVisitor | ETA: app-only, AUD 20 service fee, no VAC, 12 mo, 3 mo/visit. eVisitor: free, 12 mo | AUD 20 app charge, eVisitor free alternative shown | ✅ |
| NZeTA + IVL | NZD 17 app / 23 web + **IVL NZD 100** (since 1 Oct 2024); totals 117/123; 2 yrs; UK passports 6 months | NZ$17/23 + NZ$100 IVL, totals shown | ✅ |
| K-ETA | ₩10,000, 3 yrs; **22-country temporary exemption extended 23 Nov 2026 to 31 Dec 2027** | ₩10,000, exemption to 31 Dec 2027 on all 5 pages that mention it | ✅ |
| ETA-IL | ILS 25, up to 2 yrs, 90 days/visit, mandatory since 1 Jan 2025 | ₪25, mandatory since 1 Jan 2025 | ✅ |
| Schengen rule | 90 days in any 180-day period, rolling look-back, entry+exit days count (Reg. (EU) 2016/399 Art. 6) | Same wording | ✅ |

**Wording fix required:** the checker verdict for ETIAS says "When ETIAS launches (no date set; **2027 at the earliest**)". The official FAQ gives no year at all; Q2 2027 appears only as unconfirmed planning language in secondary reporting. Publishing "2027 at the earliest" overstates the official position. Change to the official stance: no launch date announced; the EU will confirm several months in advance; pay nothing today.

Flags noted but not site errors: UK £20 exact change-date not on a gov.uk page (site prints only "£20" — fine); Canada expanded-eTA list may have gained Indonesia/Malaysia 26 May 2026 while IRCC's own pages lag (site's conditional verdicts for BR/MX/PH verified; ID/MY are not in the checker's passport set as conditional — Malaysia passport page should be re-checked if it claims eTA eligibility by the standard route only); Australia Condition 8503 change (28 Nov 2026) unverified on Home Affairs — site does not claim it, fine.

## Phase 1c — Own-result / logic test (Worker B, release-blocking)

- **Matrix integrity: 288/288 cells** regenerated from build.py `verdict()` identical to the shipped `window.MATRIX`. The live checker can never disagree with the generator.
- **One-variable tests: 12/12 PASS** — passport-only, system-only and date-only changes move exactly the right fields (fee follows system; K-ETA Ireland→Germany flips need→exempt correctly; Canada conditional for BR/MX/PH correct).
- **Group check isolation: PASS** — group verdicts deep-equal individual verdicts; permuted groups follow their own passports; no cross-contamination; duplicates deduped.
- **Schengen 90/180 calculator: core algorithm CORRECT.** Independent Python reimplementation of the official rule agreed on every verdict, breach date and peak across 15 cases: exactly-90, day-91, rolling-illegal/fixed-legal, fixed-straddle, expiry-recovery, same-day exit/re-entry (counted once), leap spans, longest-stay mode (30 days, last legal day 2 Mar 2027 — exact), cannot-enter mode.
- **.ics export: PASS** — file built by the same `applyByFor` function that renders the card (cannot diverge); UK working-day maths hand-verified on 4 weekend/weekday shapes; content carries the user's actual route, verdict and official-source disclaimer; Canada/Australia/ETA-IL correctly get no apply-by (guidance is minutes-fast or booking-anchored).

### Logic defects found

1. **MEDIUM — Schengen breach message states the wrong day-count.** `tools.js calc()` prints the *peak* count over the whole planned trip as if it were the count on the breach day. A 100-day trip is reported as "at 100 days" on 1 Apr when the true count that day is 91. Verdict and breach date are correct; the number a user would act on is wrong. **Release-blocking for a calculator whose entire promise is arithmetic.**
2. **LOW — Planned exit before entry is not validated** (past trips are; the planned pair silently falls back to longest-stay mode).
3. **LOW — .ics DESCRIPTION is 302 octets on one line** (RFC 5545 limit 75; fold it). SUMMARY wording "Apply by today:" is confusing in a future-dated event.
4. **LOW — No past-date guard:** a past travel date yields a cheerful "Apply by [past date]" card and a downloadable .ics for a dead deadline.

## Phase 1b — Stranger walk (Worker E)

Four traveller jobs traced from the homepage. The checker is in the hero and answers instantly (no submit button) — the experience core is right. Failures:

1. **The verdict card never contains the official apply link.** For `need`/`future` verdicts the fee and validity are in-card, but the official link is always one click away. For **`visa` verdicts there is no fee, no validity and no link at all** — and the one offered click ("Full UK ETA guide") leads to the official box for the ETA, the product the user *cannot* use. Job (a) — Pakistani → UK — is the site's most important answer and it strands the user. **This is the #1 fix.**
2. **Destinations are named by permit, not country.** The select asks "Where are you going?" and answers "ETIAS — Europe — 30 countries" / "EES — Europe — Schengen borders". There is no "France". An American visiting France must guess between ETIAS and EES; picking EES gives a true answer to a question he didn't ask. Country-first labels + a "France is covered by ETIAS + EES" mapping are required.
3. **A pre-filled verdict shows before the user chooses anything** (defaults: US passport → ETIAS). A stranger can read the default verdict as his answer. Add placeholder options; show no verdict until both are picked.
4. Schengen calculator: never names Spain or lists the 29 countries at the point of use; no worked example; doesn't tell the user where to get exact past dates (passport stamps / EES record).
5. Scam checker: two unconnected steps (URL, then price) with no prompt to do the second; "already paid?" help sits below the page-bottom ad.

## Phase 1b — Mobile audit (Worker E, CSS arithmetic)

Passes: viewport meta everywhere; body 16.5px; checker/tool inputs inherit ≥16px (no iOS zoom); .btn ≈53px; tables contained by .table-scroll; grids collapse to one column.

Violations:
- **M1** Main nav links ≈39px tall (<44px). `style.css:27`
- **M2** Hero travel-date input `#ck-date` is **completely unstyled** — no padding/border/font guarantee.
- **M5** 728×90 ad unit has **no containment** on 360–412px screens (content width 312px); no overflow-x safety net. `style.css:109`, `ads.js`
- **M6** Sticky header can wrap to ~170–200px tall ≤640px but `scroll-padding-top` is fixed 84px — anchored jumps can hide the checker under the header.
- **M7** Sticky CTA ≈71px vs body padding-bottom 64px — ~7px short; also renders on tool pages where it can sit over a verdict.
- **M9** Checker + group check + My routes stack into one very long panel on phones (accepted structure; mitigated by M6/M7 fixes and placeholder change).
- **M10** Passport verdict tables (min-width 640px) scroll horizontally — contained, noted.

## Motion audit (Worker E)

Nearly no motion system exists: one `.btn` transition (.18s, default ease) + smooth scroll; every other hover snaps. **prefers-reduced-motion rule is exemplary** (kills transitions, animations and smooth scroll). Phase 2 adds one system: shared `--ease` token, transform/opacity transitions on cards/rows/buttons, a verdict entrance — all under the existing reduced-motion kill rule.

## Ads audit (Worker E; tests/ads_audit.py PASSED 12/12, 55 pages)

- Adsterra only (site 6251349), page-top 728×90 + page-bottom 300×250 + Native. Placements are in-flow and can never cover the checker or verdicts; homepage page-top sits below the hero checker. **Formats and keys are settled — untouched in Phase 2.**
- **CLS reserves: NONE.** `.ad-slot` has no height/min-height; interior page-top pushes articles ~115px on load; native units shift by an unpredictable amount. Add reserves (heights only).
- **Smartlink:** the .ics download is clean by design (no sponsored step — correct; never invent one). The settled fleet footer "Sponsored" link exists on every page via build.py — that is this site's settled Smartlink placement and stays. Gap: `tests/ads_audit.py` doesn't scan for it; extend the test so the settled state is pinned, not invisible.

## Phase 1d — Competitor comparison (Worker D)

- Officials (GOV.UK, travel-europe.europa.eu, CBP, IRCC, Timatic) are authoritative but single-country silos with hostile UX; none gives a cross-border, transit-aware, family-total answer in plain language.
- Commercial rivals (Sherpa, iVisa, VisaHQ, Byevisa, Evisa Express, HandyVisas) all monetise by filing: markups from ~2× (Byevisa) to ~5× official (iVisa UK ETA $129.99 vs £20), hidden totals, charges for free documents (Singapore Arrival Card, Sri Lanka ETA), and stale fees (ETIAS €7, ESTA $21 still quoted across the web).
- Schengen calculators: the EU's official one is authoritative but unusable (manual dd/mm/yy rows, no visualisation, no save); the good UX (Schengen-Schmengen timeline, Schengen Simple) is app-only or subscription.
- Scam checking: only OfficialOrNot does paste-a-URL, for just 4 schemes, unintegrated with a checker.
- **Ranked gaps ETA Atlas can own:** (1) one free no-account cross-border checker with the official link + true fee inside the result; (2) integrated scam check; (3) dated fee truth with fee history; (4) the ETIAS not-live guardrail ("pay nothing today"); (5) a Schengen calculator with plain-language answers and saved trips; (6) no passport number, local-only privacy; (7) group/family totals. ETA Atlas already has the bones of 1–6; Phase 2 closes the result-card gap (1) and labelling gaps, and keeps 3/4 exact.

## Phase 2 fix list (from this review)

1. Verdict card completeness: every verdict carries fee/validity where they exist **and the official link for the verdict given** — including official *visa* links for `visa` verdicts (per-system official visa pages). Guide link stays secondary.
2. Country-first destination labels (country/region name leads, system name follows) + a one-line mapping hint under the destination select.
3. Placeholder options on both checker selects; no verdict rendered until both are chosen (group selects already have placeholders).
4. ETIAS wording aligned to the official position (no "2027 at the earliest" as fact).
5. Schengen calculator: report the count **at the breach day** (peak mentioned separately if at all); validate planned exit ≥ entry; add the 29-country explainer naming example countries + where to find past dates.
6. Checker: past-date guard on apply-by/.ics; .ics line folding + SUMMARY wording ("Apply by: ESTA — Japan passport → United Kingdom"… route-accurate).
7. Scam-checker copy: "nine official government addresses" → honest wording (the official addresses for all nine systems; Australia is app-only).
8. Mobile: nav ≥44px; style #ck-date; ad-slot containment on small screens; scroll-padding matched to the wrapped header; sticky-CTA reserve corrected.
9. Ads: CLS reserves on .ad-slot (page-top/page-bottom heights, label included); formats/keys/placements unchanged.
10. Motion: one system — `--ease: cubic-bezier(.2,.7,.2,1)`, transform/opacity transitions on cards, board rows, buttons; verdict entrance animation; existing reduced-motion rule governs all.
11. SEO: Twitter title/description/image fleet-wide (build.py template); WebSite JSON-LD on homepage; 404 canonical removed/noindex; sitemap lastmod = build date; facts-checked stamp updated to 8 December 2026.
12. Tests: extend ads_audit.py to pin the footer Sponsored link; add tests for breach-count fix, planned-pair validation, past-date guard, placeholder behaviour.

## Phase 2 — Outcome (built, tested, shipped 8 Dec 2026)

All 12 fix items landed. Three build workers (build.py/checker/apply-by · tools.js · style.css/tests) edited sources only; the coordinator rebuilt centrally (`python3 build.py` → 55 pages + 404) and re-ran everything.

- **Fix #1 (verdict card):** every verdict card now carries the system's official fee + validity and a primary official link **for the verdict given** — `visa` verdicts link to that country's official visa page (per-system `visa_url`, each verified: NZ candidate 404'd and was replaced with the verified /visas/visitor-visa URL; US/IL/AU hosts bot-block curl but follow the same official schemes as already-verified pages on those hosts; Canada kept as the parent path of the verified official eTA page). No visa fee is shown for visa verdicts — the data's fee belongs to the authorisation, and none was invented. Group rows carry the same link per row.
- **Fix #2/#3:** destination labels are country-first ("United Kingdom — UK ETA", "Europe (30 countries) — ETIAS") with the France/Spain/Italy hint under the select; both selects have placeholders and **no verdict renders until both are picked** (empty state: "Pick your passport and destination to see your answer") — DOM-stub smoke-tested.
- **Fix #4:** ETIAS present-tense copy now matches the official position verbatim in substance ("not in operation… no launch date has been announced… Anyone charging you for ETIAS today is not official"); no "2027 at the earliest" remains anywhere in build.py or the JS. Dated changes-log history untouched.
- **Fix #5 (Schengen):** breach message now reports the count **on the breach day** ("On 1 Apr 2027 you would be at 91 days…", with the later peak noted separately only when higher); planned exit-before-entry now warns instead of silently answering a different question. New `tests/schengen.test.js` (6 tests) pins the reproduced cases with an independent reimplementation; legal-case outputs are **byte-identical** to before the fix.
- **Fix #6:** past travel dates show "That date is in the past" with no apply-by/.ics; .ics lines are folded at 75 octets (UTF-8-aware, unfold-verified) and SUMMARY reads "Apply by: ESTA (Japan passport → United States)" — route-accurate. DTSTART maths unchanged.
- **Fix #7:** scam-checker copy (page, meta, and the tools.js verdict strings) now says "the official addresses for all nine systems (Australia's ETA is app-only — there is no official website)".
- **Fix #8 (mobile):** nav links 39px → ≥44px; #ck-date styled like the checker selects (48px min-height, inherit font); scroll-padding-top 190px on ≤640px for the wrapped sticky header; sticky-CTA body reserve 64px → 76px.
- **Fix #9 (ads):** formats, keys and placements **untouched**. `.ad-slot` gained containment (`max-width:100%; overflow:hidden; contain:layout style`, iframe max-width) and CLS reserves: page-top min-height 118px, page-bottom 278px (Native growth above that floor is accepted and noted in the CSS — the native unit is unbounded by design). Unfilled slots are still removed by ads.js, so reserves never leave permanent gaps.
- **Fix #10 (motion):** one system — `--ease: cubic-bezier(.2,.7,.2,1)`; transform/opacity transitions on buttons, cards and board rows; checker panel entrance (fade + 4px rise, .25s). Honest limit: checker.js swaps `#ck-result` innerHTML with no hook class, so a per-verdict entrance is not possible in pure CSS — the entrance is page-load only, documented in the CSS. The pre-existing reduced-motion kill rule remains the last rule in the file and disables all of it.
- **Fix #11 (SEO):** twitter:title/description/image on all 56 pages (mirroring OG); WebSite JSON-LD added on the homepage; 404 is now `noindex` with no canonical; sitemap lastmod stamped with the build date (2026-12-08); facts-checked stamp updated to **8 December 2026**.
- **Fix #12 (tests):** ads_audit.py extended — pins exactly one footer Sponsored link (rel sponsored, target _blank) on all 56 pages and scans full HTML for popunder/social-bar markers: **14/14 pass**. apply-by tests 11/11 (3 new: past-date guard, ICS folding, SUMMARY wording; one pre-existing assertion now checks the *unfolded* ICS text, since folding necessarily splits long lines — intent unchanged). my-routes 11/11. schengen 6/6.

**Test totals after build: apply-by 11/11 · my-routes 11/11 · schengen 6/6 · ads audit 14/14 — all green.**

## Honest deferrals

- Mobile verification is CSS-arithmetic + source-level (no headless layout engine in the VM); a rendered-device pass at 360/390/412 remains owner-browser-owed, as with sibling sites in this programme.
- CLS reserves are CSS-correct but no measured CLS number is claimed (ad iframes can't load from the sandbox).
- Per-verdict entrance animation awaits a one-line JS hook class in checker.js (noted in CSS).
- Canada expanded-eTA: if IRCC confirms Indonesia/Malaysia (26 May 2026 report), the Malaysia passport data may need a `conditional` verdict — flagged for the next facts pass; not changed on an unconfirmed report.
- Australia Condition 8503 (28 Nov 2026) claim remains unverified on Home Affairs pages; the site does not state it.
- Competitor gaps deliberately not built this pass (ranked in Phase 1d): transit-point checking, dual-passport compare, change alerts, passport-validity rules inside the verdict (the passport-check tool covers them separately).
