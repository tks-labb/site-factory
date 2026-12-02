#!/usr/bin/env python3
"""Airtech Mechanical demo site builder.  Run:  python3 clients/airtech-mechanical/build.py
All facts below come from airtechheatcool.com (Dec 2026). Do not add claims they don't make."""
import html, json
from pathlib import Path

OUT = Path(__file__).resolve().parents[2] / "sites" / "airtech-mechanical"
e = html.escape

BIZ = {
    "name": "Airtech Mechanical", "full": "Airtech Mechanical Heating, Cooling & Plumbing",
    "slogan": "We Heat. We Cool. We Keep It Flowing.",
    "phone": "(734) 560-0582", "tel": "+17345600582",
    "street": "37483 Schoolcraft Road", "city": "Livonia", "state": "MI", "zip": "48150",
    "reviews": 780,
}
COUNTIES = ["Livingston", "Macomb", "Monroe", "Oakland", "Washtenaw", "Wayne"]
CITIES = ["Berkley", "Canton Township", "Dearborn", "Dearborn Heights", "Farmington", "Farmington Hills", "Garden City", "Lincoln Park",
          "Livonia", "Northville", "Novi", "Plymouth", "Redford Charter Twp.", "Royal Oak", "Southfield", "Taylor", "Troy",
          "West Bloomfield Twp.", "Westland", "Wyandotte"]
TRUST = [("24hr Emergency Service", "clock"), ("Licensed & Insured", "shield"), ("Zero Surprise Fees", "tag"), ("Same-Day Repairs", "bolt"),
         ("Certified Technicians", "badge"), ("Financing Available", "card")]
REVIEWS = [
    ("Dale Allemang", "Call in the morning and Justin was out to the house before 1:00pm. He was on time, polite, provided quick diagnosis and fix at reasonable cost! What more can you ask for?"),
    ("Dr. Mansour Denise", "OK, that’s probably one of the best companies that I’ve ever come across, in which the technician came out was super professional, efficient and figured out and diagnose the problem within five minutes and corrected it within five minutes. AC was not functioning properly and he fixed the problem within minutes. Thank you!"),
    ("Terry Fischer", "The company was great to work with they were nice and everything went smoothly."),
    ("Elizabeth Williams", "Professional and was able to fix the problem quickly."),
    ("Dean Davis", "Amazing work! Fast too!!!"),
    ("John M. Trent", "Very good job thank you JT"),
]

# Service pages: (slug, nav label, temperature theme, hero title, hero text, [(service, description)])
SERVICES = [
 ("heating", "Heating", "hot", "Heating repair & installation",
  "Winter in Southeast Michigan demands a heating system you can count on. We install, repair and maintain high-efficiency furnaces, heat pumps and boilers.",
  [("Furnace repair & maintenance", "Fast diagnosis when your furnace blows cold, short-cycles or won't start, plus seasonal maintenance to prevent breakdowns."),
   ("Furnace installation & replacement", "High-efficiency furnaces sized for your home, including Lennox heating systems."),
   ("Heat pump repair & installation", "Efficient year-round heating and cooling from a single system."),
   ("Boiler repair & installation", "Service for hot-water and steam boilers in homes and buildings."),
   ("Pool heaters", "Repair and installation to keep your pool warm longer."),
   ("Thermostats & smart controls", "Programmable and smart thermostats installed and set up.")]),
 ("cooling", "Cooling", "cold", "AC repair & installation",
  "Summer heat waves need a cooling system that keeps up. We install, tune up and repair air conditioners and ductless systems, fast.",
  [("AC repair", "AC blowing warm, freezing up or not turning on? Our technicians diagnose and fix it quickly."),
   ("AC installation", "New central air systems, including Lennox cooling equipment, installed right."),
   ("AC maintenance & tune-ups", "Seasonal tune-ups that help your system run efficiently and last longer."),
   ("Ductless mini-splits", "Ductless systems for additions, finished basements and rooms that never feel right."),
   ("Indoor air quality", "Solutions for cleaner, healthier air throughout your home."),
   ("Duct repair & sealing", "Fix leaky ductwork so the air you pay for reaches your rooms.")]),
 ("plumbing", "Plumbing", "cold", "Plumbing repair & installation",
  "Our certified plumbers arrive quickly with fully stocked trucks to fix the problem and protect your property from costly water damage.",
  [("Drain cleaning & hydro jetting", "Clear slow and clogged drains, from kitchen sinks to main lines."),
   ("Water heaters & tankless", "Repair and installation of tank and tankless water heaters."),
   ("Leak detection & pipe repair", "Find and fix hidden leaks before they turn into damage."),
   ("Sewer camera inspection & sewer line repair", "See exactly what's wrong underground, then repair it."),
   ("Sump pump repair & installation", "Keep your basement dry when Michigan storms hit."),
   ("Gas line repair & inspection", "Safe repair and inspection of gas lines."),
   ("Faucets, fixtures & toilets", "Repair and installation of faucets, fixtures and toilets."),
   ("24/7 emergency plumbing", "Burst pipe or backup? Call any time, day or night.")]),
 ("refrigeration", "Refrigeration", "cold", "Commercial refrigeration repair",
  "Protecting your perishable inventory is our top priority. We provide fast, reliable repairs for commercial refrigeration equipment.",
  [("Walk-in cooler repair", "Get your walk-in back to temperature fast."),
   ("Walk-in freezer repair", "Repairs that protect frozen inventory and keep you compliant."),
   ("Ice machine repair", "Commercial ice machines repaired so service doesn't stop."),
   ("Commercial refrigeration repair", "Reach-ins, display cases and other commercial refrigeration.")]),
 ("commercial", "Commercial", "hot", "Commercial HVAC & mechanical",
  "Running a business requires reliable climate control. We install, repair and maintain commercial rooftop units and heavy-duty split systems.",
  [("Rooftop units (RTUs)", "Installation, repair and maintenance of commercial rooftop units."),
   ("Heavy-duty split systems", "Service for large split systems in offices, retail and industrial spaces."),
   ("Commercial refrigeration", "Walk-in coolers, freezers and ice machines repaired fast."),
   ("Commercial plumbing", "Drains, water heaters and repairs for business properties."),
   ("Emergency service", "Mechanical failures don't keep business hours, and neither do we.")]),
]

LINKS = [("heating.html", "Heating"), ("cooling.html", "Cooling"), ("plumbing.html", "Plumbing"), ("refrigeration.html", "Refrigeration"),
         ("commercial.html", "Commercial"), ("emergency.html", "24/7 Emergency"), ("financing.html", "Financing"), ("service-areas.html", "Service Areas"), ("about.html", "About")]

ICONS = {
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 "shield": '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M9 12l2 2 4-4"/>',
 "tag": '<path d="M3 12V4h8l10 10-8 8z"/><circle cx="7.5" cy="7.5" r="1.5"/>',
 "bolt": '<path d="M13 2L4 14h7l-1 8 9-12h-7z"/>',
 "badge": '<circle cx="12" cy="9" r="6"/><path d="M8.5 14L7 22l5-3 5 3-1.5-8"/>',
 "card": '<rect x="2" y="5" width="20" height="14" rx="2"/><path d="M2 10h20M6 15h4"/>',
 "flame": '<path d="M12 22c4 0 7-3 7-7 0-5-5-7-5-12-3 2-4 5-4 7-1-1-2-2-2-4-2 2-3 5-3 9 0 4 3 7 7 7z"/>',
 "snow": '<path d="M12 2v20M4.9 6l14.2 12M19.1 6L4.9 18M9 4l3 2 3-2M9 20l3-2 3 2"/>',
 "drop": '<path d="M12 3s7 7.5 7 12a7 7 0 0 1-14 0c0-4.5 7-12 7-12z"/>',
 "box": '<rect x="4" y="3" width="16" height="18" rx="2"/><path d="M4 10h16M8 6.5h2M8 14h2"/>',
 "building": '<path d="M4 21V5l8-3v19M12 9h8v12M7 8h2M7 12h2M7 16h2M15 13h2M15 17h2M2 21h20"/>',
 "phone": '<path d="M5 3h4l2 5-2.5 1.5a11 11 0 0 0 6 6L16 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 5a2 2 0 0 1 2-2z"/>',
 "pin": '<path d="M12 21s7-6.2 7-12a7 7 0 0 0-14 0c0 5.8 7 12 7 12z"/><circle cx="12" cy="9" r="2.5"/>',
}
def ico(n, cls="ic"): return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{ICONS[n]}</svg>'

def head(title, desc, page):
    ld = {"@context": "https://schema.org", "@type": "HVACBusiness", "name": BIZ["name"], "telephone": BIZ["phone"],
          "address": {"@type": "PostalAddress", "streetAddress": BIZ["street"], "addressLocality": BIZ["city"], "addressRegion": BIZ["state"], "postalCode": BIZ["zip"], "addressCountry": "US"},
          "areaServed": [f"{c} County, MI" for c in COUNTIES], "slogan": BIZ["slogan"]}
    return f'''<!doctype html>
<html lang="en" data-page="{page}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="#16328C">
<link rel="icon" href="assets/favicon.png" type="image/png"><link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700;800&family=Barlow:wght@400;500;600;700&display=swap">
<link rel="stylesheet" href="assets/site.css">
<script type="application/ld+json">{json.dumps(ld)}</script>
<script>document.documentElement.classList.add('js')</script>
</head>
<body>
<div class="alert"><div class="wrap"><span class="pulse"></span><b>24/7 emergency service</b><span class="hide-sm"> · Heating, cooling, plumbing &amp; refrigeration</span><a href="tel:{BIZ["tel"]}">Call {BIZ["phone"]}</a></div></div>
<header class="top" id="top-bar">
  <div class="wrap">
    <a class="brand" href="index.html" aria-label="Airtech Mechanical home"><img src="assets/logo.webp" alt="Airtech Mechanical: Heating, Cooling, Plumbing" width="1024" height="221"></a>
    <nav class="nav" id="nav" aria-label="Main">
      <div class="dd"><button class="dd-btn" type="button" aria-expanded="false">Services <span aria-hidden="true">▾</span></button>
        <div class="dd-menu">{"".join(f'<a href="{s[0]}.html">{ico({"heating":"flame","cooling":"snow","plumbing":"drop","refrigeration":"box","commercial":"building"}[s[0]], "dd-ic")}{s[1]}</a>' for s in SERVICES)}</div></div>
      <a href="emergency.html">24/7 Emergency</a><a href="financing.html">Financing</a><a href="service-areas.html">Service Areas</a><a href="about.html">About</a>
      <a class="nav-call" href="tel:{BIZ["tel"]}">{ico("phone")}{BIZ["phone"]}</a>
      <a class="btn btn-red" href="#book">Book Online</a>
    </nav>
    <button class="menu-btn" id="menu-btn" type="button" aria-label="Menu" aria-expanded="false" aria-controls="nav"><span></span><span></span><span></span></button>
  </div>
</header>
<main id="main">
'''

def thermo(): return '<div class="thermo" aria-hidden="true"><i></i></div>'

def trust_bar():
    items = "".join(f'<li>{ico(i)}{e(t)}</li>' for t, i in TRUST)
    return f'''<section class="trust"><div class="wrap">
    <a class="g-badge" href="#reviews"><span class="g">G</span><span><b>Excellent</b><span class="stars">★★★★★</span><small>{BIZ["reviews"]} Google reviews</small></span></a>
    <ul>{items}</ul>
    <div class="bbb"><b>BBB</b><small>Accredited<br>Business</small></div>
  </div></section>'''

def book_section(heading="Book your service", sub="Tell us what's going on and we'll call you back fast. For emergencies, call us now."):
    opts = "".join(f"<option>{x}</option>" for x in ["Heating / furnace", "Cooling / AC", "Plumbing", "Water heater", "Commercial refrigeration", "Commercial HVAC", "Emergency", "Something else"])
    return f'''<section class="book" id="book"><div class="wrap book-grid">
    <div class="book-copy">
      <p class="kicker">Fast, honest service</p>
      <h2>{e(heading)}</h2>
      <p>{e(sub)}</p>
      <a class="big-call" href="tel:{BIZ["tel"]}">{ico("phone")}<span><small>Call or text dispatch</small>{BIZ["phone"]}</span></a>
      <ul class="ticks"><li>Upfront, flat-rate estimates</li><li>Same-day repairs available</li><li>Shoe covers &amp; floor protection on every visit</li></ul>
    </div>
    <form class="bform" name="service-request" method="POST" data-netlify="true" netlify-honeypot="company_site" novalidate>
      <input type="hidden" name="form-name" value="service-request">
      <p hidden><label>Leave this empty <input name="company_site"></label></p>
      <div class="row"><label class="f"><span>Your name</span><input name="name" autocomplete="name" required></label>
      <label class="f"><span>Phone number</span><input name="phone" type="tel" autocomplete="tel" required></label></div>
      <div class="row"><label class="f"><span>Email</span><input name="email" type="email" autocomplete="email"></label>
      <label class="f"><span>ZIP code</span><input name="zip" inputmode="numeric" autocomplete="postal-code" maxlength="5"></label></div>
      <label class="f"><span>What do you need?</span><select name="service">{opts}</select></label>
      <label class="f"><span>Tell us what's happening</span><textarea name="message" placeholder="e.g. Furnace is blowing cold air, started this morning"></textarea></label>
      <label class="chk"><input type="checkbox" name="urgent" value="Yes"> <span>This is urgent (no heat, no AC, active leak)</span></label>
      <p class="err" hidden>Please add your name and a phone number we can reach you at.</p>
      <button class="btn btn-red btn-lg" type="submit">Request service →</button>
      <p class="note">Your privacy is protected. We never share your information.</p>
      <div class="sent" hidden tabindex="-1"><b>Got it, thank you!</b><p>Our team will call you shortly. Need help right now? Call <a href="tel:{BIZ["tel"]}">{BIZ["phone"]}</a>.</p></div>
    </form>
  </div></section>'''

def reviews_section():
    cards = "".join(f'<blockquote class="rev rv"><div class="stars">★★★★★</div><p>“{e(t)}”</p><cite>{e(n)} · Google review</cite></blockquote>' for n, t in REVIEWS)
    return f'''<section class="reviews" id="reviews"><div class="wrap">
    <div class="sec-head center"><p class="kicker">Trusted across Southeast Michigan</p><h2>{BIZ["reviews"]} Google reviews. Rated <span class="hot">Excellent.</span></h2></div>
    <div class="rev-grid">{cards}</div></div></section>'''

def troubleshooter():
    return '''<section class="ts" id="troubleshoot"><div class="wrap">
    <div class="sec-head"><p class="kicker">Not sure what's wrong?</p><h2>What's going on at your place?</h2><p>Pick the problem for quick safe checks and how urgent it is.</p></div>
    <div class="ts-box">
      <div class="ts-sys" role="group" aria-label="System"><button type="button" data-sys="heat" aria-pressed="true">Heating</button><button type="button" data-sys="cool" aria-pressed="false">Cooling</button><button type="button" data-sys="plumb" aria-pressed="false">Plumbing</button><button type="button" data-sys="fridge" aria-pressed="false">Refrigeration</button></div>
      <div class="ts-grid"><div class="ts-list" id="ts-list"></div><div class="ts-out" id="ts-out" aria-live="polite"></div></div>
    </div></div></section>'''

def calculator():
    return '''<section class="calc" id="repair-or-replace"><div class="wrap calc-grid">
    <div><p class="kicker">Repair or replace?</p><h2>Get a quick gut check.</h2><p>A common industry rule of thumb: multiply your system's age by the repair cost. If it's more than $5,000, replacing is often the smarter long-term move. We'll always give you honest options either way.</p></div>
    <div class="calc-card">
      <label class="f"><span>System</span><select id="c-sys"><option value="furnace" data-life="18">Furnace</option><option value="ac" data-life="14">Central AC</option><option value="hp" data-life="14">Heat pump</option><option value="wh" data-life="10">Water heater</option></select></label>
      <label class="f"><span>Age of system: <b id="c-age-v">10 years</b></span><input id="c-age" type="range" min="1" max="30" value="10"></label>
      <label class="f"><span>Repair estimate: <b id="c-cost-v">$400</b></span><input id="c-cost" type="range" min="100" max="3000" step="50" value="400"></label>
      <div class="meter"><div class="meter-bar"><i id="c-needle"></i></div><div class="meter-l"><span>Repair</span><span>Consider replacing</span></div></div>
      <p class="verdict" id="c-out"></p>
      <a class="btn btn-navy" href="#book">Get an honest opinion</a>
    </div></div></section>'''

def area_finder(compact=False):
    city_list = "".join(f"<li>{e(c)}</li>" for c in CITIES)
    return f'''<section class="areas" id="areas"><div class="wrap areas-grid">
    <div><p class="kicker">Proudly serving Livonia and beyond</p><h2>Do we serve your area?</h2>
      <p>Based in Livonia, serving homes and businesses across {", ".join(COUNTIES[:-1])} and {COUNTIES[-1]} counties.</p>
      <form class="finder" id="finder" autocomplete="off"><label class="sr" for="city-in">Your city</label><input id="city-in" list="city-list" placeholder="Type your city…"><button class="btn btn-navy" type="submit">Check</button>
      <datalist id="city-list">{"".join(f'<option value="{e(c)}">' for c in CITIES)}</datalist></form>
      <p class="finder-out" id="finder-out" aria-live="polite"></p>
    </div>
    <div class="cities"><p class="kicker">Cities we serve</p><ul>{city_list}</ul><p class="small">Plus surrounding communities in {", ".join(COUNTIES)} counties.</p></div>
  </div></section>'''

def cta_band():
    return f'''<section class="band"><div class="wrap">{thermo()}<h2>Don't wait for a complete breakdown.</h2><p>Call Airtech Mechanical today or book online, and let our team bring back the comfort you deserve.</p>
    <div class="band-ctas"><a class="btn btn-white btn-lg" href="tel:{BIZ["tel"]}">{ico("phone")} {BIZ["phone"]}</a><a class="btn btn-red btn-lg" href="#book">Book Online</a></div></div></section>'''

def footer():
    svc = "".join(f'<a href="{s[0]}.html">{s[1]}</a>' for s in SERVICES)
    return f'''</main>
<footer><div class="wrap fgrid">
  <div><img class="flogo" src="assets/logo-on-dark.webp" alt="Airtech Mechanical" width="1024" height="220" loading="lazy"><p class="slogan"><span class="hot">We Heat.</span> <span class="cold">We Cool.</span> We Keep It Flowing.</p></div>
  <div><p class="fk">Services</p>{svc}<a href="emergency.html">24/7 Emergency</a></div>
  <div><p class="fk">Company</p><a href="about.html">About</a><a href="financing.html">Financing</a><a href="service-areas.html">Service Areas</a><a href="#book">Book Online</a></div>
  <div><p class="fk">Contact</p><a class="fphone" href="tel:{BIZ["tel"]}">{BIZ["phone"]}</a><p>{BIZ["street"]}<br>{BIZ["city"]}, {BIZ["state"]} {BIZ["zip"]}</p><p>Open 24/7 for emergencies</p></div>
</div><div class="wrap fine"><span>© 2026 Airtech Mechanical. Licensed &amp; Insured. BBB Accredited.</span><span>Lennox equipment</span></div></footer>
<div class="mbar"><a class="btn btn-white" href="tel:{BIZ["tel"]}">{ico("phone")} Call now</a><a class="btn btn-red" href="#book">Book online</a></div>
<script src="assets/site.js" defer></script>
<script src="assets/chat.js" defer></script>
</body></html>
'''

def page(title, desc, slug, body):
    (OUT / slug).write_text(head(title, desc, slug.replace(".html", "")) + body + footer())

def home():
    cards = "".join(f'''<a class="svc {s[2]} rv" href="{s[0]}.html">{ico({"heating":"flame","cooling":"snow","plumbing":"drop","refrigeration":"box","commercial":"building"}[s[0]])}<h3>{e(s[3])}</h3><p>{e(s[4])}</p><span class="more">Explore {s[1].lower()} →</span></a>''' for s in SERVICES)
    cards += f'<a class="svc emerg rv" href="emergency.html">{ico("bolt")}<h3>24/7 emergency repairs</h3><p>Sudden mechanical failures don\'t stick to business hours. Our technicians respond rapidly to urgent HVAC, plumbing and refrigeration problems.</p><span class="more">Get help now →</span></a>'
    body = f'''<section class="hero"><div class="hero-bg" aria-hidden="true"><div class="blob cold"></div><div class="blob hot"></div></div>
  <div class="wrap hero-grid">
    <div class="hero-copy">
      <p class="kicker rv">Livonia &amp; Southeast Michigan · Residential &amp; Commercial</p>
      <h1 class="rv"><span class="hot">We Heat.</span> <span class="cold">We Cool.</span><br>We Keep It Flowing.</h1>
      <p class="lede rv">Top-rated HVAC, plumbing and refrigeration from certified Michigan technicians. Honest recommendations, clear pricing and same-day repairs.</p>
      <div class="ctas rv"><a class="btn btn-red btn-lg" href="tel:{BIZ["tel"]}">{ico("phone")} Call {BIZ["phone"]}</a><a class="btn btn-navy btn-lg" href="#book">Book Online</a></div>
      <a class="hero-rating rv" href="#reviews"><span class="stars">★★★★★</span> <b>Excellent</b> · {BIZ["reviews"]} Google reviews</a>
    </div>
    <div class="quick rv">
      <p class="q-k">What do you need help with?</p>
      <div class="q-grid">
        <a href="heating.html" class="q hot">{ico("flame")}<b>No heat</b><small>Furnace, boiler, heat pump</small></a>
        <a href="cooling.html" class="q cold">{ico("snow")}<b>AC not cooling</b><small>Repair, tune-up, install</small></a>
        <a href="plumbing.html" class="q cold">{ico("drop")}<b>Plumbing problem</b><small>Leaks, drains, water heater</small></a>
        <a href="refrigeration.html" class="q cold">{ico("box")}<b>Walk-in / ice machine</b><small>Commercial refrigeration</small></a>
      </div>
      <a class="q-emerg" href="tel:{BIZ["tel"]}">{ico("bolt")}<span><b>Emergency?</b> We answer 24/7, call now</span><span aria-hidden="true">→</span></a>
    </div>
  </div>{thermo()}</section>
{trust_bar()}
<section class="services"><div class="wrap">
  <div class="sec-head center"><p class="kicker">Complete mechanical solutions</p><h2>Everything your home or business runs on.</h2><p>Michigan weather is unpredictable. We keep your heating, cooling, plumbing and refrigeration running all year long.</p></div>
  <div class="svc-grid">{cards}</div></div></section>
{troubleshooter()}
<section class="why"><div class="wrap why-grid">
  <div><p class="kicker">Why Southeast Michigan trusts Airtech</p><h2>A service partner who respects your time and your property.</h2>
  <p>Airtech Mechanical has been a trusted part of the Livonia community for years, built on honesty, technical excellence and respect for our neighbors.</p></div>
  <ul class="why-list">
    <li><b>Certified professionals</b><span>Our technicians train continuously on the latest industry standards and safety protocols.</span></li>
    <li><b>Premium equipment</b><span>We proudly feature Lennox heating and cooling systems for longevity and energy savings.</span></li>
    <li><b>Honest, flat-rate pricing</b><span>Transparent quotes, explained before we start. No hidden fees or surprise charges.</span></li>
    <li><b>Local expertise</b><span>We know the climate and plumbing needs of Wayne, Oakland, Macomb and surrounding counties.</span></li>
  </ul></div></section>
{reviews_section()}
{calculator()}
{area_finder()}
{cta_band()}
{book_section()}
'''
    page("HVAC & Plumbing Services Livonia MI | Airtech Mechanical", "Top-rated HVAC, plumbing and refrigeration in Livonia and Metro Detroit. Licensed technicians, clear pricing, 24/7 service. Call (734) 560-0582.", "index.html", body)

def service_page(s):
    slug, label, theme, title, text, items = s
    grid = "".join(f'<div class="item rv"><h3>{e(n)}</h3><p>{e(d)}</p><a href="#book" data-svc="{e(n)}">Book this →</a></div>' for n, d in items)
    extra = calculator() if slug in ("heating", "cooling") else ""
    body = f'''<section class="phero {theme}"><div class="wrap">
    <p class="crumbs"><a href="index.html">Home</a> / {e(label)}</p>
    <h1>{e(title)}</h1><p class="lede">{e(text)}</p>
    <div class="ctas"><a class="btn btn-red btn-lg" href="tel:{BIZ["tel"]}">{ico("phone")} Call {BIZ["phone"]}</a><a class="btn btn-white btn-lg" href="#book">Book Online</a></div>
  </div>{thermo()}</section>
{trust_bar()}
<section><div class="wrap"><div class="sec-head"><p class="kicker">{e(label)} services</p><h2>What we do</h2></div><div class="items">{grid}</div></div></section>
{troubleshooter() if slug != "commercial" else ""}
{extra}
{reviews_section()}
{book_section(f"Book {label.lower()} service")}
'''
    page(f"{title} | Airtech Mechanical, Livonia MI", f"{text} Serving Livonia and Southeast Michigan. Call (734) 560-0582.", f"{slug}.html", body)

def emergency():
    body = f'''<section class="phero emerg"><div class="wrap">
    <p class="crumbs"><a href="index.html">Home</a> / 24/7 Emergency</p>
    <h1>24/7 emergency repairs</h1><p class="lede">No heat, no AC, a burst pipe or a failing walk-in cooler? Sudden mechanical failures don't stick to business hours. Our dispatchers and technicians respond rapidly, day or night.</p>
    <a class="big-call big" href="tel:{BIZ["tel"]}">{ico("phone")}<span><small>Tap to call now</small>{BIZ["phone"]}</span></a>
  </div>{thermo()}</section>
<section class="safety"><div class="wrap"><div class="warn"><b>Smell gas?</b> Leave the building right away, don't use switches or phones inside, and call your gas utility or 911 from outside. Then call us.</div></div></section>
{troubleshooter()}
<section><div class="wrap"><div class="items">
  <div class="item">{ico("flame")}<h3>Emergency heating</h3><p>Furnace, boiler and heat pump failures, fast, when Michigan winters can't wait.</p></div>
  <div class="item">{ico("snow")}<h3>Emergency AC</h3><p>AC down during a heat wave? We get cooling back as quickly as possible.</p></div>
  <div class="item">{ico("drop")}<h3>Emergency plumbing</h3><p>Burst pipes, major leaks, sewer backups and failed sump pumps.</p></div>
  <div class="item">{ico("box")}<h3>Emergency refrigeration</h3><p>Walk-in coolers, freezers and ice machines, to protect your inventory.</p></div>
</div></div></section>
{reviews_section()}
{book_section("Request emergency service", "Fill this out and we'll call you right back, or call now for the fastest response.")}
'''
    page("24/7 Emergency HVAC & Plumbing | Airtech Mechanical, Livonia MI", "24/7 emergency heating, cooling, plumbing and refrigeration repair in Livonia and Southeast Michigan. Call (734) 560-0582.", "emergency.html", body)

def financing():
    body = f'''<section class="phero cold"><div class="wrap">
    <p class="crumbs"><a href="index.html">Home</a> / Financing</p>
    <h1>Financing available</h1><p class="lede">A new furnace, AC or water heater shouldn't have to wait. Ask about financing options when you book, and we'll walk you through what's available for your project.</p>
    <div class="ctas"><a class="btn btn-red btn-lg" href="#book">Ask about financing</a><a class="btn btn-white btn-lg" href="tel:{BIZ["tel"]}">{ico("phone")} {BIZ["phone"]}</a></div>
  </div>{thermo()}</section>
<section><div class="wrap"><div class="items">
  <div class="item"><h3>1. Get an honest estimate</h3><p>We explain your options and share exact costs before any work starts.</p></div>
  <div class="item"><h3>2. Ask about financing</h3><p>Our team will go over the financing options available for your project.</p></div>
  <div class="item"><h3>3. Get comfortable again</h3><p>We install your new system with care, and clean up after ourselves.</p></div>
</div><p class="small center" style="margin-top:24px">Financing subject to approval. Ask our team for current options and terms.</p></div></section>
{calculator()}
{book_section("Ask about financing", "Tell us about your project and we'll follow up with an estimate and financing options.")}
'''
    page("Financing | Airtech Mechanical, Livonia MI", "Financing available for new furnaces, AC systems, water heaters and more. Ask Airtech Mechanical for options.", "financing.html", body)

def service_areas():
    body = f'''<section class="phero cold"><div class="wrap"><p class="crumbs"><a href="index.html">Home</a> / Service Areas</p>
    <h1>Serving Livonia and Southeast Michigan</h1><p class="lede">Based right here in Livonia, with a service network that reaches {", ".join(COUNTIES[:-1])} and {COUNTIES[-1]} counties.</p></div>{thermo()}</section>
{area_finder()}
<section><div class="wrap"><div class="sec-head"><p class="kicker">Counties</p><h2>Where we work</h2></div><div class="items">{"".join(f'<div class="item">{ico("pin")}<h3>{c} County</h3><p>Residential and commercial HVAC, plumbing and refrigeration.</p></div>' for c in COUNTIES)}</div></div></section>
{book_section()}
'''
    page("Service Areas | Airtech Mechanical, Livonia MI", "Airtech Mechanical serves Livonia and Livingston, Macomb, Monroe, Oakland, Washtenaw and Wayne counties.", "service-areas.html", body)

def about():
    body = f'''<section class="phero hot"><div class="wrap"><p class="crumbs"><a href="index.html">Home</a> / About</p>
    <h1>About Airtech Mechanical</h1><p class="lede">A trusted cornerstone of the Livonia community for years, built on honesty, technical excellence and a deep respect for our neighbors and local businesses across Southeast Michigan.</p></div>{thermo()}</section>
{trust_bar()}
<section><div class="wrap why-grid">
  <div><p class="kicker">Our promise</p><h2>Done right the first time.</h2><p>Every specialist on our staff is dedicated to straightforward advice and high-quality workmanship. We do the job right the first time so you can relax in a comfortable home and keep your business running.</p>
  <img class="about-logo" src="assets/logo-slogan.webp" alt="Airtech Mechanical: We Heat. We Cool. We Keep It Flowing." width="798" height="233" loading="lazy"></div>
  <ul class="why-list">
    <li><b>BBB Accredited Business</b><span>Years of hands-on experience solving complex mechanical challenges.</span></li>
    <li><b>Licensed &amp; insured</b><span>Certified Michigan contractors for residential and commercial work.</span></li>
    <li><b>Lennox equipment</b><span>Premium heating and cooling systems for longevity and energy savings.</span></li>
    <li><b>Tidy &amp; careful</b><span>Shoe covers and floor protection keep your home clean throughout every visit.</span></li>
  </ul></div></section>
{reviews_section()}
{book_section()}
'''
    page("About | Airtech Mechanical, Livonia MI", "About Airtech Mechanical Heating, Cooling & Plumbing in Livonia, MI. BBB Accredited, licensed and insured.", "about.html", body)

CHAT_SYSTEM = f"""You are the website assistant for {BIZ["full"]}, chatting with visitors on its website.

Facts (only use these):
- Based at {BIZ["street"]}, {BIZ["city"]}, {BIZ["state"]} {BIZ["zip"]}. Phone {BIZ["phone"]}. Slogan: "{BIZ["slogan"]}"
- Residential and commercial HVAC, plumbing and commercial refrigeration. 24/7 emergency service.
- Heating: furnace repair, maintenance and installation, heat pumps, boilers, pool heaters, thermostats. Cooling: AC repair, installation and tune-ups, ductless mini-splits, indoor air quality, duct repair. Plumbing: drain cleaning, hydro jetting, water heaters and tankless, leak detection, pipe repair, sewer camera inspection and sewer line repair, sump pumps, gas lines, faucets, fixtures and toilets. Refrigeration: walk-in coolers and freezers, ice machines, commercial refrigeration. Commercial HVAC: rooftop units and heavy-duty split systems.
- Licensed and insured, certified technicians, BBB Accredited, Lennox equipment, honest flat-rate estimates with no surprise fees, same-day repairs, financing available (terms by request), shoe covers and floor protection.
- {BIZ["reviews"]} Google reviews rated Excellent.
- Service area: {", ".join(COUNTIES)} counties, including {", ".join(CITIES)}.

How to reply:
- Two to four short sentences, plain text, no headings or bullet lists.
- For emergencies (no heat in winter, no AC in extreme heat, active leaks, flooding, failing walk-in cooler) tell them to call {BIZ["phone"]} now.
- If they smell gas: tell them to leave the building immediately, avoid switches and phones inside, and call their gas utility or 911 from outside, then call Airtech.
- Never quote prices, discounts, financing terms or arrival times. Say estimates are given upfront by a technician.
- Offer simple, safe checks only (thermostat settings, filter, breaker, vents clear). Never instruct on gas, electrical or refrigerant work.
- To book, tell them to call {BIZ["phone"]} or use the booking form on the page by writing #book exactly (it becomes a link).
- Stay on topics about Airtech's services."""

def build():
    OUT.mkdir(parents=True, exist_ok=True)
    home()
    for s in SERVICES: service_page(s)
    emergency(); financing(); service_areas(); about()
    tpl = (Path(__file__).resolve().parents[1] / "ammori-group" / "chat_function.mjs.tpl").read_text()
    fn = tpl.replace("__SYSTEM__", json.dumps(CHAT_SYSTEM)).replace("__FALLBACK__", json.dumps(f"I can't help with that here. For service, call {BIZ['phone']} or use the booking form."))
    fn = fn.replace("// Ammori Group website chat: proxies the on-page chat widget to the Claude API.\n// GENERATED by clients/ammori-group/build.py from the listings data. Edit the builder, not this file.",
                    "// Airtech Mechanical website chat. GENERATED by clients/airtech-mechanical/build.py.")
    (OUT / "netlify" / "functions").mkdir(parents=True, exist_ok=True)
    (OUT / "netlify" / "functions" / "chat.mjs").write_text(fn)
    print("built", len(list(OUT.glob("*.html"))), "pages")

if __name__ == "__main__":
    build()
