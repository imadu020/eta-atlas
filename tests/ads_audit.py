#!/usr/bin/env python3
"""Ads audit for ETA Atlas — run after `python3 build.py`:  python3 tests/ads_audit.py
Asserts: real Adsterra keys present in ads.js, no popunder/social-bar code anywhere,
every content page carries exactly one page-top and one page-bottom slot, and the
page-bottom unit sits in-content (not page-end) on guides, passport pages, tools
and the homepage."""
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
check("popunder" not in ads.lower() and "social" not in ads.lower(),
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

def bottom_before(path, marker, label):
    html = open(os.path.join(ROOT, path), encoding="utf-8").read()
    check(0 < html.find('data-slot="page-bottom"') < html.find(marker),
          f"{label}: page-bottom unit sits in-content (before {marker!r})")

bottom_before("index.html", "How ETA Atlas works", "homepage")
bottom_before("systems/uk-eta/index.html", "How to apply", "system guide")
bottom_before("passports/pakistan/index.html", "</main>", "passport page")
bottom_before("tools/schengen-calculator/index.html", "Questions about the 90/180 rule", "schengen tool (below results panel)")
bottom_before("tools/scam-checker/index.html", "Questions about scam sites", "scam tool (below results panel)")
bottom_before("tools/passport-check/index.html", "Questions about passport validity", "passport-dates tool (below results panel)")

print("\nADS AUDIT " + ("FAILED" if fails else "PASSED") + f" ({len(content_pages)} content pages)")
sys.exit(1 if fails else 0)
