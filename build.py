#!/usr/bin/env python3
"""ETA Atlas — static site generator. Run: python3 build.py
Colour: hard signage yellow #FFD500 on pure white, ink black — airport wayfinding colours.
Host (planned): eta-atlas.pages.dev
PLAIN RULES: this site never takes an application and never charges for anything.
It tells travellers which travel authorisation they need, what it officially costs,
and sends them to the ONE official government address. Every fact carries a source
and a checked-on date. Information only — not immigration advice."""
import datetime, json, os

BASE = "https://eta-atlas.pages.dev"
ROOT = os.path.dirname(os.path.abspath(__file__))
CHECKED = "8 December 2026"
ACCENT = "#FFD500"

LOGO = ('<svg width="22" height="22" viewBox="0 0 64 64" aria-hidden="true">'
        '<path d="M18 46 C18 30 46 34 46 18" fill="none" stroke="#111" stroke-width="7.5" stroke-linecap="round"/>'
        '<circle cx="18" cy="46" r="6.5" fill="#111"/>'
        '<circle cx="46" cy="18" r="8.5" fill="#111"/>'
        '<circle cx="46" cy="18" r="3.4" fill="#FFD500"/></svg>')

NAV = [("/", "Home"), ("/systems/", "All Systems"), ("/tools/", "Tools"), ("/compare/", "Compare"),
       ("/passports/", "By Passport"), ("/transit/", "Transit"), ("/changes/", "What Changed"), ("/official-links/", "Official Links"),
       ("/faq/", "FAQ")]

SISTERS = [
    ("Arrival Atlas", "A", "#0066FF", "https://arrival-atlas.pages.dev/?ref=eta-atlas", "Digital arrival forms for every country, with your personal filing window"),
    ("Travel Rules Wire", "T", "#00695C", "https://travel-rules-wire.pages.dev/?ref=eta-atlas", "Travel rule changes, logged and dated as they happen"),
    ("Work-Abroad Finder", "W", "#283593", "https://work-abroad-finder.pages.dev/?ref=eta-atlas", "Official work-abroad schemes matched to your passport and age"),
    ("Descent Atlas", "D", "#008080", "https://citizenship-atlas.pages.dev/?ref=eta-atlas", "Citizenship by descent: check if you qualify through a parent or grandparent"),
    ("UAE Fines Hub", "U", "#BF360C", "https://uae-fines-hub.pages.dev/?ref=eta-atlas", "UAE visa status, overstay fines and exit rules in plain words"),
    ("CanIPackIt", "C", "#AD1457", "https://canipackit.pages.dev/?ref=eta-atlas", "Food &amp; customs packing checker"),
    ("CertRoute", "C", "#C62828", "https://certroute.pages.dev/?ref=eta-atlas", "Vaccine certificate checker"),
]

# ---------------------------------------------------------------- systems
# fee / validity / stay / processing verified 3 Dec 2026 from official or primary sources.
SYSTEMS = [
 dict(slug="etias", name="ETIAS", dest="Europe — 30 countries", dest_label="Europe (30 countries) — ETIAS",
      visa_url="https://home-affairs.ec.europa.eu/policies/schengen/visa-policy/applying-schengen-visa_en",
      region="Schengen area + Cyprus",
      status="Not in operation", live=False,
      status_line="Not started. ETIAS is not in operation and no launch date has been announced; the European Commission's current plan (1 December 2026) is operation in Q2 2027, and the EU will confirm the exact start date several months in advance. Checked 18 December 2026.",
      fee="€20 (free for under-18s and over-70s)", validity="3 years, or until your passport expires",
      stay="Up to 90 days in any 180-day period", processing="Not open yet — nobody can apply today",
      official="https://travel-europe.europa.eu/etias", official_label="travel-europe.europa.eu",
      operator="European Union (European Commission / eu-LISA)",
      who="Visa-free visitors from around 59 countries — including the US, UK, Canada, Australia, Brazil and Japan — travelling to 30 European countries for short stays.",
      steps=["Do nothing yet. ETIAS is not in operation and no application exists.",
             "When the EU announces a start date (it has promised several months of notice), apply only on the official site linked here.",
             "Pay the €20 fee by card. Most decisions are expected within minutes, some within days.",
             "Travel with the same passport you applied with — the authorisation is linked to it."],
      notes=["Any website selling an 'ETIAS application' today is not official — there is nothing to sell.",
             "ETIAS is not a visa. If you need a Schengen visa for your nationality, ETIAS will never apply to you.",
             "The old 'last quarter of 2026' launch window was removed from the EU portal in July 2026."],
      source="European Commission — official ETIAS portal (travel-europe.europa.eu), read 3 December 2026",
      faq=[("Do I need ETIAS for a trip in 2026 or early 2027?",
            "No. ETIAS is not in operation, no start date has been set, and the EU has promised to announce the date several months in advance. Until then, visa-free visitors travel as before — but expect EES fingerprint checks at the border."),
           ("How much will ETIAS cost?",
            "€20 per person, free for travellers under 18 and over 70. Pay only on the official EU site when it opens — the fee is charged once and the authorisation lasts 3 years."),
           ("Is ETIAS a visa?",
            "No. It is a pre-travel authorisation for people who already travel visa-free. If your nationality needs a Schengen visa, you keep applying for the visa instead.")]),
 dict(slug="ees", name="EES", dest="Europe — Schengen borders", dest_label="Europe — Schengen borders (EES)",
      visa_url="https://home-affairs.ec.europa.eu/policies/schengen/visa-policy/applying-schengen-visa_en",
      region="All Schengen external borders",
      status="Live since 10 April 2026", live=True,
      status_line="Fully operational at all Schengen external borders since 10 April 2026.",
      fee="Free — there is nothing to pay and nothing to apply for", validity="Your border record is kept for 3 years",
      stay="The system counts your 90-in-180 days automatically", processing="Happens at the border booth on your first entry",
      official="https://travel-europe.europa.eu/ees", official_label="travel-europe.europa.eu",
      operator="European Union (European Commission / eu-LISA)",
      who="Every non-EU visitor entering the Schengen area for a short stay — visa-free travellers and visa holders alike.",
      steps=["There is no form and no website to apply on. Anyone selling an 'EES application' is a scam.",
             "On your first entry, a border officer takes your fingerprints and a face photo and creates your EES record.",
             "On later trips the system checks your record and counts your days automatically.",
             "Passport stamping is replaced by the digital record."],
      notes=["First-time enrolment can add time at busy airports — allow extra time for connections in summer.",
             "Refusing the fingerprint/photo check means refusing entry; EES is not optional.",
             "EES and ETIAS are different: EES records you AT the border; ETIAS (when it starts) is permission checked BEFORE you travel."],
      source="European Commission — EES pages (travel-europe.europa.eu), read 3 December 2026",
      faq=[("Do I need to apply for EES before I fly?",
            "No. EES has no application, no fee and no website form. Your fingerprints and photo are taken at the border on your first entry."),
           ("Does EES replace my passport stamp?",
            "Yes. Entries and exits are recorded digitally, and the system counts your 90-in-180 days for you."),
           ("Who is exempt from EES?",
            "EU, EEA and Swiss citizens, and holders of EU residence permits or long-stay visas, are not recorded in EES.")]),
 dict(slug="uk-eta", name="UK ETA", dest="United Kingdom", dest_label="United Kingdom — UK ETA",
      visa_url="https://www.gov.uk/check-uk-visa",
      region="United Kingdom",
      status="Live — strictly enforced", live=True,
      status_line="Live, and since 25 February 2026 airlines must check it before boarding.",
      fee="£20", validity="2 years, or until your passport expires",
      stay="Visits of up to 6 months at a time", processing="Usually minutes; GOV.UK advises applying at least 3 working days ahead",
      official="https://www.gov.uk/guidance/apply-for-an-electronic-travel-authorisation-eta", official_label="gov.uk",
      operator="UK Home Office",
      who="Visitors who do not need a UK visa — including EU, US, Canadian, Australian and Japanese citizens. British and Irish citizens do not need one.",
      steps=["Apply in the official UK ETA app (fastest) or on GOV.UK — nowhere else.",
             "You need your passport, an email address and a payment card. The fee is £20.",
             "Most people get a decision within minutes; allow up to 3 working days.",
             "Travel on the same passport — the ETA is linked to it. A new passport means a new ETA."],
      notes=["22.6 million ETAs were granted in the year ending September 2026 (Home Office statistics).",
             "Without a valid ETA (or a visa/status), the airline must refuse boarding — this has been enforced since 25 February 2026.",
             "An ETA is not a visa and does not guarantee entry; it is permission to travel to the UK border."],
      source="GOV.UK and UK Home Office immigration statistics, year ending September 2026, read 3 December 2026",
      faq=[("How much does a UK ETA cost?",
            "£20, paid once in the official UK ETA app or on GOV.UK. It lasts 2 years. Any site charging more is adding its own fee."),
           ("Do EU citizens need a UK ETA?",
            "Yes. Since April 2025, visa-free visitors from Europe need an ETA too. Only British and Irish citizens are exempt."),
           ("Can I transit the UK on an ETA?",
            "If you pass through UK border control during your connection, you need an ETA (or a visa). Airside transit without crossing border control does not.")]),
 dict(slug="esta", name="ESTA", dest="United States", dest_label="United States — ESTA",
      visa_url="https://travel.state.gov/content/travel/en/us-visas/tourism-visit/visitor.html",
      region="United States",
      status="Live", live=True,
      status_line="Live since 2009 — the fee rose to $40 in September 2025 and is inflation-adjusted each year.",
      fee="US$40.62 (US$10.62 if refused)", validity="2 years, or until your passport expires",
      stay="Up to 90 days per trip", processing="Usually minutes; CBP advises applying at least 72 hours before departure",
      official="https://esta.cbp.dhs.gov", official_label="esta.cbp.dhs.gov",
      operator="US Customs and Border Protection (CBP)",
      who="Citizens of the 42 Visa Waiver Program countries visiting the US for tourism, business or transit of up to 90 days.",
      steps=["Apply only on esta.cbp.dhs.gov or the official ESTA mobile app.",
             "Pay the fee by card — $40.62 for applications approved on or after 16 October 2026.",
             "Most applications are decided within minutes; some take up to 72 hours.",
             "A new passport means a new ESTA. Print or save your application number."],
      notes=["The fee was $21 for years. A 2025 law (Public Law 119-21) raised it to $40 from 30 September 2025, with yearly inflation adjustments ($40.27 in early 2026, $40.62 from 16 October 2026).",
             "Third-party sites routinely charge $100–160 for the same form. The official total is $40.62 — pay only on the .gov site.",
             "An approved ESTA lets you board and ask for admission; the border officer still decides."],
      source="US Customs and Border Protection / Federal Register ESTA fee notices, read 3 December 2026",
      faq=[("How much is ESTA in 2026?",
            "$40.62 for an approved application (from 16 October 2026). If you are refused, only the $10.62 processing part is kept. The fee adjusts for inflation each fiscal year, so check the official site on the day you apply."),
           ("Who can use ESTA?",
            "Citizens of the 42 Visa Waiver Program countries, for visits of up to 90 days. Canadians do not need an ESTA. Everyone else needs a US visa."),
           ("How long is ESTA valid?",
            "Two years, or until the passport you applied with expires — whichever comes first. A new passport means a new ESTA.")]),
 dict(slug="canada-eta", name="Canada eTA", dest="Canada", dest_label="Canada — eTA",
      visa_url="https://www.canada.ca/en/immigration-refugees-citizenship/services/visit-canada.html",
      region="Canada",
      status="Live", live=True,
      status_line="Live — needed only for flying to or through Canada.",
      fee="CA$7", validity="Up to 5 years, or until your passport expires",
      stay="Usually up to 6 months per visit", processing="Most are approved by email within minutes",
      official="https://www.canada.ca/en/immigration-refugees-citizenship/services/visit-canada/eta.html", official_label="canada.ca",
      operator="Immigration, Refugees and Citizenship Canada (IRCC)",
      who="Visa-free travellers flying to or transiting through Canada. US citizens are exempt. Travellers arriving by car, bus, train or boat do not need an eTA.",
      steps=["Apply only on canada.ca — the fee is CA$7, not the $50+ charged by copycat sites.",
             "You need your passport, an email address and a credit or debit card.",
             "Most eTAs are approved within minutes and linked to your passport automatically.",
             "Check the passport number on the approval email carefully — a typo means it will not match at check-in."],
      notes=["Some travellers — including citizens of Brazil, Mexico and the Philippines — can apply for an eTA for air travel if they have held a Canadian visa in the past 10 years or hold a valid US non-immigrant visa. Otherwise they need a visitor visa.",
             "Canadian citizens (including dual citizens) cannot apply for an eTA — they must travel on a Canadian passport.",
             "An eTA is only for air travel. Arriving by land or sea needs no eTA."],
      source="IRCC — canada.ca eTA pages, read 3 December 2026",
      faq=[("How much does a Canada eTA cost?",
            "CA$7 on the official canada.ca site. Sites charging $50 or more are intermediaries."),
           ("Do I need an eTA to drive into Canada?",
            "No. The eTA is only for flying to or through Canada. Land and sea arrivals do not need one (you still need the right passport or visa for your nationality)."),
           ("How long is an eTA valid?",
            "Up to 5 years, linked to your passport. If you renew your passport, you need a new eTA.")]),
 dict(slug="australia-eta", name="Australia ETA", dest="Australia", dest_label="Australia — ETA / eVisitor",
      visa_url="https://immi.homeaffairs.gov.au/visas/getting-a-visa/visa-listing/visitor-600",
      region="Australia",
      status="Live", live=True,
      status_line="Live — applied for only inside the official Australian ETA app.",
      fee="AUD 20 app service charge (no visa application charge)", validity="12 months, or until your passport expires",
      stay="Up to 3 months per visit", processing="Usually granted quickly; apply before you book travel",
      official="https://immi.homeaffairs.gov.au/visas/getting-a-visa/visa-listing/electronic-travel-authority-601", official_label="immi.homeaffairs.gov.au",
      operator="Australian Department of Home Affairs",
      who="Holders of 34 eligible passports — including the US, Canada, the UK, Japan, South Korea, Singapore, Malaysia and most of Europe — visiting for tourism or business-visitor activities.",
      steps=["Download the official Australian ETA app (publisher: Australian Department of Home Affairs).",
             "Scan your passport, take a live photo, answer the questions and pay the AUD 20 service charge.",
             "You must be outside Australia when you apply and when it is granted.",
             "The ETA is stored electronically against your passport — there is no sticker or paper."],
      notes=["European passport holders on the list can instead choose the free eVisitor (subclass 651), applied for online through ImmiAccount — compare before paying the AUD 20.",
             "Australian citizens cannot hold an ETA and must enter on an Australian passport.",
             "If your passport is not on the 34-country list, the usual route is a Visitor visa (subclass 600)."],
      source="Australian Department of Home Affairs — Electronic Travel Authority (subclass 601), read 3 December 2026",
      faq=[("How much does the Australia ETA cost?",
            "AUD 20 — a service charge for using the official app. There is no visa application charge and no other official fee."),
           ("Can Europeans avoid the AUD 20?",
            "Often, yes. Most European passports are also eligible for the free eVisitor (subclass 651), applied for online. The ETA app is faster for many people; the eVisitor is free."),
           ("How long can I stay on an ETA?",
            "Up to 3 months per visit, with as many visits as you like during the ETA's 12-month validity.")]),
 dict(slug="nzeta", name="NZeTA", dest="New Zealand", dest_label="New Zealand — NZeTA",
      visa_url="https://www.immigration.govt.nz/visas/visitor-visa",
      region="New Zealand",
      status="Live", live=True,
      status_line="Live — request it before you board; most visitors also pay the NZ$100 visitor levy in the same payment.",
      fee="NZ$17 in the app or NZ$23 online, plus the NZ$100 IVL for most visitors (NZ$117 / NZ$123 total)",
      validity="2 years", stay="Up to 3 months per visit (6 months for UK passport holders)",
      processing="Allow 72 hours", official="https://nzeta.immigration.govt.nz", official_label="nzeta.immigration.govt.nz",
      operator="Immigration New Zealand",
      who="Citizens of the 60 visa-waiver countries, cruise passengers, and Australian permanent residents. Australian citizens do not need one.",
      steps=["Request it in the official NZeTA app (NZ$17) or on the Immigration New Zealand website (NZ$23).",
             "Most visitors also pay the NZ$100 International Visitor Conservation and Tourism Levy (IVL) in the same transaction.",
             "Allow 72 hours for processing before you fly.",
             "Complete the free New Zealand Traveller Declaration separately before arrival."],
      notes=["The IVL rose to NZ$100 in October 2024. It is a levy, not part of the NZeTA fee — NZ$117 by app is the complete official total for most visitors.",
             "Transit passengers through Auckland do not pay the IVL.",
             "Kuwait's visa waiver is suspended from 12 November 2026 to 11 February 2027 — Kuwaiti citizens need a Visitor visa instead of an NZeTA in that window.",
             "Any total well above NZ$117/NZ$123 signals a third-party margin, not a government charge."],
      source="Immigration New Zealand and NZ Customs schedule of fees, read 4 December 2026",
      faq=[("How much does an NZeTA really cost?",
            "NZ$17 in the official app or NZ$23 online, plus the NZ$100 visitor levy for most travellers — NZ$117 or NZ$123 in total. That is the whole official price."),
           ("How long is an NZeTA valid?",
            "Two years, for multiple visits of up to 3 months each (6 months for UK passport holders)."),
           ("Do Australians need an NZeTA?",
            "Australian citizens do not. Australian permanent residents do.")]),
 dict(slug="k-eta", name="K-ETA", dest="South Korea", dest_label="South Korea — K-ETA",
      visa_url="https://www.visa.go.kr",
      region="South Korea",
      status="Live — with a temporary exemption for 22 countries", live=True,
      status_line="Live. Travellers from 22 countries are temporarily exempt until 31 December 2027 — extended again on 23 November 2026.",
      fee="₩10,000 (about US$7)", validity="3 years, or until your passport expires",
      stay="The visa-free stay for your nationality (commonly 90 days)", processing="Usually within 72 hours",
      official="https://www.k-eta.go.kr", official_label="k-eta.go.kr",
      operator="Korea Immigration Service, Ministry of Justice",
      who="Visa-free visitors to South Korea who are not covered by the temporary exemption. Children aged 17 and under and adults 65 and over never need one.",
      steps=["Check whether your passport is on the temporary-exemption list (22 countries, until 31 December 2027). If it is, you may skip K-ETA — fill in an arrival card instead.",
             "If you need one, apply only on k-eta.go.kr or the official K-ETA app. The fee is ₩10,000.",
             "Apply at least 72 hours before departure; decisions usually arrive within 72 hours.",
             "Holding a valid K-ETA also exempts you from the arrival card."],
      notes=["The exemption was extended for one more year on 23 November 2026 — trips through 2027 are covered for the 22 listed countries.",
             "The exemption does not help if your nationality is not on the list — Malaysia, Thailand and the Philippines, for example, still need a K-ETA (or a visa).",
             "The exemption has been extended year by year; do not assume 2028 is covered."],
      source="Korea Ministry of Justice announcement via korea.net (23 November 2026) and k-eta.go.kr, read 4 December 2026",
      faq=[("Do Americans need a K-ETA in 2027?",
            "No. The United States is one of the 22 temporarily exempt countries, and on 23 November 2026 Korea extended the exemption to 31 December 2027. Fill in an arrival card instead — or hold a voluntary K-ETA to skip it."),
           ("How much does K-ETA cost?",
            "₩10,000 (about US$7), paid only on k-eta.go.kr or the official app. It is valid for 3 years."),
           ("Who never needs a K-ETA?",
            "Travellers aged 17 and under and 65 and over, whatever their passport, plus citizens of the 22 exempt countries until 31 December 2027.")]),
 dict(slug="eta-il", name="ETA-IL", dest="Israel", dest_label="Israel — ETA-IL",
      visa_url="https://www.gov.il/en/departments/topics/visa_builder/govil-landing-page",
      region="Israel",
      status="Live — mandatory since 1 January 2025", live=True,
      status_line="Mandatory for visa-exempt visitors since 1 January 2025.",
      fee="₪25 (about US$7)", validity="Up to 2 years, or until your passport expires",
      stay="Up to 90 days per visit", processing="Usually 24–72 hours; PIBA advises applying at least 72 hours before booking travel",
      official="https://israel-entry.piba.gov.il", official_label="israel-entry.piba.gov.il",
      operator="Population and Immigration Authority (PIBA), Israel",
      who="Every visitor — including children — travelling on a passport from a visa-exempt country, for tourism, business meetings or short visits.",
      steps=["Apply only on the official portal, israel-entry.piba.gov.il — the address must end in piba.gov.il.",
             "Pay the ₪25 fee by card. It is non-refundable.",
             "Decisions usually arrive within 24–72 hours.",
             "A new passport, or a change of name or citizenship, means a new ETA-IL."],
      notes=["The fee is 25 shekels. A site asking for a three-figure sum in dollars is not the Israeli government.",
             "Holders of valid Israeli visas and Israeli citizens do not need an ETA-IL.",
             "An ETA-IL is screening, not a guarantee of entry — the border officer decides."],
      source="Population and Immigration Authority (PIBA) — official ETA-IL help centre, read 3 December 2026",
      faq=[("How much does ETA-IL cost?",
            "₪25 — about US$7 — paid on the official PIBA portal. Anything much higher is a third-party charge."),
           ("How long is ETA-IL valid?",
            "Up to 2 years, for multiple visits of up to 90 days each, or until your passport expires."),
           ("Do children need an ETA-IL?",
            "Yes. Every visa-exempt visitor of any age needs one; a parent or guardian applies on the child's behalf.")]),
]

SYS = {s["slug"]: s for s in SYSTEMS}

# ---------------------------------------------------------------- passports
# codes per system family:
#  schengen: eu | free | visa      uk: citizen | free | visa
#  us: citizen | canadian | vwp | visa     ca: citizen | us | eta | partial | visa
#  au: citizen | nz | eta | eta_evisitor | visa
#  nz: citizen | au | waiver | visa        kr: citizen | exempt | keta | visa
#  il: free | visa | blocked
PASSPORTS = [
 dict(name="United States", slug="united-states", schengen="free", uk="free", us="citizen", ca="us", au="eta", nz="waiver", kr="exempt", il="free"),
 dict(name="Canada", slug="canada", schengen="free", uk="free", us="canadian", ca="citizen", au="eta", nz="waiver", kr="exempt", il="free"),
 dict(name="United Kingdom", slug="united-kingdom", schengen="free", uk="citizen", us="vwp", ca="eta", au="eta_evisitor", nz="waiver", kr="exempt", il="free"),
 dict(name="Ireland", slug="ireland", schengen="eu", uk="citizen", us="vwp", ca="eta", au="eta_evisitor", nz="waiver", kr="keta", il="free"),
 dict(name="Germany", slug="germany", schengen="eu", uk="free", us="vwp", ca="eta", au="eta_evisitor", nz="waiver", kr="exempt", il="free"),
 dict(name="France", slug="france", schengen="eu", uk="free", us="vwp", ca="eta", au="eta_evisitor", nz="waiver", kr="exempt", il="free"),
 dict(name="Italy", slug="italy", schengen="eu", uk="free", us="vwp", ca="eta", au="eta_evisitor", nz="waiver", kr="exempt", il="free"),
 dict(name="Spain", slug="spain", schengen="eu", uk="free", us="vwp", ca="eta", au="eta_evisitor", nz="waiver", kr="exempt", il="free"),
 dict(name="Netherlands", slug="netherlands", schengen="eu", uk="free", us="vwp", ca="eta", au="eta_evisitor", nz="waiver", kr="exempt", il="free"),
 dict(name="Poland", slug="poland", schengen="eu", uk="free", us="vwp", ca="eta", au="eta_evisitor", nz="waiver", kr="exempt", il="free"),
 dict(name="Sweden", slug="sweden", schengen="eu", uk="free", us="vwp", ca="eta", au="eta_evisitor", nz="waiver", kr="exempt", il="free"),
 dict(name="Switzerland", slug="switzerland", schengen="eu", uk="free", us="vwp", ca="eta", au="eta_evisitor", nz="waiver", kr="keta", il="free"),
 dict(name="Australia", slug="australia", schengen="free", uk="free", us="vwp", ca="eta", au="citizen", nz="au", kr="exempt", il="free"),
 dict(name="New Zealand", slug="new-zealand", schengen="free", uk="free", us="vwp", ca="eta", au="nz", nz="citizen", kr="exempt", il="free"),
 dict(name="Japan", slug="japan", schengen="free", uk="free", us="vwp", ca="eta", au="eta", nz="waiver", kr="exempt", il="free"),
 dict(name="South Korea", slug="south-korea", schengen="free", uk="free", us="vwp", ca="eta", au="eta", nz="waiver", kr="citizen", il="free"),
 dict(name="Singapore", slug="singapore", schengen="free", uk="free", us="vwp", ca="eta", au="eta", nz="waiver", kr="exempt", il="free"),
 dict(name="Malaysia", slug="malaysia", schengen="visa", uk="free", us="visa", ca="visa", au="eta", nz="waiver", kr="keta", il="blocked"),
 dict(name="Brazil", slug="brazil", schengen="free", uk="free", us="visa", ca="partial", au="visa", nz="waiver", kr="keta", il="free"),
 dict(name="Mexico", slug="mexico", schengen="free", uk="free", us="visa", ca="partial", au="visa", nz="waiver", kr="keta", il="free"),
 dict(name="Argentina", slug="argentina", schengen="free", uk="free", us="visa", ca="visa", au="visa", nz="waiver", kr="keta", il="free"),
 dict(name="Chile", slug="chile", schengen="free", uk="free", us="vwp", ca="visa", au="visa", nz="waiver", kr="keta", il="free"),
 dict(name="Norway", slug="norway", schengen="eu", uk="free", us="vwp", ca="eta", au="eta_evisitor", nz="waiver", kr="exempt", il="free"),
 dict(name="Hong Kong", slug="hong-kong", schengen="free", uk="free", us="visa", ca="eta", au="eta", nz="waiver", kr="exempt", il="free"),
 dict(name="Taiwan", slug="taiwan", schengen="free", uk="free", us="vwp", ca="eta", au="eta", nz="waiver", kr="exempt", il="free"),
 dict(name="United Arab Emirates", slug="uae", schengen="free", uk="free", us="visa", ca="visa", au="visa", nz="waiver", kr="keta", il="free"),
 dict(name="Thailand", slug="thailand", schengen="visa", uk="visa", us="visa", ca="visa", au="visa", nz="visa", kr="keta", il="visa"),
 dict(name="Philippines", slug="philippines", schengen="visa", uk="visa", us="visa", ca="partial", au="visa", nz="visa", kr="visa", il="free"),
 dict(name="Indonesia", slug="indonesia", schengen="visa", uk="visa", us="visa", ca="visa", au="visa", nz="visa", kr="visa", il="visa"),
 dict(name="South Africa", slug="south-africa", schengen="visa", uk="visa", us="visa", ca="visa", au="visa", nz="visa", kr="keta", il="free"),
 dict(name="India", slug="india", schengen="visa", uk="visa", us="visa", ca="visa", au="visa", nz="visa", kr="visa", il="visa"),
 dict(name="Pakistan", slug="pakistan", schengen="visa", uk="visa", us="visa", ca="visa", au="visa", nz="visa", kr="visa", il="visa"),
]

def verdict(p, slug):
    """Return (code, headline, detail) for passport p and system slug."""
    s = SYS[slug]
    if slug == "etias":
        c = p["schengen"]
        if c == "eu": return ("none", "No ETIAS needed", "EU, EEA and Swiss citizens are exempt — ETIAS is only for visa-free visitors from outside Europe.")
        if c == "free": return ("future", "ETIAS — not yet", "You travel visa-free today. ETIAS is not in operation and no launch date has been announced — the EU will confirm the start date several months in advance. When it starts you will need one before you fly: €20, valid 3 years. Anyone charging you for ETIAS today is not official.")
        return ("visa", "Schengen visa required", "Your nationality needs a Schengen visa. ETIAS does not apply to you and never replaces the visa.")
    if slug == "ees":
        c = p["schengen"]
        if c == "eu": return ("none", "No EES record", "EU, EEA and Swiss citizens are not recorded in EES.")
        return ("border", "EES at the border", "On your first entry your fingerprints and a photo are taken and your days are counted automatically. Free — nothing to apply for.")
    if slug == "uk-eta":
        c = p["uk"]
        if c == "citizen": return ("none", "No ETA needed", "British and Irish citizens do not need a UK ETA.")
        if c == "free": return ("need", "UK ETA required — £20", "Apply in the UK ETA app or on GOV.UK before you travel. Valid 2 years. Without it, the airline must refuse boarding.")
        return ("visa", "UK visa required", "Your nationality needs a UK visitor visa. An ETA is not an alternative.")
    if slug == "esta":
        c = p["us"]
        if c == "citizen": return ("none", "No ESTA needed", "US citizens travel on their US passport.")
        if c == "canadian": return ("none", "No ESTA needed", "Canadian citizens do not use ESTA and are normally admitted for up to 6 months.")
        if c == "vwp": return ("need", "ESTA required — US$40.62", "Apply on esta.cbp.dhs.gov at least 72 hours before departure. Valid 2 years, stays up to 90 days.")
        return ("visa", "US visa required", "Your nationality is not in the Visa Waiver Program, so ESTA is not available — you need a US visitor visa.")
    if slug == "canada-eta":
        c = p["ca"]
        if c == "citizen": return ("none", "No eTA needed", "Canadian citizens travel on their Canadian passport.")
        if c == "us": return ("none", "No eTA needed", "US citizens are exempt from the eTA.")
        if c == "eta": return ("need", "eTA required to fly — CA$7", "Apply on canada.ca. Most approvals arrive by email within minutes. Only needed for air travel.")
        if c == "partial": return ("conditional", "eTA possible — check the condition", "You can apply for an eTA for air travel if you have held a Canadian visa in the past 10 years or hold a valid US non-immigrant visa. Otherwise you need a visitor visa.")
        return ("visa", "Visitor visa required", "Your nationality needs a Canadian visitor visa. The eTA is not available to you.")
    if slug == "australia-eta":
        c = p["au"]
        if c == "citizen": return ("none", "No ETA needed", "Australian citizens enter on their Australian passport.")
        if c == "nz": return ("special", "No ETA — visa on arrival", "New Zealand citizens are granted a Special Category visa (subclass 444) on arrival in Australia.")
        if c == "eta": return ("need", "Australia ETA required — AUD 20", "Apply in the official Australian ETA app before you travel. Valid 12 months, stays up to 3 months.")
        if c == "eta_evisitor": return ("need", "ETA (AUD 20) or free eVisitor", "Your passport can use the ETA app (AUD 20 service charge) or the free eVisitor (subclass 651) applied for online. Compare before you pay.")
        return ("visa", "Visitor visa required", "Your passport is not on the ETA list. The usual route is a Visitor visa (subclass 600).")
    if slug == "nzeta":
        c = p["nz"]
        if c == "citizen": return ("none", "No NZeTA needed", "New Zealand citizens travel on their New Zealand passport.")
        if c == "au": return ("none", "No NZeTA needed", "Australian citizens do not need an NZeTA. (Australian permanent residents do.)")
        if c == "waiver": return ("need", "NZeTA required — NZ$117 by app", "Request it in the official app (NZ$17) or online (NZ$23); most visitors also pay the NZ$100 IVL in the same payment. Allow 72 hours.")
        return ("visa", "Visitor visa required", "Your nationality is not visa-waiver for New Zealand, so you need a visitor visa instead of an NZeTA.")
    if slug == "k-eta":
        c = p["kr"]
        if c == "citizen": return ("none", "No K-ETA needed", "Korean citizens travel on their Korean passport.")
        if c == "exempt": return ("exempt", "Exempt until 31 Dec 2027", "Your passport is one of the 22 temporarily exempt countries. Until 31 December 2027 you skip K-ETA and fill in an arrival card instead.")
        if c == "keta": return ("need", "K-ETA required — ₩10,000", "Apply on k-eta.go.kr at least 72 hours before departure. Valid 3 years. (Travellers 17 and under and 65 and over are always exempt.)")
        return ("visa", "Korean visa required", "Your nationality needs a visa for South Korea. K-ETA is only for visa-free visitors.")
    if slug == "eta-il":
        c = p["il"]
        if c == "free": return ("need", "ETA-IL required — ₪25", "Apply on israel-entry.piba.gov.il before you fly. Valid up to 2 years, stays up to 90 days.")
        if c == "blocked": return ("special", "Travel not possible on this passport", "Malaysian passports are marked 'valid for all countries except Israel', so travel to Israel is not possible on a Malaysian passport.")
        return ("visa", "Israeli visa required", "Your nationality needs a B/2 visitor visa for Israel. ETA-IL is only for visa-exempt passports.")
    raise KeyError(slug)

# ---------------------------------------------------------------- changes log
CHANGES = [
 ("18 December 2026", "ETIAS: Commission plan now Q2 2027, still not in operation",
  "The European Commission's 1 December 2026 communication puts ETIAS entry into operation in the second quarter of 2027; eu-LISA's 4 December update says work continues towards 2027 subject to preconditions. No exact start date is set, no applications are collected, and anyone selling an ETIAS today is not official.",
  "European Commission communication 1 Dec 2026; eu-LISA update 4 Dec 2026; official ETIAS portal, checked 18 December 2026"),
 ("December 2026", "UK transit without an ETA: refusal now the usual outcome",
  "Revised Home Office transit guidance (version 10.0, December 2026) tells border officers that a traveller who needs an ETA, arrives without one and must pass UK border control to connect will normally be refused entry — an onward flight about to leave is not by itself enough. Airside transit without crossing border control still needs no ETA.",
  "UK Home Office transit guidance v10.0, December 2026, reported 12–13 December 2026"),
 ("12 November 2026", "New Zealand suspends Kuwait's visa waiver until February 2027",
  "Kuwaiti citizens temporarily lost visa-waiver travel to New Zealand from 23:59 on 12 November 2026 until 23:59 on 11 February 2027 (NZDT). In that window Kuwaiti visitors need a Visitor visa instead of an NZeTA.",
  "Immigration New Zealand"),
 ("23 November 2026", "K-ETA exemption extended to 31 December 2027",
  "Korea's Ministry of Justice extended the temporary K-ETA exemption for 22 countries by one more year. Trips through 2027 are covered; 2028 has not been announced.",
  "Korea Ministry of Justice, via korea.net"),
 ("16 October 2026", "ESTA fee adjusted to US$40.62",
  "The yearly inflation adjustment set the ESTA total at $40.62 for approved applications ($10.62 if refused). The base fee rose from $21 to $40 on 30 September 2025.",
  "US CBP / Federal Register fee notices"),
 ("6 September 2026", "EES peak-time suspension option expires",
  "The temporary option in Regulation (EU) 2025/1534 that let busy border posts partially suspend EES biometric checks for up to six hours at a time expired on 6 September 2026. Fingerprint and photo checks now apply in full at every Schengen external border, with no peak-time switch-off.",
  "European Commission — Regulation (EU) 2025/1534"),
 ("July 2026", "EU quietly removes the ETIAS launch window",
  "The official ETIAS portal dropped its 'last quarter of 2026' launch wording and now says only that the system is not in operation. No new date has been set; the EU promises several months of notice.",
  "European Commission — official ETIAS portal"),
 ("April 2026", "UK ETA fee rises to £20",
  "The Home Office raised the ETA fee to £20 per application. It remains valid for 2 years.",
  "UK Home Office"),
 ("10 April 2026", "EES fully operational at all Schengen borders",
  "The Entry/Exit System completed its rollout: fingerprints and photos at the border, digital day-counting, no more passport stamps for visitors.",
  "European Commission"),
 ("25 February 2026", "UK ETA enforcement begins",
  "Airlines and other carriers must check that visa-free visitors hold a valid ETA (or visa/status) before boarding. No permission, no flight.",
  "UK Home Office"),
 ("30 September 2025", "ESTA fee rises from $21 to $40",
  "A US law (Public Law 119-21) almost doubled the ESTA fee and added yearly inflation adjustments.",
  "US CBP / Federal Register"),
 ("1 January 2025", "ETA-IL becomes mandatory for Israel",
  "Visa-exempt visitors to Israel must hold an approved ETA-IL (₪25) before flying.",
  "Population and Immigration Authority (PIBA)"),
 ("1 October 2024", "New Zealand visitor levy rises to NZ$100",
  "The International Visitor Conservation and Tourism Levy (IVL) rose to NZ$100, paid together with the NZeTA or a visitor visa.",
  "Immigration New Zealand"),
]

HOME_FAQ = [
 ("Do I need ETIAS right now?", "No. ETIAS is not in operation and no launch date has been announced. The EU will confirm the start date several months in advance. Anyone charging you for ETIAS today is not official."),
 ("What is the difference between an ETA, ESTA and ETIAS?", "They are the same idea run by different governments: ESTA is America's, ETIAS will be Europe's, the UK ETA is Britain's, and Canada, Australia, New Zealand, Korea and Israel each run their own. None of them is a visa, and none of them works for another country."),
 ("How do I know an application site is official?", "Check the address. Official sites are government addresses: esta.cbp.dhs.gov, gov.uk, canada.ca, travel-europe.europa.eu, k-eta.go.kr, israel-entry.piba.gov.il, nzeta.immigration.govt.nz, and the Australian ETA app published by the Department of Home Affairs. The fee is the second test — if the price is far above the official fee on this site, you are on a commercial copy."),
 ("Can one authorisation cover a whole trip?", "No. Each system belongs to one destination. A trip through London to New York and on to Toronto can need a UK ETA, an ESTA and a Canada eTA — three separate applications."),
 ("What happens if I arrive without one?", "For the UK, the US, Canada, Korea and Israel, the airline checks before boarding and must refuse you without the right authorisation. Apply days ahead, not at the airport."),
]

FAQ_PAGE = HOME_FAQ + [
 ("Is ETA Atlas a government website?", "No. ETA Atlas is an independent guide. We never take applications and never charge anything — we show you what you need and send you to the one official government address to apply."),
 ("Why do fees change so often?", "Governments adjust them: the ESTA fee now rises with inflation every year, the UK ETA rose to £20 in April 2026, and New Zealand tripled its visitor levy in 2024. That is why every page here carries the date it was last checked."),
 ("Does an approved authorisation guarantee entry?", "No. It is permission to travel to the border. The border officer makes the final decision, as with visa-free travel before these systems existed."),
 ("My passport was renewed. Is my authorisation still valid?", "No. Every system links the authorisation to the passport number. A new passport means a new application — UK ETA, ESTA, eTA, ETA, NZeTA, K-ETA and ETA-IL all work this way."),
]

# ---------------------------------------------------------------- templates
def head(title, desc, path, extra="", robots="index, follow", canonical=True):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="{robots}">
<meta name="google-site-verification" content="4cG-Xgdo_r61ClE7yeh8MrbAPYSqcxFUXi9z2Y-alfo">
<meta name="msvalidate.01" content="1E87C6B7FD19545AFC1FB12AB9DDC39A">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-6F8MPDE6PD"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-6F8MPDE6PD');</script>
{f'<link rel="canonical" href="{BASE}{path}">' if canonical else ''}
<meta property="og:site_name" content="ETA Atlas">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{BASE}{path}">
<meta property="og:image" content="{BASE}/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="ETA Atlas — every travel authorisation, one free check">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{BASE}/og-image.png">
<meta name="twitter:image:alt" content="ETA Atlas — every travel authorisation, one free check">
<meta name="theme-color" content="{ACCENT}">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="icon" type="image/x-icon" href="/favicon.ico">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
<link rel="icon" type="image/png" sizes="16x16" href="/favicon-16.png">
<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Nunito:wght@700;800;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/css/style.css?v=rounded18">
{extra}</head>
"""

def header(current):
    links = "".join(
        f'<a href="{u}"{" aria-current=\"page\"" if u == current else ""}>{t}</a>' for u, t in NAV)
    return f"""<body>
<a class="skip-link" href="#main">Skip to main content</a>
<header class="site-header">
  <div class="wrap header-in">
    <a class="logo" href="/"><span class="logo-mark">{LOGO}</span>ETA Atlas</a>
    <nav class="main-nav" aria-label="Main">{links}</nav>
  </div>
</header>
"""

def sisters():
    cards = "".join(
        f'<a class="sister-card" style="--sc:{c}" href="{u}">'
        f'<span class="sister-mark">{m}</span><span class="sister-body"><strong>{n}</strong>'
        f'<span>{d}</span></span><span class="sister-go">Open →</span></a>'
        for n, m, c, u, d in SISTERS)
    return f"""<section class="sisters wrap">
  <h2>Related sites</h2>
  <div class="sister-grid">{cards}</div>
</section>
"""

# ---------------------------------------------------------------- fleet directory
# "All our websites" — the complete live fleet (FLEET_DIRECTORY_SPEC, 5 Dec 2026).
# This site is excluded from its own directory (matched on BASE); WebMint, the
# hub, is always the last entry. Sits ALONGSIDE the Related sites section above.
DIRECTORY = [
    ("Study & Scholarships", [
        ("ScholarPath", "https://web.scholarpath.workers.dev", "Scholarships for Pakistani students"),
        ("Scholarship Deadline Wire", "https://scholarship-deadline-wire.pages.dev", "Verified scholarship deadlines, dated"),
        ("Meritwala", "https://meritwala.pages.dev", "MDCAT merit calculator"),
        ("GradeHisab", "https://gradehisab.pages.dev", "GPA &amp; CGPA calculator"),
        ("Typing Test Hub", "https://typingtesthub.pages.dev", "Typing speed test &amp; courses"),
        ("FundsProof", "https://fundsproof.pages.dev", "Proof-of-funds calculator for visas"),
    ]),
    ("Travel & Visas", [
        ("ETA Atlas", "https://eta-atlas.pages.dev", "ETA, ESTA &amp; ETIAS checker"),
        ("Arrival Atlas", "https://arrival-atlas.pages.dev", "Digital arrival forms guide"),
        ("Travel Rules Wire", "https://travel-rules-wire.pages.dev", "Travel rules, dated changes"),
        ("Descent Atlas", "https://citizenship-atlas.pages.dev", "Citizenship by descent checker"),
        ("Work-Abroad Finder", "https://work-abroad-finder.pages.dev", "Work abroad by passport &amp; age"),
        ("UAE Fines Hub", "https://uae-fines-hub.pages.dev", "UAE fines &amp; overstay costs"),
        ("Gulf Settlement Wire", "https://gulf-settlement-wire.pages.dev", "Gulf gratuity &amp; settlement rights"),
        ("PaperChain", "https://paperchain.pages.dev", "Apostille &amp; attestation chain builder"),
        ("CanIPackIt", "https://canipackit.pages.dev", "Food &amp; customs packing checker"),
        ("Family Rights Atlas", "https://family-rights-atlas.pages.dev", "Spouse &amp; dependant rights abroad"),
        ("CertRoute", "https://certroute.pages.dev", "Vaccine certificate checker"),
    ]),
    ("Creator Tools", [
        ("CreatorFlow", "https://creatorsflow-ai.pages.dev", "Free tools for YouTubers"),
        ("SubtitleFlow", "https://subtitleflow-ai.pages.dev", "Subtitle tools &amp; converters"),
        ("Creator Money Wire", "https://creator-money-wire.pages.dev", "YouTube pay &amp; policy news"),
        ("YT Earnings", "https://yt-earnings.pages.dev", "YouTube money calculator"),
        ("PriceMyDeal", "https://pricemydeal.pages.dev", "Brand-deal price calculator"),
        ("CutMint", "https://cutmint.pages.dev", "Auto video editor in your browser"),
        ("SoundMint", "https://soundmint-b7t.pages.dev", "Beat maker &amp; voice studio"),
        ("ToonMint", "https://toonmint.pages.dev", "Cartoon &amp; animation maker"),
        ("PhotoMint", "https://photomint.pages.dev", "Photo editor &amp; ID photos"),
        ("GuestMint", "https://guestmint.pages.dev", "Record podcast guests remotely"),
        ("ClipMint", "https://clipmint-580.pages.dev", "Shorts clipping & captions service"),
    ]),
    ("Money & Pakistan Tools", [
        ("PakCalc", "https://pakcalc.pages.dev", "Pakistan income tax calculator"),
        ("BijliHisab", "https://bijlihisab.pages.dev", "Electricity bill calculator"),
        ("PhoneHisab", "https://phonehisab.pages.dev", "Mobile PTA tax calculator"),
    ]),
    ("Everyday Tools", [
        ("Data File Workbench", "https://datafileworkbench.pages.dev", "Convert &amp; clean data files"),
        ("PDF Tools Hub", "https://pdftoolshub.pages.dev", "PDF tools in your browser"),
        ("Image Tools Hub", "https://imagetoolshub-38j.pages.dev", "Image tools in your browser"),
        ("Text Tools Hub", "https://texttoolshub.pages.dev", "Word counter &amp; text tools"),
        ("DraftMint", "https://draftmint.pages.dev", "Writing tools &amp; word finder"),
        ("Datemint", "https://datemint.pages.dev", "Age &amp; date calculators"),
        ("Qraftly", "https://qraftly.pages.dev", "QR code maker"),
        ("PehchanPhoto", "https://pehchanphoto.pages.dev", "ID photo maker"),
    ]),
    ("Fun & Entertainment", [
        ("Playpocket", "https://playpocket.pages.dev", "200 free browser games"),
        ("Dreamland", "https://dreamlandhd.pages.dev", "Free legal movies &amp; anime"),
        ("Dreamland Audio", "https://dreamland-audio.pages.dev", "Free audiobooks read aloud"),
        ("AniMint", "https://animint.pages.dev", "Anime charts, seasons &amp; manga"),
        ("Anime Watch-Order Wire", "https://anime-watch-order-wire.pages.dev", "Anime watch orders &amp; filler skips"),
        ("Whirlpop", "https://whirlpop.pages.dev", "Spin wheel &amp; name picker"),
        ("PartyMint", "https://partymint.pages.dev", "Multiplayer party games on phones"),
    ]),
    ("Hub", [
        ("WebMint", "https://webmintpk.pages.dev", "All our sites in one hub"),
    ]),
]

def directory():
    groups = ""
    for gname, entries in DIRECTORY:
        items = "".join(
            f'<li><a href="{u}">{n}</a> <span>{label}</span></li>'
            for n, u, label in entries if u != BASE)
        if items:
            groups += f'<div class="dir-group"><h3>{gname}</h3><ul>{items}</ul></div>'
    return f"""<section class="directory wrap" id="all-our-websites" aria-label="All our websites">
  <p class="eyebrow">The fleet</p>
  <h2>All our websites</h2>
  <div class="dir-grid">{groups}</div>
</section>
"""

def footer(smartlink=' · <a href="https://araplhn.org/4/7284245c19e395cca6f992e8cccc9f44" target="_blank" rel="sponsored noopener">Sponsored</a>'):
    return f"""{sisters()}
<footer class="site-footer">
  <div class="wrap foot-in">
    <p><strong>ETA Atlas</strong> — every travel authorisation, one check. An independent guide, not a government website. We never take applications and never charge for anything: we show you what you need and send you to the official address.</p>
    <p class="foot-links"><a href="/systems/">All systems</a> · <a href="/tools/">Tools</a> · <a href="/compare/">Compare</a> · <a href="/passports/">By passport</a> · <a href="/transit/">Transit</a> · <a href="/changes/">What changed</a> · <a href="/official-links/">Official links</a> · <a href="/guides/ees-vs-etias/">EES vs ETIAS</a> · <a href="/guides/when-to-apply/">When to apply</a> · <a href="/tools/trip-cost/">Trip cost</a> · <a href="/do-children-need-their-own-eta-esta/">Children &amp; ETAs</a> · <a href="/what-happens-if-you-travel-without-an-eta/">Travel without an ETA?</a> · <a href="/faq/">FAQ</a> · <a href="/about/">About</a> · <a href="/privacy/">Privacy</a> · <a href="/#all-our-websites">All our websites</a>{smartlink}</p>
    <p class="foot-note">Facts checked on {CHECKED}. Entry rules change often — always confirm on the official site before you travel.</p>
  </div>
</footer>
<a class="sticky-cta" href="/#checker">Check your trip →</a>
<script src="/assets/js/ads.js" defer></script>
</body>
</html>
"""

AD_TOP = '<div class="ad-slot wrap" data-slot="page-top"></div>\n'
AD_BOT = '<div class="ad-slot wrap" data-slot="page-bottom"></div>\n'

def answer_box(text):
    """Direct-answer block for the first screen: one plain sentence set,
    built only from facts already published on the page (checked 8 Dec 2026)."""
    return f'<div class="official-box answer-box"><p><strong>Quick answer:</strong> {text}</p></div>\n'

def faq_html(items, level=3):
    return "".join(f'<div class="faq-item"><h{level}>{q}</h{level}><p>{a}</p></div>' for q, a in items)

def faq_schema(items):
    data = {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}
    return f'<script type="application/ld+json">{json.dumps(data)}</script>\n'

def website_schema():
    # Homepage only. No SearchAction: the site has no real search URL.
    data = {"@context": "https://schema.org", "@type": "WebSite", "name": "ETA Atlas",
            "url": BASE + "/"}
    return f'<script type="application/ld+json">{json.dumps(data)}</script>\n'

def web_schema(name, desc, path):
    data = {"@context": "https://schema.org", "@type": "WebPage", "name": name,
            "description": desc, "url": BASE + path, "inLanguage": "en",
            "dateModified": datetime.date.today().isoformat(),
            "isPartOf": {"@type": "WebSite", "name": "ETA Atlas", "url": BASE + "/"}}
    return f'<script type="application/ld+json">{json.dumps(data)}</script>\n'

def crumbs_schema(items):
    data = {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n,
                                 "item": BASE + u} for i, (n, u) in enumerate(items)]}
    return f'<script type="application/ld+json">{json.dumps(data)}</script>\n'

CODE_CLASS = {"need": "chip-need", "future": "chip-future", "none": "chip-none",
              "visa": "chip-visa", "border": "chip-border", "exempt": "chip-none",
              "conditional": "chip-future", "special": "chip-future"}
CODE_LABEL = {"need": "Apply before you fly", "future": "Coming — not yet", "none": "Nothing needed",
              "visa": "Visa required", "border": "At the border", "exempt": "Exempt for now",
              "conditional": "Check the condition", "special": "Special case"}

def verdict_rows(p):
    rows = ""
    for s in SYSTEMS:
        code, head_line, detail = verdict(p, s["slug"])
        rows += (f'<tr><td><a href="/systems/{s["slug"]}/">{s["name"]}</a><br>'
                 f'<span class="muted">{s["dest"]}</span></td>'
                 f'<td><span class="chip {CODE_CLASS[code]}">{CODE_LABEL[code]}</span>'
                 f'<div class="v-head">{head_line}</div><div class="v-detail">{detail}</div></td></tr>')
    return rows

# ---------------------------------------------------------------- pages
def page_home():
    cards = ""
    for s in SYSTEMS:
        live = "Live" if s["live"] else "Not started"
        cards += (f'<a class="sys-card" href="/systems/{s["slug"]}/">'
                  f'<span class="sys-dest">{s["dest"]}</span>'
                  f'<span class="sys-name">{s["name"]}</span>'
                  f'<span class="sys-status">{live} · {s["fee"].split("(")[0].strip()}</span>'
                  f'<span class="sys-go">What you need →</span></a>')
    changes = ""
    for date, title, body, src in CHANGES[:4]:
        changes += (f'<article class="change-item"><p class="change-date">{date}</p>'
                    f'<h3>{title}</h3><p>{body}</p><p class="src">Source: {src}</p></article>')
    board_short = {"etias": "NOT STARTED", "uk-eta": "LIVE · ENFORCED", "k-eta": "LIVE · 22 EXEMPT"}
    board = ""
    for s in SYSTEMS:
        st = board_short.get(s["slug"], "LIVE" if s["live"] else "NOT STARTED")
        cls = "on" if s["live"] else "off"
        board += (f'<a class="board-row" href="/systems/{s["slug"]}/">'
                  f'<span class="board-name">{s["name"]}</span>'
                  f'<span class="board-dest">{s["dest"]}</span>'
                  f'<span class="board-fee">{s["fee"].split("(")[0].strip()}</span>'
                  f'<span class="board-status {cls}">{st}</span></a>')
    matrix = {p["slug"]: {s["slug"]: verdict(p, s["slug"]) for s in SYSTEMS} for p in PASSPORTS}
    data_js = ("<script>window.PASSPORTS=" + json.dumps(
        [{"name": p["name"], "slug": p["slug"]} for p in PASSPORTS]) +
        ";window.SYSTEMS=" + json.dumps(
        [{"name": s["name"], "slug": s["slug"], "dest": s["dest"], "dest_label": s["dest_label"],
          "fee": s["fee"], "validity": s["validity"], "official": s["official"],
          "official_label": s["official_label"], "visa_url": s["visa_url"]} for s in SYSTEMS]) +
        ";window.MATRIX=" + json.dumps(matrix) + ";window.CODE_LABEL=" + json.dumps(CODE_LABEL) +
        ";window.CODE_CLASS=" + json.dumps(CODE_CLASS) + ";</script>\n")
    title = "ETA Checker: Do I Need an ETA, ESTA or ETIAS? | ETA Atlas"
    desc = "Free ETA checker: pick your passport and destination to see if you need ETIAS, UK ETA, ESTA or eTA, the official fee, and the one official site to apply on."
    body = f"""{header("/")}
<main id="main" tabindex="-1">
<section class="hero">
  <div class="wrap">
    <h1>Find out exactly what you need to fly — <span class="hl">one free check.</span></h1>
    <p class="lede">ETIAS, UK ETA, ESTA, K-ETA — every country wants a permit now, and copycat sites overcharge for them. Pick your passport and destination: we show what you need, the official cost, and the one real address to apply on. Free, no sign-up.</p>
    <p class="honesty-note"><strong>Information, not an official source.</strong> ETA Atlas is an independent guide — always confirm on the official site before you apply or book.</p>
    <div class="proof-row" aria-label="What ETA Atlas covers">
      <div class="stat"><span class="stat-n">9</span><span class="stat-l">authorisation systems</span></div>
      <div class="stat"><span class="stat-n">32</span><span class="stat-l">passports covered</span></div>
      <div class="stat"><span class="stat-n">288</span><span class="stat-l">passport-and-destination answers</span></div>
      <div class="stat"><span class="stat-n">8 Dec 2026</span><span class="stat-l">fees &amp; statuses last checked</span></div>
    </div>
<section class="checker" id="checker">
  <div class="checker-panel">
    <p class="eyebrow">The checker</p>
    <h2>Check your trip — free and instant</h2>
    <div class="checker-grid">
      <label>Your passport
        <select id="ck-passport"></select></label>
      <label>Where are you going?
        <select id="ck-system"></select>
        <span class="field-hint">Going to France, Spain or Italy? Choose Europe — ETIAS (and EES at the border).</span></label>
      <label>Travel date (optional — for your apply-by date)
        <input type="date" id="ck-date"></label>
    </div>
    <div id="ck-result" class="ck-result" aria-live="polite"></div>
    <div class="group-check" id="group-check">
      <h3>Group check — up to 4 travellers, one destination</h3>
      <p class="honesty-note"><strong>Information, not an official source.</strong> ETA Atlas is an independent guide — always confirm on the official site before you apply or book.</p>
      <p>Travelling together on different passports? Pick each traveller's passport and the one destination — every row of the grid is the same checker verdict that traveller would get above.</p>
      <div class="checker-grid">
        <label>Traveller 1 passport
          <select id="gp-1"></select></label>
        <label>Traveller 2 passport
          <select id="gp-2"></select></label>
        <label>Traveller 3 passport (optional)
          <select id="gp-3"></select></label>
        <label>Traveller 4 passport (optional)
          <select id="gp-4"></select></label>
        <label>Where is the group going?
          <select id="g-system"></select></label>
      </div>
      <p><button type="button" class="btn" id="g-check">Check the group</button>
      <button type="button" class="btn btn-light" id="g-save" style="display:none">Save group to My routes</button></p>
      <p class="my-routes-note">A saved group lives only in this browser, on this device — it is never sent to us or anyone else.</p>
      <div id="g-result" class="ck-result" aria-live="polite"></div>
    </div>
    <div class="my-routes" id="my-routes">
      <h3>My routes</h3>
      <p class="my-routes-note">Save a checked route here and re-check it in one click before your next trip. Saved routes live only in this browser, on this device — they are never sent to us or anyone else, and you can remove them at any time.</p>
      <p class="my-routes-empty" id="my-routes-empty">No saved routes yet. Check a trip above and tap “Save to My routes”.</p>
      <ul class="route-list" id="my-routes-list"></ul>
      <p><button type="button" class="btn btn-light" id="my-routes-clear" style="display:none">Clear all saved routes</button></p>
    </div>
    <p class="checker-note">The checker runs entirely in your browser. Your picks are not stored or sent anywhere unless you choose to save a route — and then only on this device.</p>
    <p class="checker-note"><strong>Popular checks:</strong> <a href="/systems/uk-eta/">UK ETA — £20</a> · <a href="/systems/esta/">ESTA USA — US$40.62</a> · <a href="/systems/etias/">ETIAS — not started</a> · <a href="/systems/canada-eta/">Canada eTA — CA$7</a> · <a href="/passports/pakistan/">Pakistan passport answers</a> · <a href="/tools/scam-checker/">Is that site a scam?</a></p>
  </div>
</section>
  </div>
</section>
<div class="alert-strip">
  <div class="wrap alert-in">
    <span class="alert-tag">SCAM ALERT</span>
    <p><strong>ETIAS is not live — there is nothing to apply for and nothing to pay.</strong> Any site selling an “ETIAS application” today is a scam. Found a site you are unsure about? <a href="/tools/scam-checker/">Test its address in our free scam checker →</a></p>
  </div>
</div>
{AD_TOP}
<section class="band band-white">
  <div class="wrap">
    <p class="eyebrow">Live status</p>
    <h2>The departure board</h2>
    <div class="board" role="table" aria-label="Live status of every travel authorisation system">
      <div class="board-head"><span>System</span><span>Destination</span><span>Official fee</span><span>Status</span></div>
      {board}
    </div>
    <p class="board-note">The departure board, kept honest: statuses and fees checked on {CHECKED} against official sources. Full log on <a href="/changes/">What changed</a>.</p>
  </div>
</section>
<section class="band band-tint">
  <div class="wrap">
  <p class="eyebrow">Plan the trip</p>
  <h2 class="band-title">Free traveller tools</h2>
  <div class="tools-grid">
    <a class="tool-card" href="/tools/schengen-calculator/"><span class="tool-kicker">Europe · 90/180</span><span class="tool-name">Schengen Day Calculator</span><span class="tool-desc">Add your past trips and a planned trip — get your days used, days left, and your last legal day, counted the EES way.</span><span class="tool-go">Count my days →</span></a>
    <a class="tool-card" href="/tools/scam-checker/"><span class="tool-kicker">Stay safe</span><span class="tool-name">Scam-Site Checker</span><span class="tool-desc">Paste any “ETA / ESTA / ETIAS” website address and get a verdict in seconds — plus a price check against the official fee.</span><span class="tool-go">Test a site →</span></a>
    <a class="tool-card" href="/tools/passport-check/"><span class="tool-kicker">Before you book</span><span class="tool-name">Passport Dates Checker</span><span class="tool-desc">Schengen's 3-month + 10-year rule, New Zealand's 3 months, the 6-month rules — your passport dates tested against your destination.</span><span class="tool-go">Check my passport →</span></a>
    <a class="tool-card" href="/tools/trip-cost/"><span class="tool-kicker">Family &amp; multi-stop</span><span class="tool-name">Trip Cost Calculator</span><span class="tool-desc">Every stop on your trip, every traveller — the total at official government fees, per currency, with a copyable checklist.</span><span class="tool-go">Total my trip →</span></a>
  </div>
  <div class="guide-strip">
    <a href="/guides/ees-vs-etias/"><strong>EES vs ETIAS — do you need both?</strong><span>One is live at the border, the other does not exist yet. Get your answer in two picks →</span></a>
    <a href="/guides/when-to-apply/"><strong>How long does approval take?</strong><span>Official processing times and your apply-by date for every system →</span></a>
    <a href="/do-children-need-their-own-eta-esta/"><strong>Do babies need their own ETA or ESTA?</strong><span>Yes — per traveller, per passport. Fees and official links →</span></a>
    <a href="/transit/"><strong>Only changing planes?</strong><span>When a layover needs an ESTA, ETA or eTA — and when it does not →</span></a>
  </div>
  </div>
</section>
<section class="band band-white">
  <div class="wrap">
  <p class="eyebrow">At a glance</p>
  <h2>The nine systems, at a glance</h2>
  <div class="sys-grid">{cards}</div>
  </div>
</section>
<section class="band band-tint">
  <div class="wrap">
  <p class="eyebrow">Stay current</p>
  <h2>Latest changes</h2>
  <div class="change-list">{changes}</div>
  <p><a class="btn" href="/changes/">See every change →</a></p>
  </div>
</section>
{AD_BOT}
<section class="band band-white">
  <div class="wrap">
  <p class="eyebrow">The method</p>
  <h2>How ETA Atlas works</h2>
  <div class="steps-grid">
    <div class="step"><span class="step-n">1</span><h3>Check</h3><p>Pick your passport and destination above — or open your passport's page for the full picture across all nine systems.</p></div>
    <div class="step"><span class="step-n">2</span><h3>Compare the price</h3><p>Every system page shows the official fee. If a site asks for much more, you are looking at a commercial copy, not the government.</p></div>
    <div class="step"><span class="step-n">3</span><h3>Apply officially</h3><p>We link only to the one official government address for each system. We never take applications ourselves.</p></div>
  </div>
  </div>
</section>
<section class="band band-tint">
  <div class="wrap">
  <p class="eyebrow">Good to know</p>
  <h2>Common questions</h2>
  {faq_html(HOME_FAQ)}
  </div>
</section>
<section class="band band-ink closing">
  <div class="wrap">
    <p class="eyebrow eyebrow-on-dark">ETA Atlas</p>
    <h2>Know what you need before you fly.</h2>
    <p class="closing-lede">Find out exactly what you need to fly — one free check across nine systems and 32 passports, at official fees.</p>
    <p><a class="btn btn-on-dark" href="/#checker">Check your trip →</a></p>
    <p class="closing-note">Independent guide, not a government website. We never take applications and never charge for anything — we show you what you need and send you to the one official government address. Always confirm on the official site before you travel: start from <a href="/official-links/" style="color:#FFD500">our official links page</a>.</p>
  </div>
</section>
{directory()}
</main>
{footer()}
"""
    extra = faq_schema(HOME_FAQ) + website_schema() + web_schema("ETA Atlas", desc, "/") + data_js + \
        '<script src="/assets/js/my-routes.js" defer></script>\n' \
        '<script src="/assets/js/apply-by.js" defer></script>\n' \
        '<script src="/assets/js/checker.js" defer></script>\n'
    return head(title, desc, "/", extra) + body

def page_systems_index():
    rows = ""
    for s in SYSTEMS:
        rows += (f'<tr><td><a href="/systems/{s["slug"]}/"><strong>{s["name"]}</strong></a></td>'
                 f'<td>{s["dest"]}</td><td>{s["status"]}</td><td>{s["fee"]}</td><td>{s["validity"]}</td></tr>')
    title = "All Travel Authorisations: ETIAS, UK ETA, ESTA, eTA | ETA Atlas"
    desc = "Every travel authorisation in one list: ETIAS, EES, UK ETA, ESTA, Canada eTA, Australia ETA, NZeTA, K-ETA, ETA-IL — status, official fee and validity."
    body = f"""{header("/systems/")}
<main id="main" tabindex="-1">
<section class="wrap page-head">
  <h1>All travel authorisation systems</h1>
  <p class="lede">Nine systems decide whether millions of visa-free travellers can board a plane. Here is each one — what it is, whether it is live, what it officially costs, and how long it lasts. Open any system for the full guide.</p>
</section>
{AD_TOP}
<section class="wrap">
  <div class="table-scroll"><table class="data-table">
    <thead><tr><th>System</th><th>Destination</th><th>Status</th><th>Official fee</th><th>Valid for</th></tr></thead>
    <tbody>{rows}</tbody>
  </table></div>
  <p class="muted">Fees and statuses checked on {CHECKED} against official sources. If a website quotes you a very different price, it is not the government.</p>
  <h2>Questions about the systems</h2>
  {faq_html(HOME_FAQ[:3])}
  <div class="guide-strip">
    <a href="/#checker"><strong>Which one do you need?</strong><span>Passport + destination, one free check →</span></a>
    <a href="/compare/"><strong>Compare fees side by side</strong><span>All nine systems in one table →</span></a>
    <a href="/guides/when-to-apply/"><strong>When should you apply?</strong><span>Processing times and apply-by dates →</span></a>
  </div>
</section>
{AD_BOT}
</main>
{footer()}
"""
    return head(title, desc, "/systems/", faq_schema(HOME_FAQ[:3]) + web_schema(title, desc, "/systems/") + crumbs_schema([("Home", "/"), ("All Systems", "/systems/")])) + body

def page_system(s):
    steps = "".join(f"<li>{x}</li>" for x in s["steps"])
    notes = "".join(f"<li>{x}</li>" for x in s["notes"])
    others = "".join(
        f'<a class="mini-card" href="/systems/{o["slug"]}/"><strong>{o["name"]}</strong><span>{o["dest"]}</span></a>'
        for o in SYSTEMS if o["slug"] != s["slug"])
    # Query-led titles for the systems travellers search for most; fees are
    # the checked 8 Dec 2026 official fees already published below.
    title = {
        "uk-eta": "UK ETA: Do You Need One? £20 Fee & Official Site | ETA Atlas",
        "esta": "ESTA USA: Who Needs It? $40.62 Fee & Official Site | ETA Atlas",
        "etias": "ETIAS Europe: Not Started Yet — €20 Fee, Who Needs It | ETA Atlas",
        "canada-eta": "Canada eTA: Who Needs It? CA$7 Fee & Official Site | ETA Atlas",
    }.get(s["slug"], f'{s["name"]} ({s["dest"]}): Who Needs It, Fee & Official Site | ETA Atlas')
    if len(title) > 68: title = f'{s["name"]} — {s["dest"]}: Fee & Official Site | ETA Atlas'
    fee_short = s["fee"].split("(")[0].strip()
    article = "a" if s["slug"] == "uk-eta" else ("an" if s["name"][0] in "AEIOUN" else "a")
    fee_desc = {"ees": "Free", "nzeta": "NZ$17 by app / NZ$23 online",
                "australia-eta": "AUD 20"}.get(s["slug"], fee_short)
    desc = f'Do you need {article} {s["name"]} for {s["dest"]}? Official fee {fee_desc}, valid {s["validity"].split(",")[0].lower()}. Apply only on {s["official_label"]}. Checked {CHECKED}.'
    if s["slug"] == "ees":
        desc = f'EES Europe: live at Schengen borders since 10 April 2026, free, nothing to apply for — fingerprints and photo at the border. Checked {CHECKED}.'
    if len(desc) > 160:
        desc = f'{s["name"]} ({s["dest"]}): who needs it, the official fee, validity and the one official site. Checked {CHECKED}.'
    extra_links = {
        "etias": '<a href="/guides/ees-vs-etias/"><strong>EES vs ETIAS — do you need both?</strong><span>One is live at the border, the other does not exist yet →</span></a><a href="/tools/schengen-calculator/"><strong>Count your 90/180 days</strong><span>The allowance EES now counts automatically →</span></a>',
        "ees": '<a href="/guides/ees-vs-etias/"><strong>EES vs ETIAS — do you need both?</strong><span>Border record vs pre-travel authorisation →</span></a><a href="/tools/schengen-calculator/"><strong>Count your 90/180 days</strong><span>Days used, days left, last legal day →</span></a>',
    }.get(s["slug"], '<a href="/do-children-need-their-own-eta-esta/"><strong>Do babies need their own?</strong><span>Yes — every traveller, every passport →</span></a><a href="/compare/"><strong>Compare all nine systems</strong><span>Fees, validity and official sites side by side →</span></a>')
    body = f"""{header("/systems/")}
<main id="main" tabindex="-1">
<section class="wrap page-head">
  <p class="crumb"><a href="/systems/">All systems</a> / {s["name"]}</p>
  <h1>{s["name"]} — {s["dest"]}</h1>
  <p class="lede">{s["status_line"]}</p>
  {answer_box(f'{s["status_line"]} Official fee: {s["fee"]}. Valid: {s["validity"]}. Stay: {s["stay"]}.')}
  <div class="official-box">
    <p><strong>Apply only here:</strong> <a href="{s["official"]}" target="_blank" rel="noopener">{s["official_label"]}</a> — run by {s["operator"]}. Every other address is a commercial copy.</p>
  </div>
</section>
{AD_TOP}
<section class="wrap">
  <div class="table-scroll"><table class="data-table facts">
    <tbody>
      <tr><th>Status</th><td>{s["status"]}</td></tr>
      <tr><th>Official fee</th><td>{s["fee"]}</td></tr>
      <tr><th>Valid for</th><td>{s["validity"]}</td></tr>
      <tr><th>Stay allowed</th><td>{s["stay"]}</td></tr>
      <tr><th>Processing</th><td>{s["processing"]}</td></tr>
      <tr><th>Run by</th><td>{s["operator"]}</td></tr>
    </tbody>
  </table></div>
  <h2>Who needs a {s["name"]}?</h2>
  <p>{s["who"]}</p>
  <p>Not sure about your passport? <a href="/passports/">Open your passport's page</a> — it shows your answer for all nine systems at once.</p>
  <div class="guide-strip">
    <a href="/tools/trip-cost/"><strong>What will your whole trip cost?</strong><span>Total every stop and traveller at official fees →</span></a>
    <a href="/guides/when-to-apply/"><strong>When should you apply?</strong><span>Official processing times and your apply-by date →</span></a>
    <a href="/transit/"><strong>Only changing planes?</strong><span>Transit and layover rules for every system →</span></a>
    <a href="/tools/scam-checker/"><strong>Is that application site real?</strong><span>Test its address and price for free →</span></a>
    {extra_links}
  </div>
{AD_BOT}
  <h2>How to apply</h2>
  <ol class="apply-steps">{steps}</ol>
  <h2>Good to know</h2>
  <ul class="notes">{notes}</ul>
  <h2>Questions about {s["name"]}</h2>
  {faq_html(s["faq"])}
  <p class="src">Source: {s["source"]}. Checked on {CHECKED}.</p>
  <h2>The other systems</h2>
  <div class="mini-grid">{others}</div>
</section>
</main>
{footer()}
"""
    extra = faq_schema(s["faq"]) + web_schema(title, desc, f'/systems/{s["slug"]}/') + crumbs_schema([("Home", "/"), ("All Systems", "/systems/"), (s["name"], f'/systems/{s["slug"]}/')])
    return head(title, desc, f'/systems/{s["slug"]}/', extra) + body

def page_compare():
    rows = ""
    for s in SYSTEMS:
        rows += (f'<tr><td><a href="/systems/{s["slug"]}/"><strong>{s["name"]}</strong></a></td>'
                 f'<td>{s["dest"]}</td><td>{s["status"]}</td><td>{s["fee"]}</td>'
                 f'<td>{s["validity"]}</td><td>{s["stay"]}</td>'
                 f'<td><a href="{s["official"]}" target="_blank" rel="noopener">{s["official_label"]}</a></td></tr>')
    title = "ETIAS vs UK ETA vs ESTA vs eTA Compared | ETA Atlas"
    desc = "Every travel authorisation side by side: ETIAS, UK ETA, ESTA, Canada eTA, Australia ETA, NZeTA, K-ETA, ETA-IL — fees, validity and the official site."
    body = f"""{header("/compare/")}
<main id="main" tabindex="-1">
<section class="wrap page-head">
  <h1>All travel authorisations, compared</h1>
  <p class="lede">The names sound alike and the systems are easy to confuse — that confusion is exactly how copycat sites overcharge. This table is the whole family in one place, at official prices.</p>
</section>
{AD_TOP}
<section class="wrap">
  <div class="table-scroll"><table class="data-table">
    <thead><tr><th>System</th><th>Destination</th><th>Status</th><th>Official fee</th><th>Valid for</th><th>Stay</th><th>Apply at</th></tr></thead>
    <tbody>{rows}</tbody>
  </table></div>
  <h2>The three rules that keep you safe</h2>
  <ul class="notes">
    <li><strong>One system, one destination.</strong> An ESTA does not open Europe; a UK ETA does not open the US. A trip can need two or three separate authorisations.</li>
    <li><strong>The fee is the tell.</strong> If the price is far above the official fee in this table, you are on a commercial copy of the form.</li>
    <li><strong>None of them is a visa.</strong> If your nationality needs a visa for a destination, an authorisation is never a shortcut around it.</li>
  </ul>
  <p class="muted">Checked on {CHECKED} against official sources.</p>
  <div class="guide-strip">
    <a href="/guides/ees-vs-etias/"><strong>EES vs ETIAS — the pair everyone mixes up</strong><span>Border record vs pre-travel authorisation, and which one applies to you →</span></a>
    <a href="/tools/trip-cost/"><strong>Compare the total, not just the fee</strong><span>Family and multi-stop totals at official prices →</span></a>
    <a href="/do-children-need-their-own-eta-esta/"><strong>Do babies need their own?</strong><span>Yes — per traveller, per passport →</span></a>
  </div>
  <h2>Questions about comparing systems</h2>
  {faq_html([HOME_FAQ[1], HOME_FAQ[3], HOME_FAQ[0]])}
</section>
{AD_BOT}
</main>
{footer()}
"""
    return head(title, desc, "/compare/", faq_schema([HOME_FAQ[1], HOME_FAQ[3], HOME_FAQ[0]]) + web_schema(title, desc, "/compare/") + crumbs_schema([("Home", "/"), ("Compare", "/compare/")])) + body

TRANSIT_FAQ = [
 ("Do I need an ESTA just to change planes in the US?",
  "Yes. The United States has no airside transit: every passenger passes immigration, so Visa Waiver travellers need an approved ESTA even for a one-hour connection, and everyone else needs a visa."),
 ("Do I need a UK ETA for a layover in London?",
  "Only if you pass through UK border control — for example to collect bags or change airports. Staying airside on a single ticket does not need an ETA (or a visa), but landside transit does."),
 ("Does a Canada eTA cover transit?",
  "Yes — the eTA is for flying to OR through Canada. If your nationality needs a visa instead, a transit visa covers connections of under 48 hours."),
 ("Can I transit Australia without a visa?",
  "Some passports can: travellers from listed countries — including Indonesia, the Philippines, Thailand, South Africa, the UAE and Hong Kong — can transit without a visa if they stay airside and leave within 8 hours. Everyone else needs a Transit visa (subclass 771)."),
 ("Do I need an NZeTA to change planes in Auckland?",
  "Transit-waiver nationals — including Thailand, the Philippines and Indonesia — need an NZeTA for Auckland transit even though they need a full visitor visa to enter New Zealand. The IVL is not charged for transit."),
 ("Do I need anything to connect through a Schengen airport?",
  "Most travellers do not, but nationals of certain countries — India and Pakistan among them — need an airport transit visa (ATV) just to change planes in the Schengen area. Check your nationality before booking a European connection."),
]

def page_transit():
    title = "Transit Rules — When a Layover Needs an ETA, ESTA or eTA | ETA Atlas"
    desc = "Changing planes in the US, UK, Canada, Australia, New Zealand or Europe? When a layover needs an ESTA, ETA, eTA or transit visa — and when it does not."
    body = f"""{header("/transit/")}
<main id="main" tabindex="-1">
<section class="wrap page-head">
  <h1>Transit: when a layover needs an authorisation</h1>
  <p class="lede">You are not visiting — you are just changing planes. Some countries still want an authorisation before you board; others only care if you cross the border. Here is the rule for each hub, from the official sources behind this site.</p>
</section>
{AD_TOP}
<section class="wrap">
  <div class="table-scroll"><table class="data-table">
    <thead><tr><th>Transit hub</th><th>Airside connection (you do not cross the border)</th><th>Landside connection (you cross the border)</th></tr></thead>
    <tbody>
      <tr><td><strong>United States</strong></td><td colspan="2">There is no airside transit in the US — everyone enters. Visa Waiver travellers need an <a href="/systems/esta/">ESTA</a>; everyone else needs a US visa.</td></tr>
      <tr><td><strong>United Kingdom</strong></td><td>No ETA needed if you stay airside.</td><td><a href="/systems/uk-eta/">UK ETA</a> (£20) if you are visa-free; a transit visa if you are not.</td></tr>
      <tr><td><strong>Canada</strong></td><td colspan="2">The <a href="/systems/canada-eta/">eTA</a> (CA$7) covers flying through Canada; visa-required nationals use a transit visa instead.</td></tr>
      <tr><td><strong>Australia</strong></td><td>Listed passports (incl. Indonesia, Philippines, Thailand, South Africa, UAE, Hong Kong) can transit without a visa, airside, out within 8 hours; others need a Transit visa (771).</td><td>A visitor visa or an <a href="/systems/australia-eta/">ETA/eVisitor</a> if your passport is eligible.</td></tr>
      <tr><td><strong>New Zealand</strong></td><td>Visa-waiver and transit-waiver nationals need an <a href="/systems/nzeta/">NZeTA</a> for Auckland transit (no IVL for transit).</td><td>Visitor visa, unless you are visa-waiver.</td></tr>
      <tr><td><strong>Schengen Europe</strong></td><td>Most nationals connect freely; some — including India and Pakistan — need an airport transit visa (ATV).</td><td>A Schengen visa, or visa-free entry counted by <a href="/systems/ees/">EES</a>.</td></tr>
      <tr><td><strong>South Korea</strong></td><td>No K-ETA if you stay airside and do not enter Korea.</td><td><a href="/systems/k-eta/">K-ETA</a> rules apply exactly as for a visit.</td></tr>
      <tr><td><strong>Israel</strong></td><td>No ETA-IL if you stay airside and do not enter Israel.</td><td><a href="/systems/eta-il/">ETA-IL</a> rules apply exactly as for a visit.</td></tr>
    </tbody>
  </table></div>
  <h2>Questions about transit</h2>
  {faq_html(TRANSIT_FAQ)}
  <p class="src">Sources: CBP, GOV.UK, IRCC, Australian Department of Home Affairs, Immigration New Zealand and the European Commission — the same official sources as the system pages. Checked on {CHECKED}. Airline rules and airport layouts can change whether a connection is truly airside — confirm with your airline before you fly.</p>
</section>
{AD_BOT}
</main>
{footer()}
"""
    return head(title, desc, "/transit/", faq_schema(TRANSIT_FAQ) + web_schema(title, desc, "/transit/") + crumbs_schema([("Home", "/"), ("Transit", "/transit/")])) + body

def page_changes():
    items = ""
    for date, title_, body_, src in CHANGES:
        items += (f'<article class="change-item"><p class="change-date">{date}</p>'
                  f'<h3>{title_}</h3><p>{body_}</p><p class="src">Source: {src}</p></article>')
    title = "What Changed — Travel Authorisation News, Fees & Delays | ETA Atlas"
    desc = "A dated log of every travel authorisation change: ETIAS delays, ESTA and UK ETA fee rises, K-ETA extensions and EES milestones — each with its official source."
    body = f"""{header("/changes/")}
<main id="main" tabindex="-1">
<section class="wrap page-head">
  <h1>What changed</h1>
  <p class="lede">Travel authorisations change constantly — fees rise, launches slip, exemptions get extended. This is the dated, sourced log we keep so the rest of the site never goes quietly stale.</p>
</section>
{AD_TOP}
<section class="wrap">
  <div class="change-list">{items}</div>
</section>
{AD_BOT}
</main>
{footer()}
"""
    return head(title, desc, "/changes/", web_schema(title, desc, "/changes/") + crumbs_schema([("Home", "/"), ("What changed", "/changes/")])) + body

def page_official_links():
    rows = ""
    for s in SYSTEMS:
        rows += (f'<tr><td><a href="/systems/{s["slug"]}/"><strong>{s["name"]}</strong></a></td>'
                 f'<td>{s["dest"]}</td><td><a href="{s["official"]}" target="_blank" rel="noopener">{s["official_label"]}</a></td>'
                 f'<td>{s["fee"]}</td></tr>')
    title = "Official Application Sites Only — Avoid ETA & ESTA Scams | ETA Atlas"
    desc = "The one official address for every travel authorisation — UK ETA, ESTA, eTA, Australia ETA, NZeTA, K-ETA, ETA-IL — and how to spot copycat sites."
    body = f"""{header("/official-links/")}
<main id="main" tabindex="-1">
<section class="wrap page-head">
  <h1>Official links — and how to spot a fake</h1>
  <p class="lede">For every system there is exactly one official place to apply. Everything else is a business copying the form and adding its own charge — sometimes four times the real fee. Bookmark this page and apply only from here.</p>
</section>
{AD_TOP}
<section class="wrap">
  <div class="table-scroll"><table class="data-table">
    <thead><tr><th>System</th><th>Destination</th><th>The only official address</th><th>Official fee</th></tr></thead>
    <tbody>{rows}</tbody>
  </table></div>
  <h2>Five signs you are on a copycat site</h2>
  <ul class="notes">
    <li><strong>The price is wrong.</strong> Compare it with the official fee above. ESTA is $40.62, not $160; the UK ETA is £20, not £79.</li>
    <li><strong>The address is almost right.</strong> Look-alike domains add words like "online", "apply" or "official" around the real name. Government addresses end in .gov, .gov.uk, .gc.ca, .gov.au, .govt.nz, .go.kr, .gov.il — or europa.eu for the EU.</li>
    <li><strong>It sells urgency.</strong> "Express processing", countdown timers and call-centre upsells do not exist on the real systems.</li>
    <li><strong>It offers ETIAS today.</strong> ETIAS is not in operation. There is no application to sell, at any price.</li>
    <li><strong>It came from an ad.</strong> Search ads for these terms are dominated by intermediaries. Type the official address yourself, or start from this page.</li>
  </ul>
  <div class="guide-strip">
    <a href="/tools/scam-checker/"><strong>Test a site before you pay</strong><span>Paste its address for a free verdict →</span></a>
    <a href="/systems/etias/"><strong>ETIAS is not open</strong><span>Anyone selling it today is a scam →</span></a>
  </div>
  <h2>Questions about official sites</h2>
  {faq_html(SCAM_FAQ[:3])}
</section>
{AD_BOT}
</main>
{footer()}
"""
    return head(title, desc, "/official-links/", faq_schema(SCAM_FAQ[:3]) + web_schema(title, desc, "/official-links/") + crumbs_schema([("Home", "/"), ("Official links", "/official-links/")])) + body

def page_passports_index():
    cards = "".join(
        f'<a class="mini-card" href="/passports/{p["slug"]}/"><strong>{p["name"]}</strong><span>passport →</span></a>'
        for p in PASSPORTS)
    title = "Travel Authorisations by Passport | ETA Atlas"
    desc = "What 32 passports need for Europe, the UK, the US, Canada, Australia, New Zealand, Korea and Israel — US, UK, German, Australian, Japanese, Indian and more."
    body = f"""{header("/passports/")}
<main id="main" tabindex="-1">
<section class="wrap page-head">
  <h1>What does your passport need?</h1>
  <p class="lede">Every passport page shows the answer for all nine systems at once — what to apply for, what is not needed, and where a full visa is required instead.</p>
</section>
{AD_TOP}
<section class="wrap">
  <div class="mini-grid">{cards}</div>
  <p class="muted">Travelling on a different passport? The rules follow the passport you travel on, not where you live. Dual citizens: check the passport you will actually use for each trip.</p>
  <div class="guide-strip">
    <a href="/passports/pakistan/"><strong>Pakistan passport answers</strong><span>UK, USA, Europe, Canada and more →</span></a>
    <a href="/tools/passport-check/"><strong>Will your passport dates pass?</strong><span>3-month, 6-month and 10-year rules →</span></a>
    <a href="/transit/"><strong>Changing planes on the way?</strong><span>Layover rules by hub →</span></a>
  </div>
  <h2>Questions by passport</h2>
  {faq_html([HOME_FAQ[3], HOME_FAQ[4], FAQ_PAGE[8]])}
</section>
{AD_BOT}
</main>
{footer()}
"""
    return head(title, desc, "/passports/", faq_schema([HOME_FAQ[3], HOME_FAQ[4], FAQ_PAGE[8]]) + web_schema(title, desc, "/passports/") + crumbs_schema([("Home", "/"), ("By passport", "/passports/")])) + body

def page_passport(p):
    need = [SYS[slug] for slug in [s["slug"] for s in SYSTEMS] if verdict(p, slug)[0] in ("need", "future", "exempt", "conditional")]
    title = f'{p["name"]} Passport: UK ETA, ESTA, ETIAS & Visa Answers | ETA Atlas'
    if len(title) > 68: title = f'{p["name"]} Passport: ETA & Visa Answers | ETA Atlas'
    desc = f'{p["name"]} passport: ETA or visa for the UK, USA, Europe, Canada, Australia, New Zealand, Korea and Israel — nine answers, official fees. Checked {CHECKED}.'
    if len(desc) > 160:
        desc = f'{p["name"]} passport: what you need for Europe, the UK, US, Canada, Australia, NZ, Korea and Israel — official fees and links. Checked {CHECKED}.'
    # Direct-answer summary + FAQ, generated only from this passport's
    # existing verdicts below — no new facts.
    codes = [verdict(p, s["slug"])[0] for s in SYSTEMS]
    n_apply = codes.count("need")
    n_visa = codes.count("visa")
    n_none = codes.count("none") + codes.count("exempt")
    parts = []
    if n_apply: parts.append(f'{n_apply} of the nine systems need an application before you fly')
    if n_visa: parts.append(f'{n_visa} need a full visa instead')
    if n_none: parts.append(f'{n_none} need nothing')
    article = "an" if p["name"][0] in "AEIO" else "a"  # United/UAE take "a"
    summary = (f'On {article} {p["name"]} passport: ' + "; ".join(parts) +
               '. Every answer, fee and official link is in the table below.')
    faq = []
    for slug, q in [("uk-eta", f'Does a {p["name"]} passport need a UK ETA?'),
                    ("esta", f'Does a {p["name"]} passport need an ESTA for the USA?'),
                    ("etias", f'Does a {p["name"]} passport need ETIAS for Europe?'),
                    ("canada-eta", f'Does a {p["name"]} passport need a Canada eTA?')]:
        _code, head_line, detail = verdict(p, slug)
        faq.append((q, f'{head_line}. {detail}'))
    body = f"""{header("/passports/")}
<main id="main" tabindex="-1">
<section class="wrap page-head">
  <p class="crumb"><a href="/passports/">By passport</a> / {p["name"]}</p>
  <h1>{p["name"]} passport — your nine answers</h1>
  <p class="lede">Travelling on a {p["name"]} passport, here is what each destination's system means for you — what to apply for before you fly, what happens at the border, and where you need a full visa instead.</p>
  {answer_box(summary)}
</section>
{AD_TOP}
<section class="wrap">
  <div class="table-scroll"><table class="data-table verdicts">
    <thead><tr><th>System</th><th>Your answer</th></tr></thead>
    <tbody>{verdict_rows(p)}</tbody>
  </table></div>
  <p class="muted">Checked on {CHECKED} against official sources. Rules follow the passport you travel on and can change — confirm on the official site before booking.</p>
  <div class="guide-strip">
    <a href="/tools/trip-cost/"><strong>Total your trip at official fees</strong><span>Every stop, every traveller, one honest total →</span></a>
    <a href="/guides/when-to-apply/"><strong>When to apply</strong><span>Processing times and your apply-by date →</span></a>
    <a href="/tools/passport-check/"><strong>Will your passport dates pass?</strong><span>3-month, 6-month and 10-year rules tested →</span></a>
    <a href="/transit/"><strong>Changing planes on the way?</strong><span>Layover rules that catch travellers out →</span></a>
    <a href="/tools/scam-checker/"><strong>Is that application site real?</strong><span>Test its address and price for free →</span></a>
    <a href="/do-children-need-their-own-eta-esta/"><strong>Travelling with children?</strong><span>Every traveller needs their own authorisation →</span></a>
  </div>
{AD_BOT}
  <h2>Questions for {p["name"]} passport holders</h2>
  {faq_html(faq)}
</section>
</main>
{footer()}
"""
    return head(title, desc, f'/passports/{p["slug"]}/', faq_schema(faq) + web_schema(title, desc, f'/passports/{p["slug"]}/') + crumbs_schema([("Home", "/"), ("By passport", "/passports/"), (p["name"], f'/passports/{p["slug"]}/')])) + body

def page_faq():
    title = "ETA, ESTA & ETIAS FAQ — Questions Answered | ETA Atlas"
    desc = "Answers to the questions travellers ask most: Is ETIAS live? What does ESTA cost in 2026? How do I spot a fake application site? Checked 8 December 2026."
    body = f"""{header("/faq/")}
<main id="main" tabindex="-1">
<section class="wrap page-head">
  <h1>Frequently asked questions</h1>
  <p class="lede">The questions travellers ask most about the new authorisation systems — answered in plain words, at official prices.</p>
</section>
{AD_TOP}
<section class="wrap">
  {faq_html(FAQ_PAGE, level=2)}
</section>
{AD_BOT}
</main>
{footer()}
"""
    return head(title, desc, "/faq/", faq_schema(FAQ_PAGE) + web_schema(title, desc, "/faq/") + crumbs_schema([("Home", "/"), ("FAQ", "/faq/")])) + body

def page_about():
    title = "About ETA Atlas — What This Site Is (and Is Not)"
    desc = "ETA Atlas is an independent, free guide to travel authorisations. We never take applications or charge fees — we send you to the official government site."
    body = f"""{header("/about/")}
<main id="main" tabindex="-1">
<section class="wrap page-head">
  <h1>About ETA Atlas</h1>
</section>
{AD_TOP}
<section class="wrap">
  <p>ETA Atlas exists because travelling got more complicated. In a few years, visa-free trips to Europe, the UK, the US, Canada, Australia, New Zealand, South Korea and Israel each gained an online authorisation — with different names, fees, validity and official websites. Governments publish the facts, but scattered across nine systems and a dozen portals; commercial copycat sites filled the gap by charging travellers several times the official fee for the same form.</p>
  <p>This site does one job: for your passport and your destination, it tells you <strong>what you need, what it officially costs, and the one official address to apply on</strong> — and it keeps a dated log of every change, because these systems change constantly.</p>
  <h2>What we are not</h2>
  <ul class="notes">
    <li>Not a government website, and not connected to any government.</li>
    <li>Not an application service. We never take applications, documents or payments.</li>
    <li>Not immigration advice. For personal cases, use the official site or a licensed adviser.</li>
  </ul>
  <h2>How we keep it honest</h2>
  <ul class="notes">
    <li>Every fact comes from an official or primary source, named on the page.</li>
    <li>Every page carries the date it was checked. Fees here are the official fees — never an intermediary's price.</li>
    <li>The <a href="/changes/">change log</a> records each fee rise, delay and extension with its source, so updates are visible, not silent.</li>
  </ul>
  <p>ETA Atlas is part of a small fleet of free tools. It is supported by advertising, which is always labelled.</p>
</section>
{AD_BOT}
</main>
{footer()}
"""
    return head(title, desc, "/about/", web_schema(title, desc, "/about/") + crumbs_schema([("Home", "/"), ("About", "/about/")])) + body

def page_privacy():
    title = "Privacy — ETA Atlas"
    desc = "ETA Atlas collects no personal data: the checker runs in your browser, there are no accounts and no application forms. Advertising slots are labelled."
    body = f"""{header("/privacy/")}
<main id="main" tabindex="-1">
<section class="wrap page-head">
  <h1>Privacy</h1>
</section>
{AD_TOP}
<section class="wrap">
  <h2>The short version</h2>
  <p>ETA Atlas has no accounts, no forms and no applications. The trip checker runs entirely in your browser — the passport and destination you pick are never sent anywhere. The only thing ever stored is a route — or a group check — you choose to save under “My routes” on the homepage: it is kept in your own browser (localStorage) on your own device, it never reaches us, and you can remove a route or clear all saved routes at any time from the same panel. A travel date typed into the checker is used only in your browser to work out an apply-by date and a calendar file; it is never stored or sent anywhere. The trip-cost calculator and the guides work the same way: a share link you choose to copy carries only the stops and traveller counts you picked, in the link itself — nothing is sent to us.</p>
  <h2>What we do not collect</h2>
  <ul class="notes">
    <li>No names, passport numbers, dates of birth or travel dates — the site never asks for them.</li>
    <li>No sign-ups, no newsletters, no contact forms.</li>
  </ul>
  <h2>Advertising</h2>
  <p>The site is supported by advertising. Ad slots are labelled "Advertisement" and are served by our advertising partner; that partner may use cookies to measure and personalise ads, as described in its own privacy policy. We never sell — or even hold — personal data.</p>
  <h2>Links to official sites</h2>
  <p>When you follow a link to a government site, that site's own privacy policy applies. Always check the address bar: you should be on the official domain listed on our <a href="/official-links/">official links</a> page.</p>
</section>
{AD_BOT}
</main>
{footer()}
"""
    return head(title, desc, "/privacy/", web_schema(title, desc, "/privacy/") + crumbs_schema([("Home", "/"), ("Privacy", "/privacy/")])) + body

TOOLS_JS = '<script src="/assets/js/tools.js" defer></script>\n'

SCHENGEN_FAQ = [
 ("How does the 90/180 rule actually work?",
  "On any day you are in the Schengen area, count back 180 days including that day and add up every day you were present. The total must never pass 90. It is a rolling window, not a fixed six months — leaving does not reset it; a past day only stops counting once it is more than 180 days behind the day you check."),
 ("Do my entry and exit days count?",
  "Yes. Under the Schengen Borders Code (Regulation (EU) 2016/399, Article 6), the entry date is your first day of stay and the exit date is your last — a Friday-to-Monday trip uses 4 days, however late you land or early you leave."),
 ("Does the calculator cover all Schengen countries together?",
  "Yes. The 90 days are one allowance shared across all 29 Schengen countries, not 90 per country. Days in Ireland and Cyprus do not count — they are not in Schengen."),
 ("What if I have a residence permit or long-stay visa?",
  "Days spent in Schengen under a residence permit or a long-stay (type D) visa are not counted by the 90/180 rule — do not enter those trips here. This calculator covers short stays only."),
 ("Is this calculator official?",
  "No — ETA Atlas is an independent guide, and this tool applies the same rule and counting method as the European Commission's own short-stay calculator. The border authority's count is the one that decides; since April 2026 the EES records every entry and exit and counts automatically."),
]

SCAM_FAQ = [
 ("How can I tell if an ETA or ESTA website is official?",
  "Compare the address, letter by letter, with the official one: esta.cbp.dhs.gov for ESTA, gov.uk for the UK ETA, canada.ca for Canada's eTA, travel-europe.europa.eu for ETIAS, k-eta.go.kr for K-ETA, israel-entry.piba.gov.il for ETA-IL, nzeta.immigration.govt.nz for NZeTA. Then compare the price with the official fee. A wrong address or a higher price means it is not the government."),
 ("Are intermediary sites illegal?",
  "Not always — some are registered businesses that submit the same form for a large service fee. But many imitate government branding, and some simply collect passport and card data. GOV.UK warns travellers to avoid sites that imitate government services, and no intermediary can get you a faster decision."),
 ("A site is selling ETIAS applications now. Is it real?",
  "No. ETIAS is not in operation and no launch date has been set; the EU will announce the date several months in advance. There is no application to sell today, at any price."),
 ("I already paid a copycat site. What should I do?",
  "Contact your bank promptly and explain the charge; keep screenshots and emails. Check whether an application was actually submitted by verifying your status on the official site. If you shared passport scans or passwords, change the passwords and watch for identity misuse."),
 ("Why do scam sites rank above the official site?",
  "Search ads. In a November 2026 scan of UK ETA searches, every advertisement shown was from a private site, with prices up to £173 for the £20 ETA. Type the official address yourself instead of clicking ads."),
]

PASSPORT_FAQ = [
 ("What is the Schengen 10-year rule?",
  "Schengen requires your passport to have been issued within the 10 years before the day you enter — separately from its expiry date. Passports issued with added months (older UK passports, for example) can be more than 10 years old while still 'in date', and Schengen refuses them at entry."),
 ("What is the 6-month rule?",
  "Many countries require your passport to stay valid for at least 6 months beyond your travel dates. Among the destinations on this site, South Korea and Israel apply 6-month guidance; New Zealand asks for 3 months beyond departure; the UK, US (for Six-Month Club passports), Canada and Australia ask only that it covers your stay."),
 ("My passport passes here. Can the airline still refuse me?",
  "Yes — airlines are fined for carrying passengers a country refuses, so some apply stricter checks than the destination's own rule. Treat a pass here as 'meets the destination's published rule', and renew early if you are anywhere near a limit."),
 ("Does this checker store my dates?",
  "No. It runs entirely in your browser; your passport and travel dates are never stored or sent anywhere."),
]

def page_tools_index():
    title = "Free Traveller Tools: Schengen, Scam, Passport, Cost | ETA Atlas"
    desc = "Four free tools in your browser: Schengen 90/180 calculator, scam-site checker, passport dates checker and a family trip-cost calculator at official fees."
    body = f"""{header("/tools/")}
<main id="main" tabindex="-1">
<section class="wrap page-head">
  <h1>Free traveller tools</h1>
  <p class="lede">The four checks travellers ask us for most — now as tools, not articles. Each one runs entirely in your browser: nothing you enter is stored or sent anywhere.</p>
</section>
{AD_TOP}
<section class="wrap">
  <div class="tools-grid">
    <a class="tool-card" href="/tools/schengen-calculator/"><span class="tool-kicker">Europe · 90/180</span><span class="tool-name">Schengen Day Calculator</span><span class="tool-desc">Add your past trips and a planned trip — get your days used, days left, and your last legal day, counted the EES way.</span><span class="tool-go">Count my days →</span></a>
    <a class="tool-card" href="/tools/scam-checker/"><span class="tool-kicker">Stay safe</span><span class="tool-name">Scam-Site Checker</span><span class="tool-desc">Paste any “ETA / ESTA / ETIAS” website address and get a verdict in seconds — plus a price check against the official fee.</span><span class="tool-go">Test a site →</span></a>
    <a class="tool-card" href="/tools/passport-check/"><span class="tool-kicker">Before you book</span><span class="tool-name">Passport Dates Checker</span><span class="tool-desc">Schengen's 3-month + 10-year rule, New Zealand's 3 months, the 6-month rules — your passport dates tested against your destination.</span><span class="tool-go">Check my passport →</span></a>
    <a class="tool-card" href="/tools/trip-cost/"><span class="tool-kicker">Family &amp; multi-stop</span><span class="tool-name">Trip Cost Calculator</span><span class="tool-desc">Every stop, every traveller — your total at official government fees, per currency, with a copyable, printable checklist.</span><span class="tool-go">Total my trip →</span></a>
  </div>
  <div class="guide-strip">
    <a href="/guides/ees-vs-etias/"><strong>EES vs ETIAS — do you need both?</strong><span>Two picks, one clear answer →</span></a>
    <a href="/guides/when-to-apply/"><strong>How long does approval take?</strong><span>Processing times and apply-by dates →</span></a>
  </div>
  <h2>Why these four?</h2>
  <ul class="notes">
    <li><strong>Days:</strong> since April 2026 the EES counts your Schengen days automatically — an overstay is detected, not debated. Counting them yourself first is the only defence.</li>
    <li><strong>Scams:</strong> copycat sites charge up to 8 times the official fee, and sell an ETIAS that does not exist yet. A 10-second address check beats a £150 lesson.</li>
    <li><strong>Dates:</strong> a passport can be “in date” and still be refused — Schengen's 10-year issue rule catches travellers every week.</li>
    <li><strong>Totals:</strong> fees are per person and per stop, in different currencies — a family of four on a three-stop trip can owe four separate government charges. The calculator adds them honestly, currency by currency.</li>
  </ul>
  <h2>Questions about these tools</h2>
  {faq_html([SCHENGEN_FAQ[4], SCAM_FAQ[2], PASSPORT_FAQ[3]])}
</section>
{AD_BOT}
</main>
{footer()}
"""
    return head(title, desc, "/tools/", faq_schema([SCHENGEN_FAQ[4], SCAM_FAQ[2], PASSPORT_FAQ[3]]) + web_schema(title, desc, "/tools/") + crumbs_schema([("Home", "/"), ("Tools", "/tools/")])) + body

def page_tool_schengen():
    title = "Schengen 90/180 Calculator: Days Used & Days Left | ETA Atlas"
    desc = "Free Schengen calculator: enter past trips and a planned trip to see days used, days left and your last legal day under the 90/180 rule — the way EES counts."
    body = f"""{header("/tools/")}
<main id="main" tabindex="-1">
<section class="wrap page-head">
  <p class="crumb"><a href="/tools/">Tools</a> / Schengen calculator</p>
  <h1>Schengen 90/180 day calculator</h1>
  <p class="lede">Non-EU visitors may spend at most <strong>90 days in any 180-day period</strong> across all 29 Schengen countries together. Add your recent trips and the trip you are planning — the calculator counts exactly the way the rule (and now the <a href="/systems/ees/">EES</a>) counts: entry day and exit day both included, window rolling back 180 days from every day of the stay.</p>
  {answer_box("90 days in any 180-day period, shared across all 29 Schengen countries together — entry day and exit day both count. Add your trips below for your days used, days left and last legal day.")}
</section>
{AD_TOP}
<section class="wrap">
  <p><strong>All 29 Schengen countries share one allowance: France, Spain, Italy, Germany and the rest count together — 90 days in any 180-day period.</strong></p>
  <p>Use the exact entry/exit dates from your passport stamps or travel bookings.</p>
  <div class="tool-panel">
    <h2>Your past Schengen trips (last 180 days)</h2>
    <div id="sg-rows"></div>
    <p><button type="button" class="btn btn-light" id="sg-add">+ Add another trip</button></p>
    <h2>Your planned trip</h2>
    <div class="tool-grid-2">
      <label>Planned entry date <input type="date" id="sg-entry"></label>
      <label>Planned exit date <span class="muted">(optional — leave empty to be told how long you can stay)</span> <input type="date" id="sg-exit"></label>
    </div>
    <div id="sg-result" aria-live="polite"></div>
    <p class="muted">Do not enter trips made on a residence permit or long-stay (type D) visa — those days are outside the 90/180 rule. Days in Ireland and Cyprus do not count. Runs in your browser; nothing is stored or sent.</p>
  </div>
{AD_BOT}
  <div class="guide-strip">
    <a href="/guides/ees-vs-etias/"><strong>EES vs ETIAS — do you need both?</strong><span>One is live at the border, the other does not exist yet →</span></a>
    <a href="/systems/etias/"><strong>ETIAS Europe guide</strong><span>Not started — €20 fee when it opens →</span></a>
    <a href="/tools/passport-check/"><strong>Will your passport dates pass?</strong><span>Schengen 3-month + 10-year rule tested →</span></a>
    <a href="/transit/"><strong>Changing planes in Europe?</strong><span>Airport transit visa rules →</span></a>
  </div>
  <h2>Questions about the 90/180 rule</h2>
  {faq_html(SCHENGEN_FAQ)}
  <p class="src">Sources: Schengen Borders Code, Regulation (EU) 2016/399, Article 6, and the European Commission's short-stay calculator manual (home-affairs.ec.europa.eu). Checked on {CHECKED}. This tool is a guide — the border authority's count decides.</p>
</section>
</main>
{footer()}
"""
    return head(title, desc, "/tools/schengen-calculator/", faq_schema(SCHENGEN_FAQ) + web_schema(title, desc, "/tools/schengen-calculator/") + crumbs_schema([("Home", "/"), ("Tools", "/tools/"), ("Schengen Day Calculator", "/tools/schengen-calculator/")]) + TOOLS_JS) + body

def page_tool_scam():
    options = "".join(f'<option value="{v}">{l}</option>' for v, l in [
        ("uk-eta", "UK ETA — official £20"), ("esta", "US ESTA — official US$40.62"),
        ("canada-eta", "Canada eTA — official CA$7"), ("australia-eta", "Australia ETA — official AUD 20"),
        ("nzeta", "NZeTA — official NZ$117 by app (most visitors)"), ("k-eta", "K-ETA — official ₩10,000"),
        ("eta-il", "ETA-IL — official ₪25"), ("etias", "ETIAS — NOT OPEN (any price is a scam)")])
    title = "Is This ETA or ESTA Site a Scam? Free Checker | ETA Atlas"
    desc = "Paste any ETA, ESTA, ETIAS or eTA website address for an instant verdict against the official addresses — plus a check of the price you were quoted."
    body = f"""{header("/tools/")}
<main id="main" tabindex="-1">
<section class="wrap page-head">
  <p class="crumb"><a href="/tools/">Tools</a> / Scam checker</p>
  <h1>Is this application site a scam?</h1>
  <p class="lede">Copycat sites imitate the official forms and charge up to eight times the real fee — and right now they are selling an ETIAS that does not exist. Paste the address of the site you are looking at. We test it against the official addresses for all nine systems — Australia's ETA is app-only, so there is no official website for it — and the tricks copycats use. The check runs in your browser; the address is never sent to us.</p>
  {answer_box("Official sites only: esta.cbp.dhs.gov (ESTA, US$40.62), gov.uk (UK ETA, £20), canada.ca (eTA, CA$7). ETIAS is not open — anyone selling it today is a scam. Paste the address below for a verdict.")}
</section>
{AD_TOP}
<section class="wrap">
  <div class="tool-panel">
    <h2>1 · Test the website address</h2>
    <div class="scam-row">
      <input type="text" id="sc-url" inputmode="url" placeholder="Paste the site's address — e.g. the page asking you to pay" aria-label="Website address to test">
      <button type="button" class="btn" id="sc-check">Test this site</button>
    </div>
    <div id="sc-result" aria-live="polite"></div>
    <h2>2 · Test the price</h2>
    <div class="tool-grid-2">
      <label>Which authorisation? <select id="sc-price-system">{options}</select></label>
      <label>What price were you quoted? (just the number) <input type="number" id="sc-price-amt" min="0" step="any" placeholder="e.g. 149"></label>
    </div>
    <p><button type="button" class="btn" id="sc-price-check">Check this price</button></p>
    <div id="sc-price-result" aria-live="polite"></div>
  </div>
{AD_BOT}
  <div class="guide-strip">
    <a href="/official-links/"><strong>Official links only</strong><span>The one real address for every system →</span></a>
    <a href="/systems/uk-eta/"><strong>UK ETA guide</strong><span>£20 on gov.uk — who needs one →</span></a>
    <a href="/systems/esta/"><strong>ESTA USA guide</strong><span>US$40.62 on esta.cbp.dhs.gov →</span></a>
    <a href="/tools/trip-cost/"><strong>What should your trip cost?</strong><span>Family totals at official fees →</span></a>
  </div>
  <h2>Questions about scam sites</h2>
  {faq_html(SCAM_FAQ)}
  <p class="src">Sources: the official addresses and fees published on this site's <a href="/official-links/">official links</a> page; GOV.UK's warning on imitating websites; a November 2026 scan of UK ETA search ads and permit sites by OCODATA. Checked on {CHECKED}.</p>
</section>
</main>
{footer()}
"""
    return head(title, desc, "/tools/scam-checker/", faq_schema(SCAM_FAQ) + web_schema(title, desc, "/tools/scam-checker/") + crumbs_schema([("Home", "/"), ("Tools", "/tools/"), ("Scam-Site Checker", "/tools/scam-checker/")]) + TOOLS_JS) + body

def page_tool_passport():
    options = "".join(f'<option value="{v}">{l}</option>' for v, l in [
        ("schengen", "Europe — Schengen area (29 countries)"), ("uk", "United Kingdom"),
        ("us", "United States"), ("canada", "Canada"), ("australia", "Australia"),
        ("nz", "New Zealand"), ("korea", "South Korea"), ("israel", "Israel")])
    title = "Passport Validity Checker: 3-Month & 6-Month Rules | ETA Atlas"
    desc = "Free passport validity checker: Schengen 3-month + 10-year rule, NZ 3 months, 6-month rules, and stay-only rules for the UK, US, Canada, Australia."
    body = f"""{header("/tools/")}
<main id="main" tabindex="-1">
<section class="wrap page-head">
  <p class="crumb"><a href="/tools/">Tools</a> / Passport dates</p>
  <h1>Passport dates checker</h1>
  <p class="lede">An unexpired passport can still be refused: Schengen wants it valid 3 months beyond your departure <em>and</em> issued within the last 10 years; other destinations want 6 months, 3 months, or simply cover for your stay. Enter the dates printed in your passport and your trip — we apply your destination's actual rule. Everything runs in your browser.</p>
  {answer_box("Schengen: valid 3 months beyond departure and issued within 10 years. New Zealand: 3 months. South Korea and Israel: 6-month guidance. UK, US, Canada and Australia: cover for your stay. Enter your dates below.")}
</section>
{AD_TOP}
<section class="wrap">
  <div class="tool-panel">
    <div class="tool-grid-2">
      <label>Where are you going? <select id="pp-dest">{options}</select></label>
      <label>Passport issue date <span class="muted">(photo page — needed for the Schengen 10-year rule)</span> <input type="date" id="pp-issued"></label>
      <label>Passport expiry date <span class="muted">(photo page)</span> <input type="date" id="pp-expiry"></label>
      <label>You arrive on <input type="date" id="pp-arr"></label>
      <label>You leave on <input type="date" id="pp-dep"></label>
    </div>
    <div id="pp-result" aria-live="polite"></div>
  </div>
{AD_BOT}
  <div class="guide-strip">
    <a href="/#checker"><strong>Check what you need to fly</strong><span>Passport + destination, one free check →</span></a>
    <a href="/passports/"><strong>Answers by passport</strong><span>All nine systems for your passport →</span></a>
    <a href="/guides/when-to-apply/"><strong>When should you apply?</strong><span>Processing times and apply-by dates →</span></a>
    <a href="/tools/schengen-calculator/"><strong>Count your Schengen days</strong><span>90/180 days used and left →</span></a>
  </div>
  <h2>Questions about passport validity</h2>
  {faq_html(PASSPORT_FAQ)}
  <p class="src">Sources: Schengen Borders Code, Regulation (EU) 2016/399, Article 6 and Your Europe; Immigration New Zealand; GOV.UK; US CBP; IRCC; Australian Department of Home Affairs; Korea Immigration Service and Israel PIBA guidance. Checked on {CHECKED}. General information, not immigration advice — confirm on the official site before you book.</p>
</section>
</main>
{footer()}
"""
    return head(title, desc, "/tools/passport-check/", faq_schema(PASSPORT_FAQ) + web_schema(title, desc, "/tools/passport-check/") + crumbs_schema([("Home", "/"), ("Tools", "/tools/"), ("Passport Dates Checker", "/tools/passport-check/")]) + TOOLS_JS) + body


# ---------------------------------------------------------------- 11 Dec guides + trip cost
TRIP_COST_FAQ = [
 ("How much does an ETA cost for a family?",
  "Every authorisation is charged per person, including babies and children — a family of four pays four UK ETAs (£80), four ESTAs (US$162.48) or four Canada eTAs (CA$28). The one age exemption is ETIAS, when it opens: under-18s and over-70s will be free. This calculator applies exactly that rule."),
 ("Why does the calculator not give one grand total?",
  "Because the fees are in different currencies and we will not invent an exchange rate. You get an honest subtotal per currency — for example £80 + US$162.48 — which is also how the charges will actually appear on your card."),
 ("Is ETIAS included in the total?",
  "No. ETIAS is not in operation and there is nothing to pay today, so its line is shown separately as a future cost. Anyone charging you for ETIAS now is not official — test their site in our scam checker."),
 ("Does the total include visa fees?",
  "No — only the nine travel-authorisation systems on this site, at their official fees. If your nationality needs a full visa for a destination, that fee is set by that government and is not included. Check your passport page first."),
]

def page_tool_trip_cost():
    boxes = "".join(
        f'<label class="tc-stop"><input type="checkbox" name="tc-system" value="{x["slug"]}">'
        f'<span><strong>{x["name"]}</strong> — {x["dest"]}<br><span class="muted">Official fee: {x["fee"]}</span></span></label>'
        for x in SYSTEMS)
    title = "ETA Cost Calculator: Family Total at Official Fees | ETA Atlas"
    desc = "Free calculator: total every ETA, ESTA, eTA and NZeTA on your trip for every traveller, at official government fees — per currency, with a checklist."
    body = f"""{header("/tools/")}
<main id="main" tabindex="-1">
<section class="wrap page-head">
  <p class="crumb"><a href="/tools/">Tools</a> / Trip cost calculator</p>
  <h1>What will your trip's authorisations cost?</h1>
  <p class="lede">Fees are <strong>per person and per stop</strong> — a family crossing three systems can owe twelve separate government charges, in three currencies. Tick every stop on your trip, enter your travellers, and get the total at <strong>official fees only</strong>. If a website quotes you much more, it is a middleman. Everything runs in your browser.</p>
  <p class="honesty-note" style="background:var(--tint-2);color:var(--ink)"><strong>Information, not an official source.</strong> ETA Atlas is an independent guide — always confirm on the official site before you pay. Not sure which stops you need? <a href="/#checker">Run the free checker first</a>.</p>
  {answer_box("Every authorisation is charged per person, babies included — a family of four pays four UK ETAs (£80), four ESTAs (US$162.48) or four Canada eTAs (CA$28). Tick your stops below for your total at official fees.")}
</section>
{AD_TOP}
<section class="wrap">
  <div class="tool-panel" id="tc-panel">
    <h2>1 · Tick every stop on this trip</h2>
    <div class="tc-stops">{boxes}</div>
    <h2>2 · Who is travelling?</h2>
    <div class="tool-grid-3">
      <label>Travellers aged 18–70 <input type="number" id="tc-adult" min="0" max="20" step="1" value="2"></label>
      <label>Under 18 <span class="muted">(babies count)</span> <input type="number" id="tc-under" min="0" max="20" step="1" value="0"></label>
      <label>Over 70 <input type="number" id="tc-over" min="0" max="20" step="1" value="0"></label>
    </div>
    <p class="muted">Age only changes the price for ETIAS (free under 18 and over 70, when it opens). Every other system charges every traveller.</p>
    <div class="tool-grid-2">
      <label>NZeTA — how will you apply? <select id="tc-nzeta"><option value="app">In the app — NZ$17 + NZ$100 IVL</option><option value="web">Online — NZ$23 + NZ$100 IVL</option></select></label>
      <label>Australia — which route? <select id="tc-au"><option value="eta">ETA app — AUD 20 service charge</option><option value="evisitor">eVisitor — free (eligible passports only)</option></select></label>
    </div>
    <div id="tc-result" aria-live="polite"></div>
  </div>
{AD_BOT}
  <div class="guide-strip">
    <a href="/do-children-need-their-own-eta-esta/"><strong>Do babies need their own?</strong><span>Yes — per traveller, per passport →</span></a>
    <a href="/compare/"><strong>Compare all nine systems</strong><span>Fees and validity side by side →</span></a>
    <a href="/tools/scam-checker/"><strong>Quoted more than this?</strong><span>Test that site and price for free →</span></a>
    <a href="/guides/when-to-apply/"><strong>When should you apply?</strong><span>Apply-by dates for every system →</span></a>
  </div>
  <h2>Questions about authorisation costs</h2>
  {faq_html(TRIP_COST_FAQ)}
  <p class="src">Fees are the official fees published on each system guide on this site, checked on {CHECKED} against official sources. General information only — the fee on the official site on the day you apply is the one that counts. Apply only via the <a href="/official-links/">official links</a>.</p>
</section>
</main>
{footer()}
"""
    extra = faq_schema(TRIP_COST_FAQ) + web_schema(title, desc, "/tools/trip-cost/") + \
        crumbs_schema([("Home", "/"), ("Tools", "/tools/"), ("Trip Cost Calculator", "/tools/trip-cost/")]) + \
        '<script src="/assets/js/trip-cost.js" defer></script>\n'
    return head(title, desc, "/tools/trip-cost/", extra) + body

EES_ETIAS_FAQ = [
 ("Is EES the same as ETIAS?",
  "No. EES is a border record — photo, fingerprints and entry/exit dates, taken free at the Schengen border since 10 April 2026. ETIAS is a pre-travel authorisation you will one day apply for online before you fly. Different job, different moment, different price."),
 ("Do I need both EES and ETIAS?",
  "One day, visa-free visitors to Schengen will meet both: ETIAS approved before boarding, EES registration at the border. Today only EES exists. ETIAS is not in operation, no launch date has been announced, and there is nothing to apply for or pay."),
 ("I need a Schengen visa. Does ETIAS replace it?",
  "No. ETIAS is only for visa-free visitors. If your nationality needs a Schengen visa, you still apply for the visa — and you will be registered in the EES when you arrive."),
 ("Does EES cost anything? Do I apply in advance?",
  "No and no. EES registration is free and happens at the border booth on entry. Any website charging you for 'EES registration' in advance is not official."),
]

def page_guide_ees_etias():
    title = "EES vs ETIAS: Do You Need Both for Europe? | ETA Atlas"
    desc = "EES is live at Schengen borders and free; ETIAS is not in operation and cannot be bought. Two picks tell you which applies to your passport and trip."
    body = f"""{header("")}
<main id="main" tabindex="-1">
<section class="wrap page-head">
  <p class="crumb"><a href="/compare/">Compare</a> / EES vs ETIAS</p>
  <h1>EES vs ETIAS — do you need both?</h1>
  <p class="lede">They sound alike, they were built together, and travellers mix them up constantly — which is exactly how copycat sites sell an ETIAS that does not exist. The short answer: <strong>EES is live and free at the Schengen border; ETIAS has not started and nobody can apply.</strong> Pick your situation for your exact answer.</p>
  {answer_box("EES: live since 10 April 2026, free, fingerprints and photo at the Schengen border — nothing to apply for. ETIAS: not in operation, no launch date announced, €20 when it opens. Nobody can sell you either one today.")}
</section>
{AD_TOP}
<section class="wrap">
  <div class="tool-panel">
    <h2>Your answer in two picks</h2>
    <div class="tool-grid-2">
      <label>Your passport situation
        <select id="ee-situation">
          <option value="">Choose…</option>
          <option value="eu">EU / EEA / Swiss passport</option>
          <option value="visa-free">Visa-free for Europe (e.g. US, UK, Canada, Australia, Japan)</option>
          <option value="visa-required">I need a visa for Europe (e.g. Pakistan, India, Philippines)</option>
        </select></label>
      <label>Where are you going?
        <select id="ee-dest">
          <option value="">Choose…</option>
          <option value="schengen">Schengen area — France, Spain, Italy, Germany + 25 more</option>
          <option value="cyprus">Cyprus</option>
        </select></label>
    </div>
    <div id="ee-result" aria-live="polite"></div>
    <p class="muted">Ireland is in neither system. Not sure if you are visa-free? <a href="/passports/">Open your passport's page</a> — it answers for all nine systems at once.</p>
  </div>
{AD_BOT}
  <h2>Side by side</h2>
  <div class="table-scroll"><table class="data-table">
    <thead><tr><th></th><th>EES — Entry/Exit System</th><th>ETIAS</th></tr></thead>
    <tbody>
      <tr><th>Status</th><td><strong>Live</strong> — fully operational at Schengen borders since 10 April 2026</td><td><strong>Not in operation</strong> — no launch date announced</td></tr>
      <tr><th>What it is</th><td>A border record: photo, fingerprints, entry and exit dates instead of a passport stamp</td><td>A pre-travel authorisation, approved online before you board</td></tr>
      <tr><th>Who it covers</th><td>Non-EU short-stay visitors to 29 Schengen countries, with or without a visa</td><td>Visa-free visitors to 30 European countries (Schengen + Cyprus)</td></tr>
      <tr><th>When it happens</th><td>At the border, on entry and exit</td><td>Before travel, once it opens</td></tr>
      <tr><th>Cost</th><td>Free</td><td>€20 when it opens — free for under-18s and over-70s</td></tr>
      <tr><th>Apply where</th><td>Nowhere — there is no application</td><td>Only on the official EU site, once applications open</td></tr>
    </tbody>
  </table></div>
  <div class="guide-strip">
    <a href="/systems/ees/"><strong>EES full guide</strong><span>What happens at the border, step by step →</span></a>
    <a href="/systems/etias/"><strong>ETIAS full guide</strong><span>Who will need it, the €20 fee, the official site →</span></a>
    <a href="/tools/schengen-calculator/"><strong>Count your 90/180 days</strong><span>The allowance EES now counts automatically →</span></a>
    <a href="/tools/scam-checker/"><strong>Sold an ETIAS already?</strong><span>Test that site's address for free →</span></a>
  </div>
  <div class="guide-strip">
    <a href="/transit/"><strong>Changing planes in Europe?</strong><span>When a layover needs a transit visa →</span></a>
    <a href="/tools/passport-check/"><strong>Will your passport dates pass?</strong><span>3-month + 10-year Schengen rule →</span></a>
    <a href="/do-children-need-their-own-eta-esta/"><strong>Travelling with children?</strong><span>Every traveller needs their own authorisation →</span></a>
  </div>
  <h2>Questions about EES and ETIAS</h2>
  {faq_html(EES_ETIAS_FAQ)}
  <p class="src">Sources: European Commission EES and ETIAS pages (travel-europe.europa.eu), as published on this site's <a href="/systems/ees/">EES</a> and <a href="/systems/etias/">ETIAS</a> guides. Checked on {CHECKED}. General information only, not immigration advice — confirm on the official site before you travel.</p>
</section>
</main>
{footer()}
"""
    extra = faq_schema(EES_ETIAS_FAQ) + web_schema(title, desc, "/guides/ees-vs-etias/") + \
        crumbs_schema([("Home", "/"), ("Compare", "/compare/"), ("EES vs ETIAS", "/guides/ees-vs-etias/")]) + \
        '<script src="/assets/js/guides.js" defer></script>\n'
    return head(title, desc, "/guides/ees-vs-etias/", extra) + body

WHEN_FAQ = [
 ("How long does a UK ETA take to be approved?",
  "Usually minutes, but GOV.UK advises applying at least 3 working days ahead. Apply when you book, not at the airport — airlines must refuse boarding without it."),
 ("How long does an ESTA take?",
  "Usually minutes; CBP advises applying at least 72 hours before departure. A refusal or a document request needs time to fix, so earlier is safer."),
 ("Can I apply at the airport?",
  "For most systems that is a gamble: a manual review can take days, and the airline checks before boarding. The official guidance on every system here is to apply days ahead — this planner turns that guidance into your apply-by date."),
 ("What if my authorisation is refused?",
  "A refusal is not the end of the trip, but it usually means applying for a full visa instead, which takes far longer. That is the real reason to apply early: it buys you time to fix a problem."),
]

def page_guide_when():
    rows = "".join(
        f'<tr><td><a href="/systems/{x["slug"]}/"><strong>{x["name"]}</strong></a></td><td>{x["dest"]}</td>'
        f'<td>{x["processing"]}</td><td>{x["validity"]}</td></tr>' for x in SYSTEMS)
    options = "".join(f'<option value="{x["slug"]}">{x["name"]} — {x["dest"]}</option>' for x in SYSTEMS)
    title = "How Long Does ETA / ESTA Approval Take? | ETA Atlas"
    desc = "Official processing times for UK ETA, ESTA, Canada eTA, NZeTA, K-ETA and ETA-IL — plus an apply-by date planner for your travel date. Free, no sign-up."
    body = f"""{header("")}
<main id="main" tabindex="-1">
<section class="wrap page-head">
  <p class="crumb"><a href="/tools/">Tools</a> / When to apply</p>
  <h1>How long does approval take — and when should you apply?</h1>
  <p class="lede">Most authorisations are approved in minutes. The ones that are not can take days — and the airline checks before boarding. Pick your system and travel date: we show the <strong>official processing guidance</strong> and, where the government publishes a lead time, <strong>your apply-by date</strong>. No lead time published? We say so instead of inventing one.</p>
  {answer_box("UK ETA: usually minutes, apply at least 3 working days ahead. ESTA: usually minutes, apply at least 72 hours before departure. Canada eTA: most approved by email within minutes. Pick your system and date below for your apply-by date.")}
</section>
{AD_TOP}
<section class="wrap">
  <div class="tool-panel">
    <h2>Your apply-by planner</h2>
    <div class="tool-grid-2">
      <label>Which authorisation?
        <select id="wa-system"><option value="">Choose…</option>{options}</select></label>
      <label>Your travel date <input type="date" id="wa-date"></label>
    </div>
    <div id="wa-result" aria-live="polite"></div>
    <p class="muted">Runs in your browser; your date is never stored or sent. Want a calendar reminder instead? The <a href="/#checker">homepage checker</a> exports your apply-by date as a calendar file.</p>
  </div>
{AD_BOT}
  <h2>Every system: processing time and validity</h2>
  <div class="table-scroll"><table class="data-table">
    <thead><tr><th>System</th><th>Destination</th><th>Official processing guidance</th><th>Valid for</th></tr></thead>
    <tbody>{rows}</tbody>
  </table></div>
  <div class="guide-strip">
    <a href="/#checker"><strong>Not sure which system you need?</strong><span>One free check by passport and destination →</span></a>
    <a href="/tools/trip-cost/"><strong>What will it all cost?</strong><span>Family and multi-stop totals at official fees →</span></a>
    <a href="/official-links/"><strong>Apply only on the official site</strong><span>The one real address for every system →</span></a>
  </div>
  <div class="guide-strip">
    <a href="/tools/scam-checker/"><strong>Is that application site real?</strong><span>Test its address and price for free →</span></a>
    <a href="/do-children-need-their-own-eta-esta/"><strong>Do babies need their own?</strong><span>Yes — apply for every traveller →</span></a>
    <a href="/tools/passport-check/"><strong>Will your passport dates pass?</strong><span>Check before you apply →</span></a>
  </div>
  <h2>Questions about timing</h2>
  {faq_html(WHEN_FAQ)}
  <p class="src">Processing guidance is the official guidance published on each system guide on this site, checked on {CHECKED}. General information only — confirm on the official site before you book or apply.</p>
</section>
</main>
{footer()}
"""
    extra = faq_schema(WHEN_FAQ) + web_schema(title, desc, "/guides/when-to-apply/") + \
        crumbs_schema([("Home", "/"), ("Tools", "/tools/"), ("When to Apply", "/guides/when-to-apply/")]) + \
        '<script src="/assets/js/apply-by.js" defer></script>\n' + \
        '<script src="/assets/js/guides.js" defer></script>\n'
    return head(title, desc, "/guides/when-to-apply/", extra) + body

CHILDREN_FAQ = [
 ("Do babies need their own ESTA or ETA?",
  "Yes. Authorisations are per traveller and linked to each person's own passport, including babies and children."),
 ("Do I need ETIAS right now? When does ETIAS start?",
  "ETIAS is not live yet — there is nothing to apply for or pay. Any site selling ETIAS applications today is a scam. We date every status change."),
 ("How much does ESTA cost?",
  "US$40.62 on the official site, checked 8 December 2026. Sites charging more are not the official application."),
 ("What is the difference between ETA, ESTA and ETIAS?",
  "ESTA is the USA system, UK ETA is Britain's, and ETIAS is Europe's planned system, not yet live. Our comparison page lines up fee, validity and status."),
]

def page_children():
    # Brought into the generator 17 Dec 2026 (was hand-built 12 Dec, so a
    # rebuild dropped it from the sitemap and it carried no ad slots).
    # Content and fees unchanged — checked 8 December 2026.
    title = "Do Babies & Children Need Their Own ETA or ESTA? | ETA Atlas"
    desc = "Yes — babies and children need their own ETA, ESTA, UK ETA or eTA, per traveller. Official fees, ETIAS status and official links. Checked 8 December 2026."
    body = f"""{header("")}
<main id="main" tabindex="-1">
<section class="wrap page-head">
  <p class="crumb"><a href="/">Home</a> / Children &amp; ETAs</p>
  <h1>Do babies and children need their own ETA or ESTA?</h1>
  <p class="lede">Yes. Travel authorisations are issued per person, linked to each traveller's own passport — babies included. A parent's approved ESTA or UK ETA does not cover their child.</p>
  {answer_box("Every traveller needs their own authorisation, whatever their age — ESTA US$40.62, UK ETA £20, Canada eTA CA$7, each per person. ETIAS is not started: there is nothing to apply for today.")}
</section>
{AD_TOP}
<section class="wrap">
  <h2>Per person, per passport</h2>
  <p>ESTA (USA), UK ETA, Canada eTA, Australia ETA, NZeTA and K-ETA are all individual authorisations. Every traveller, whatever their age, needs their own passport and their own approval before boarding. Airlines check each passenger, so a missing child authorisation stops the family at check-in, not at the border.</p>
  <h2>What it costs — official fees, checked {CHECKED}</h2>
  <div class="table-scroll"><table class="data-table">
    <thead><tr><th>System</th><th>Official fee</th><th>Status</th></tr></thead>
    <tbody>
      <tr><td><a href="/systems/esta/">ESTA (USA)</a></td><td>US$40.62</td><td>Live</td></tr>
      <tr><td><a href="/systems/uk-eta/">UK ETA</a></td><td>£20</td><td>Live, enforced</td></tr>
      <tr><td><a href="/systems/canada-eta/">Canada eTA</a></td><td>CA$7</td><td>Live</td></tr>
      <tr><td><a href="/systems/etias/">ETIAS (Europe)</a></td><td>€20 planned</td><td>Not started — nothing to apply for</td></tr>
    </tbody>
  </table></div>
  <p>Fees are per traveller, children included, unless the official system says otherwise. Always apply only on the address listed in our <a href="/official-links/">official links</a> — copycat sites charge multiples of these fees.</p>
  <h2>Travelling as a family</h2>
  <p>Use the <a href="/#checker">group check on our homepage</a> to run every family passport against one destination together, total the fees in the <a href="/tools/trip-cost/">trip cost calculator</a>, then compare systems on the <a href="/compare/">comparison page</a>. ETIAS is not live: any site selling an "ETIAS application" today is a scam.</p>
  <div class="guide-strip">
    <a href="/tools/trip-cost/"><strong>Family total at official fees</strong><span>Every stop, every traveller →</span></a>
    <a href="/guides/when-to-apply/"><strong>When should you apply?</strong><span>Apply-by dates for every system →</span></a>
    <a href="/tools/scam-checker/"><strong>Is that site real?</strong><span>Test its address and price for free →</span></a>
    <a href="/changes/"><strong>What changed</strong><span>Dated, sourced fee and status changes →</span></a>
  </div>
{AD_BOT}
  <h2>Questions, answered</h2>
  {faq_html(CHILDREN_FAQ)}
  <p class="src">Fees checked on {CHECKED} against official sources. General information only, not immigration advice — confirm on the official site before you travel.</p>
</section>
</main>
{footer()}
"""
    extra = faq_schema(CHILDREN_FAQ) + web_schema(title, desc, "/do-children-need-their-own-eta-esta/") + \
        crumbs_schema([("Home", "/"), ("Children & ETAs", "/do-children-need-their-own-eta-esta/")])
    return head(title, desc, "/do-children-need-their-own-eta-esta/", extra) + body


WITHOUT_FAQ = [
 ("Can I apply for an ETA or ESTA at the airport?",
  "You can submit the application from your phone, but there is no airport desk and no guaranteed instant decision. UK ETA decisions usually come in minutes but GOV.UK advises allowing 3 working days; ESTA guidance is to apply at least 72 hours ahead. If the decision has not arrived, the airline cannot board you."),
 ("Will the airline refund me if I am denied boarding for a missing ETA?",
  "Usually not automatically — denied boarding for missing travel documents is treated as the passenger's responsibility, so the fare rules of your ticket decide. Ask the airline about rebooking to a later flight once your authorisation is approved; some will move you for a fee or free, but none must."),
 ("My ETA or ESTA was refused. Can I still travel?",
  "Not on that authorisation. A refusal means you need the regular visa route for that country (for example a UK visitor visa or a US B1/B2 visa), which takes weeks, not minutes. Do not book non-refundable travel until the visa is granted."),
 ("Do I need ETIAS to travel to Europe right now?",
  "No. ETIAS is not in operation, no applications are collected, and the European Commission's current plan is operation in Q2 2027 (checked 18 December 2026). Anyone charging you for an ETIAS today is not official."),
]

def page_without_eta():
    # Fleet-push slot 35, 18 Dec 2026. Mined question Q6 (medium): only a
    # one-line FAQ answer existed. Facts reuse SYSTEMS data (checked
    # 8 Dec 2026) + UK enforcement/transit guidance and ETIAS status
    # re-checked 18 Dec 2026. Information only, not immigration advice.
    title = "What Happens If You Travel Without an ETA or ESTA?"
    desc = "No ETA or ESTA means no boarding: airlines check before departure. Pick your destination and situation for honest rescue steps. Checked 18 Dec 2026."
    rows = ""
    for sy in SYSTEMS:
        rows += (f'<tr><td><a href="/systems/{sy["slug"]}/">{sy["name"]}</a></td>'
                 f'<td>{sy["dest"]}</td><td>{sy["status"]}</td>'
                 f'<td>{sy["fee"]}</td><td>{sy["processing"]}</td>'
                 f'<td><a href="{sy["official"]}" rel="noopener">{sy["official_label"]}</a></td></tr>\n')
    data = json.dumps([dict(slug=sy["slug"], name=sy["name"], dest=sy["dest"],
                            live=sy["live"], fee=sy["fee"],
                            processing=sy["processing"],
                            official=sy["official"],
                            official_label=sy["official_label"],
                            visa_url=sy.get("visa_url","")) for sy in SYSTEMS])
    opts = "".join(f'<option value="{sy["slug"]}">{sy["dest_label"]}</option>' for sy in SYSTEMS)
    body = f"""{header("")}
<main id="main" tabindex="-1">
<section class="wrap page-head">
  <p class="crumb"><a href="/">Home</a> / Travel without an ETA?</p>
  <h1>What happens if you travel without an ETA or ESTA?</h1>
  <p class="lede">You do not reach the border to argue your case. For every live system, the airline checks your authorisation before departure and must refuse boarding without it — the UK calls it “no permission, no travel” and has enforced it since 25 February 2026.</p>
  {answer_box("No approved authorisation = no boarding. There is no visa-on-arrival fix and check-in staff cannot override the system. Apply only on the official site, allow the full official processing time, and rebook if the decision will not land before your flight. ETIAS is the exception: it is not in operation, so Europe needs nothing today.")}
</section>
{AD_TOP}
<section class="wrap">
  <h2>Your situation, honestly</h2>
  <p>Pick where you are going and where you are in the trip. The answer uses the same official fees and processing guidance as our system guides — nothing is sent anywhere; this runs on your device.</p>
  <div class="tool-card">
    <label for="wo-system">Destination system</label>
    <select id="wo-system">{opts}</select>
    <label for="wo-stage">Your situation</label>
    <select id="wo-stage">
      <option value="not-applied">I have not applied yet and my flight is soon</option>
      <option value="airport">I am at the airport / check-in refused me</option>
      <option value="transit">I am only connecting / in transit</option>
      <option value="refused">My application was refused or is still pending</option>
    </select>
    <div id="wo-result" aria-live="polite"></div>
    <button type="button" id="wo-copy">Copy my rescue checklist</button>
    <p class="src" id="wo-copied" aria-live="polite"></p>
  </div>
  <p class="trust-strip">Free · No sign-up · Runs on your device · We never take applications or payments</p>
  <h2>Why the airline, not the border, stops you</h2>
  <p>Carriers are fined for carrying improperly documented passengers, so the check happens at check-in against the government system linked to your passport number. That is why a screenshot, a payment receipt, or a pending application does not get you on the plane — only an approved authorisation on the passport you are travelling with. It is also why a renewed passport means a brand-new application: the old approval stays linked to the old number.</p>
  <h2>Every system at a glance — checked {CHECKED}, ETIAS/UK transit re-checked 18 December 2026</h2>
  <div class="table-scroll"><table class="data-table">
    <thead><tr><th>System</th><th>Destination</th><th>Status</th><th>Official fee</th><th>Official processing guidance</th><th>Only official address</th></tr></thead>
    <tbody>
{rows}    </tbody>
  </table></div>
  <h2>The honest limits</h2>
  <p>We cannot speed up a government decision, override an airline, or tell you whether a refusal can be overturned — nobody honest can. What we can do is stop the two expensive mistakes: paying a copycat site (test it in our <a href="/tools/scam-checker/">scam checker</a>) and applying too late (use the <a href="/guides/when-to-apply/">when-to-apply planner</a>). Travelling with family? <a href="/do-children-need-their-own-eta-esta/">Every child needs their own authorisation too</a>. Connecting through another country? Check the <a href="/transit/">transit rules</a> — under December 2026 UK guidance, a landside connection without an ETA now normally ends in refused entry.</p>
  <div class="guide-strip">
    <a href="/#checker"><strong>Check what you need</strong><span>Passport × destination, free →</span></a>
    <a href="/guides/when-to-apply/"><strong>When should you apply?</strong><span>Apply-by dates for every system →</span></a>
    <a href="/official-links/"><strong>Official links only</strong><span>The one real address per system →</span></a>
    <a href="/changes/"><strong>What changed</strong><span>Dated, sourced fee and status changes →</span></a>
  </div>
{AD_BOT}
  <h2>Questions, answered</h2>
  {faq_html(WITHOUT_FAQ)}
  <p class="src">General information only, not immigration advice. UK enforcement and transit guidance: UK Home Office (enforcement since 25 February 2026; transit guidance v10.0, December 2026). ETIAS status: European Commission communication 1 December 2026 and the official ETIAS portal, checked 18 December 2026. Confirm on the official site before you travel.</p>
</section>
</main>
{footer()}
<script>window.WITHOUT_ETA_DATA = {data};</script>
"""
    extra = faq_schema(WITHOUT_FAQ) + web_schema(title, desc, "/what-happens-if-you-travel-without-an-eta/") + \
        crumbs_schema([("Home", "/"), ("Travel without an ETA?", "/what-happens-if-you-travel-without-an-eta/")]) + \
        '<script src="/assets/js/without-eta.js" defer></script>\n'
    return head(title, desc, "/what-happens-if-you-travel-without-an-eta/", extra) + body

def page_404():
    title = "Page not found — ETA Atlas"
    desc = "That page does not exist. Check what travel authorisation you need from the ETA Atlas home page."
    body = f"""{header("")}
<main id="main" tabindex="-1">
<section class="wrap page-head">
  <h1>That page took a different flight</h1>
  <p class="lede">The page you asked for does not exist. Start again from the <a href="/">checker</a>, browse <a href="/systems/">all nine systems</a>, or find <a href="/passports/">your passport's page</a>.</p>
</section>
</main>
{footer()}
"""
    return head(title, desc, "/404.html", robots="noindex", canonical=False) + body

# ---------------------------------------------------------------- main
# --- Ads fix 16 Dec 2026 (batch B): placement postprocessor, applied
# to every generated page so rebuilds keep Native near result/FAQ,
# leaderboard below hero, 300x250 at end. See assets/js/ads.js.
def fix_ads_html(html, site):
    import re as _re
    # cache-bust loader + stylesheet so the fix reaches returning visitors
    html = _re.sub(r'ads\.js(\?v=[^"\']*)?', 'ads.js?v=adsfix16', html)
    html = _re.sub(r'style\.css(\?v=[^"\']*)?', 'style.css?v=rounded18', html)
    if 'ad-slot' not in html:
        return html
    NATIVE = '<div class="ad-slot native-slot" data-slot="native"></div>'
    LEADER = '<div class="ad-slot leader-slot" data-slot="page-top"></div>'
    BOTTOM = '<div class="ad-slot" data-slot="page-bottom"></div>'
    if site == 'arrival-atlas':
        BOTTOM = '<div class="ad-slot wrap" data-slot="page-bottom"></div>'
        LEADER = '<div class="ad-slot wrap leader-slot" data-slot="page-top"></div>'
    if site == 'eta-atlas':
        BOTTOM = '<div class="ad-slot wrap" data-slot="page-bottom"></div>'
        LEADER = '<div class="ad-slot wrap leader-slot" data-slot="page-top"></div>'
    if site == 'citizenship-atlas':
        BOTTOM = '<div class="ad-slot bottom-slot" data-slot="page-bottom"></div>'

    def slot_div(name):
        m = _re.search(r'<div[^>]*data-slot="' + name + r'"[^>]*></div>', html)
        return m

    def section_start_before(pos):
        """Start of the <section> enclosing position pos, if it opens nearby."""
        s = html.rfind('<section', 0, pos)
        if s >= 0 and pos - s < 400 and '</section>' not in html[s:pos]:
            return s
        return pos

    def insert_at(pos, snippet):
        nonlocal html
        html = html[:pos] + snippet + '\n' + html[pos:]

    # --- DraftMint: Native (tool-bottom) was buried after Other-tools/FAQ.
    # Move it directly below the tool card (before the guide section).
    if site == 'draftmint':
        m = slot_div('tool-bottom')
        g0 = html.find('<section class="guide">')
        if m and 'native-slot' in m.group(0):
            return html  # already moved (idempotent)
        if m:
            div = m.group(0).replace('class="ad-slot"', 'class="ad-slot native-slot"')
            html = html[:m.start()] + html[m.end():]
            g = html.find('<section class="guide">')
            if g < 0:
                g = html.find('<section class="content-sec">')
            if g < 0:  # about/privacy: after the first content card
                c = html.find('<div class="card"')
                if c >= 0:
                    depth, i = 0, c
                    for mm in _re.finditer(r'<div\b|</div>', html[c:]):
                        depth += 1 if mm.group(0) == '<div' else -1
                        if depth == 0:
                            i = c + mm.end(); break
                    g = i
            if g < 0:
                g = m.start()  # keep original spot rather than drop it
            insert_at(g, div)
        # leader stacked directly on the 300: move leader mid-page
        lm = slot_div('leader'); bm = slot_div('page-bottom')
        if lm and bm and abs(lm.start() - bm.start()) < 200:
            div = lm.group(0)
            html = html[:lm.start()] + html[lm.end():]
            anchor = _re.search(r'<h2[^>]*>[^<]*(?:Other tools|Questions people ask)', html)
            if anchor:
                insert_at(section_start_before(anchor.start()), div)
            else:
                cards = [mm.start() for mm in _re.finditer(r'<div class="card"', html)]
                insert_at(cards[-1] if cards else slot_div('page-bottom').start(), div)
        return html

    # --- Wire sites: leaderboard sat above the hero (before <main>).
    # Move it below the hero / page-head, or below the article title block.
    if site in ('travel-rules-wire', 'anime-watch-order-wire'):
        m = slot_div('page-top')
        if m and m.start() < html.find('<main'):
            div = m.group(0)
            html = html[:m.start()] + html[m.end():]
            hero = _re.search(r'<section[^>]*class="[^"]*(?:hero|page-head)[^"]*"[^>]*>', html)
            if hero:
                depth, end = 0, hero.end()
                for mm in _re.finditer(r'<section\b|</section>', html[hero.start():]):
                    depth += 1 if mm.group(0) == '<section' else -1
                    if depth == 0:
                        end = hero.start() + mm.end(); break
                insert_at(end, div)
            else:
                h2 = html.find('<h2')
                if h2 >= 0:
                    insert_at(h2, div)

    # --- Convert an existing mid-page 300 slot into the Native slot where it
    # already sits next to the result/tool (no extra ad added).
    converted = False
    for mid in ('below-programmes', 'below-checker'):
        m = slot_div(mid)
        if m:
            html = html[:m.start()] + NATIVE + html[m.end():]
            converted = True

    # --- Arrival: results 300 stacked directly on page-bottom 300: drop the
    # duplicate end slot (the 300 stays at the results screen).
    if site == 'arrival-atlas':
        html = _re.sub(r'(<div[^>]*data-slot="results"[^>]*></div>)\s*<div[^>]*data-slot="page-bottom"[^>]*></div>',
                       r'\1', html)

    bottom = slot_div('page-bottom')
    native = slot_div('native')

    # --- Native placement: near result/tool, before FAQ; 300 at page end.
    if not native and not converted:
        if bottom:
            bpos = bottom.start()
            faq = _re.search(r'<h2[^>]*>[^<]*(?:[Qq]uestions|FAQ|Frequently asked)', html)
            if faq and faq.start() < bpos:
                insert_at(section_start_before(faq.start()), NATIVE)
            elif faq and faq.start() > bpos:
                # page-bottom already sits before the FAQ: Native takes that
                # spot, the 300 moves to the end (before related/footer).
                html = html[:bpos] + NATIVE + html[bottom.end():]
                anchor = _re.search(r'<h2[^>]*>[^<]*(?:Related sites|All our websites|Other countries|Other programmes|More by|More from)', html[faq.start():])
                f = html.find('<footer')
                if anchor and (f < 0 or faq.start() + anchor.start() < f):
                    insert_at(section_start_before(faq.start() + anchor.start()), BOTTOM)
                else:
                    insert_at(f if f >= 0 else len(html), BOTTOM)
            else:
                anchor = _re.search(r'<h2[^>]*>[^<]*(?:More from|More by|Related sites|All our websites|Other countries|Other programmes)', html)
                if anchor and anchor.start() < bpos:
                    insert_at(section_start_before(anchor.start()), NATIVE)
                else:
                    # mid-page section boundary if a clean one exists,
                    # else Native takes the bottom spot and the 300 goes
                    # last (before footer, after related/closing bands)
                    secs = [mm.end() for mm in _re.finditer(r'</section>', html) if mm.end() < bpos]
                    h1 = html.find('</h1>')
                    secs = [s for s in secs if s > h1 and bpos * 0.25 < s < bpos * 0.8
                            and 'ad-slot' not in html[s:s + 120]
                            and 'ad-slot' not in html[max(0, s - 200):s]]
                    arts = [mm.end() for mm in _re.finditer(r'</article>', html) if mm.end() < bpos]
                    if secs:
                        insert_at(min(secs, key=lambda s: abs(s - bpos * 0.5)), NATIVE)
                    elif len(arts) >= 6:
                        # list/grid page: Native mid-grid, 300 stays at end
                        insert_at(arts[len(arts) // 2], NATIVE)
                    else:
                        html = html[:bpos] + NATIVE + html[bottom.end():]
                        f = html.find('<footer')
                        insert_at(f if f >= 0 else len(html), BOTTOM)
        else:
            # no end slot at all: Native before related/footer, 300 last
            anchor = _re.search(r'<h2[^>]*>[^<]*(?:Related sites|All our websites)', html)
            if anchor:
                insert_at(section_start_before(anchor.start()), NATIVE)
            f = html.find('<footer')
            insert_at(f if f >= 0 else len(html), BOTTOM)

    # --- Leaderboard missing (AniMint inner pages etc.): add below hero,
    # i.e. after the first content section. Existing key, desktop only
    # (CSS hides .leader-slot / page-top on phones, loader viewport-gates).
    if not slot_div('page-top') and site != 'draftmint':
        h1 = html.find('</h1>')
        first_slot = html.find('ad-slot')
        secs = [mm.end() for mm in _re.finditer(r'</section>', html)
                if mm.end() > h1 and (first_slot < 0 or mm.end() < first_slot)]
        spot = None
        for s in secs:
            if 'ad-slot' not in html[s:s + 160]:
                spot = s; break
        if spot is not None:
            insert_at(spot, LEADER)
        else:
            # below the hero intro: before the grid / first heading
            art = html.find('<article', h1 if h1 >= 0 else 0)
            h2 = html.find('<h2', h1 if h1 >= 0 else 0)
            spot = art if art >= 0 else h2
            if spot >= 0:
                insert_at(spot, LEADER)
            elif h1 >= 0:
                insert_at(h1 + len('</h1>'), LEADER)
    return html


def write(path, html):
    if isinstance(html, str) and ('ad-slot' in html or 'ads.js' in html):
        html = fix_ads_html(html, 'eta-atlas')
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(html)
    return path

def main():
    urls = []
    def emit(path, html, url):
        write(path, html); urls.append(url)
    emit("index.html", page_home(), "/")
    emit("systems/index.html", page_systems_index(), "/systems/")
    for s in SYSTEMS:
        emit(f'systems/{s["slug"]}/index.html', page_system(s), f'/systems/{s["slug"]}/')
    emit("tools/index.html", page_tools_index(), "/tools/")
    emit("tools/schengen-calculator/index.html", page_tool_schengen(), "/tools/schengen-calculator/")
    emit("tools/scam-checker/index.html", page_tool_scam(), "/tools/scam-checker/")
    emit("tools/passport-check/index.html", page_tool_passport(), "/tools/passport-check/")
    emit("tools/trip-cost/index.html", page_tool_trip_cost(), "/tools/trip-cost/")
    emit("guides/ees-vs-etias/index.html", page_guide_ees_etias(), "/guides/ees-vs-etias/")
    emit("guides/when-to-apply/index.html", page_guide_when(), "/guides/when-to-apply/")
    emit("do-children-need-their-own-eta-esta/index.html", page_children(), "/do-children-need-their-own-eta-esta/")
    emit("what-happens-if-you-travel-without-an-eta/index.html", page_without_eta(), "/what-happens-if-you-travel-without-an-eta/")
    emit("compare/index.html", page_compare(), "/compare/")
    emit("transit/index.html", page_transit(), "/transit/")
    emit("changes/index.html", page_changes(), "/changes/")
    emit("official-links/index.html", page_official_links(), "/official-links/")
    emit("passports/index.html", page_passports_index(), "/passports/")
    for p in PASSPORTS:
        emit(f'passports/{p["slug"]}/index.html', page_passport(p), f'/passports/{p["slug"]}/')
    emit("faq/index.html", page_faq(), "/faq/")
    emit("about/index.html", page_about(), "/about/")
    emit("privacy/index.html", page_privacy(), "/privacy/")
    write("404.html", page_404())
    build_date = datetime.date.today().isoformat()
    items = "".join(f'  <url><loc>{BASE}{u}</loc><lastmod>{build_date}</lastmod></url>\n' for u in urls)
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + items + "</urlset>\n")
    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
    write("f1ca0c958e9477edec0d899c29dd07b2.txt", "f1ca0c958e9477edec0d899c29dd07b2\n")
    print(f"Built {len(urls)} pages + 404")

if __name__ == "__main__":
    main()
