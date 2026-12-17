#!/usr/bin/env python3
"""Ads audit for ETA Atlas — run after `python3 build.py`:  python3 tests/ads_audit.py
Asserts: real Adsterra keys present in ads.js, no popunder/social-bar code anywhere,
every content page carries exactly one page-top and one page-bottom slot, and the
Native unit sits in-content (before the FAQ/result sections) and the
page-bottom 300 sits after it, per the settled 16 Dec placement. Also pins the settled Smartlink placement: every generated page
(incl. 404.html) carries exactly one footer "Sponsored" link with
rel containing "sponsored" and target="_blank", and no generated page contains
popunder/social-bar script markers anywhere in its full HTML."""
import os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
fails = []

def check(cond, msg):
    print(("ok - " if cond else "FAIL - ") + msg)
    if not cond:
        fails.append(msg)

ads = open(os.path.join(ROOT, "assets/js/ads.js"), encoding="utf-8").read()
for key, label in [("81e09f659a64fb7dacfd7c4f088cc9ff", "728x90 page-top key"),
                   ("5a4fe3b940e517f189c158bbe8fe09be", "300x250 page-bottom key"),
                   ("403a2761c35f060b113af4b6af01aba9", "Native unit key")]:
    check(key in ads, f"ads.js carries the real {label}")
ads_code = re.sub(r"/\*.*?\*/", "", ads, flags=re.S)  # ignore the header comment naming what is absent
check("popunder" not in ads_code.lower() and "social" not in ads_code.lower(),
      "ads.js has no popunder and no social-bar code")
check('textContent = "Advertisement"' in ads, "ads.js labels every filled slot 'Advertisement'")

pages = []
for dirpath, _, files in os.walk(ROOT):
    if ".git" in dirpath or "tests" in dirpath:
        continue
    for f in files:
        if f.endswith(".html"):
            pages.append(os.path.relpath(os.path.join(dirpath, f), ROOT))
content_pages = [p for p in pages if p != "404.html"]
bad = []
for p in content_pages:
    html = open(os.path.join(ROOT, p), encoding="utf-8").read()
    if html.count('data-slot="page-top"') != 1 or html.count('data-slot="page-bottom"') != 1:
        bad.append(p)
    if "/assets/js/ads.js" not in html:
        bad.append(p + " (ads.js not loaded)")
check(not bad, f"all {len(content_pages)} content pages carry exactly one page-top + one page-bottom slot and load ads.js"
      + ("" if not bad else " — bad: " + ", ".join(bad)))

def native_before(path, marker, label):
    html = open(os.path.join(ROOT, path), encoding="utf-8").read()
    check(0 < html.find('data-slot="native"') < html.find(marker),
          f"{label}: Native unit sits in-content (before {marker!r})")
    check(html.find('data-slot="native"') < html.find('data-slot="page-bottom"'),
          f"{label}: page-bottom 300 sits after the Native unit")

native_before("index.html", "How ETA Atlas works", "homepage")
native_before("systems/uk-eta/index.html", "How to apply", "system guide")
native_before("passports/pakistan/index.html", "Questions for Pakistan passport holders", "passport page")
native_before("tools/schengen-calculator/index.html", "Questions about the 90/180 rule", "schengen tool (below results panel)")
native_before("tools/scam-checker/index.html", "Questions about scam sites", "scam tool (below results panel)")
native_before("tools/passport-check/index.html", "Questions about passport validity", "passport-dates tool (below results panel)")

# Settled Smartlink placement (build.py footer): exactly one footer "Sponsored"
# link per generated page — all pages incl. 404.html — with rel~sponsored and
# target="_blank".
bad = []
for p in pages:
    html = open(os.path.join(ROOT, p), encoding="utf-8").read()
    footer = re.search(r"<footer\b.*?</footer>", html, re.S)
    scope = footer.group(0) if footer else ""
    links = re.findall(r"<a\b([^>]*)>\s*Sponsored\s*</a>", scope)
    if len(links) != 1:
        bad.append(f"{p} ({len(links)} footer Sponsored links)")
        continue
    attrs = links[0]
    rel = re.search(r'rel="([^"]*)"', attrs)
    if not rel or "sponsored" not in rel.group(1).split():
        bad.append(p + " (rel lacks 'sponsored')")
    if 'target="_blank"' not in attrs:
        bad.append(p + ' (target is not "_blank")')
check(not bad, f"all {len(pages)} generated pages carry exactly one footer Sponsored link with rel containing 'sponsored' and target=\"_blank\""
      + ("" if not bad else " — bad: " + ", ".join(bad)))

# No popunder / social-bar script markers anywhere in any page's full HTML
# (the ads.js-only scan above does not cover generated pages).
bad = []
for p in pages:
    html = open(os.path.join(ROOT, p), encoding="utf-8").read().lower()
    hits = [m for m in ("popunder", "social-bar", "social_bar", "socialbar") if m in html]
    if hits:
        bad.append(p + " (" + ", ".join(hits) + ")")
check(not bad, f"no generated page contains popunder/social-bar script markers in its full HTML"
      + ("" if not bad else " — bad: " + ", ".join(bad)))

print("\nADS AUDIT " + ("FAILED" if fails else "PASSED") + f" ({len(content_pages)} content pages)")
sys.exit(1 if fails else 0)
