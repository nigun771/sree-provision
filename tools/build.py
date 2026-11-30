#!/usr/bin/env python3
"""Builds the Sree Provision Stores website into ../public.

Edit the content below (business details, products, brands), then run:
    python3 tools/build.py
Commit and push; Cloudflare Pages publishes the public/ folder automatically.
"""
import json, pathlib, html

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "public"

SITE = "https://sree-provision.pages.dev"   # change when you add your own domain
BIZ = {
    "name": "Sree Provision Stores",
    "short": "Sree Provision",
    "since": 1993,
    "phone": "+91 89253 06684",
    "tel": "+918925306684",
    "wa": "918925306684",
    "email": "sreeprovision@gmail.com",
    "street": "50, 4th Cross Street, MKB Nagar, Vyasarpadi",
    "city": "Chennai",
    "pin": "600039",
    "state": "Tamil Nadu",
}
ADDR = f'{BIZ["street"]}, {BIZ["city"]} – {BIZ["pin"]}'
MAPQ = "50+4th+Cross+Street+MKB+Nagar+Vyasarpadi+Chennai+600039"

CLIENTS = ["Apollo Sindoori", "TFS Airport Lounges", "Geetham Restaurants",
           "Great Lakes Institute of Management", "ACS Medical College"]

SERVE = [
    ("Star hotels", "Banqueting, all-day dining and staff cafeteria supply, planned with purchase managers and executive chefs.",
     ["Brand-specified sauces and bases", "Basmati and speciality rice", "Tea bags for rooms and banquets"]),
    ("Restaurants and QSR", "The same staples, sauces and packaging for every outlet, on a fixed delivery rhythm.",
     ["Consistent batch-to-batch quality", "Takeaway packaging", "Multi-outlet delivery"]),
    ("Flight kitchens and lounges", "Brand-specified products, batch consistency and the documentation airline catering needs.",
     ["Specification-matched products", "Documentation for audits", "Planned replenishment"]),
    ("Hospitals", "Dependable supply for patient and staff kitchens, with records for food-safety audits.",
     ["FSSAI-licensed handling", "Scheduled deliveries", "Diet-kitchen staples"]),
    ("Colleges and institutions", "Hostel and mess volumes on contract pricing, so budgets hold through the term.",
     ["Contract pricing on oils", "Bulk rice and dals", "Monthly supply plans"]),
    ("Caterers", "Bulk orders at short notice for weddings, events and corporate meals.",
     ["Short-notice bulk orders", "Spices and dry fruits", "Foil containers"]),
]

PRODUCTS = [
    ("Rice and grains", ["Basmati", "Sona Masoori", "Ponni", "Idli rice", "Wheat rava", "Millets"]),
    ("Pulses and dals", ["Toor dal", "Moong dal", "Urad dal", "Chana dal", "Masoor", "Rajma"]),
    ("Edible oils", ["Sunflower", "Rice bran", "Groundnut", "Palmolein", "Mustard"]),
    ("Flour and atta", ["Whole wheat atta", "Maida", "Besan", "Rice flour", "Sooji"]),
    ("Spices and masalas", ["MDH masala blends", "Chilli", "Turmeric", "Coriander", "Cardamom", "Pepper"]),
    ("Dry fruits and nuts", ["Cashew", "Almonds", "Raisins", "Roasted peanuts"]),
    ("Tea and beverages", ["Te-A-Me tea bags", "CTC tea", "Coffee"]),
    ("Sauces and gravies", ["Unilever Food Solutions range", "TSK ready gravy bases"]),
    ("Packaging", ["Aluminium foil containers", "Takeaway packaging"]),
    ("Sree Premium", ["Our own label", "Repacked staples in hotel-size packs"]),
]

BRANDS = [
    ("Unilever Food Solutions", "Sauces, soups and kitchen bases", "Authorised channel partner"),
    ("Fortune (AWL Agri Business)", "Edible oils and staples", "Institutional channel partner"),
    ("Daawat (LT Foods)", "Basmati and speciality rice", "Distributor"),
    ("MDH", "Spices and masala blends", "Distributor"),
    ("Te-A-Me (Madhu Jayanti)", "Tea bags and tea", "Authorised distributor"),
    ("TSK", "Ready gravy bases", "Distributor"),
    ("Pine Valley", "Roasted peanuts", "Tamil Nadu stockist"),
    ("Sree Premium", "Our own repacked range", "Own label"),
]

IMG_BASE = "https://sreeprovisionstores.weebly.com/uploads/7/5/1/4/75144743/"
GALLERY = [
    ("Whole and ground spices", [
        ("ajawain", "Ajwain"), ("black-cardomom", "Black cardamom"), ("black-pepper-whole", "Black pepper"),
        ("chinomon-powder", "Cinnamon powder"), ("cloves", "Cloves"), ("dhaniya-powder", "Coriander powder"),
        ("dhaniya-whole", "Coriander seeds"), ("dry-gingrer-powder", "Dry ginger powder"), ("green-cardomom", "Green cardamom"),
        ("green-saunf", "Fennel (saunf)"), ("javathri", "Mace (javathri)"), ("jeera", "Cumin (jeera)"),
        ("kalpasi", "Kalpasi (stone flower)"), ("long-chilly-whole", "Long red chilli"), ("marati-mogu", "Marathi mogu"),
        ("nutmegs", "Nutmeg"), ("oregano", "Oregano"), ("poppy-seeds-khuskhus", "Poppy seeds (khus khus)"),
        ("red-chilly-powder", "Red chilli powder"), ("star-anachi-phooh", "Star anise"), ("turmeric-powder", "Turmeric powder"),
        ("turmeric-whole", "Whole turmeric"), ("wal-melagu-kabab-chini", "Kabab chini (tailed pepper)"),
        ("white-pepper-powder", "White pepper powder"), ("white-pepper-whole", "White pepper")]),
    ("Pulses, dals and grams", [
        ("black-channa", "Black chana"), ("double-beans", "Double beans"), ("green-peas", "Dried green peas"),
        ("kolu", "Horse gram (kollu)"), ("moong-whole", "Whole moong"), ("motchai", "Field beans (mochai)"),
        ("orid-dal-white", "White urad dal"), ("red-masoor", "Red masoor dal"), ("tour-dal", "Toor dal"),
        ("white-peas", "White peas"), ("yellow-moong-dal", "Yellow moong dal")]),
    ("Dry fruits, nuts and more", [
        ("dry-figs", "Dried figs"), ("green-pista", "Pistachios"), ("raisins", "Raisins"),
        ("roasted-peanuts", "Roasted peanuts"), ("water-melon-seeds", "Watermelon seeds"),
        ("diamond-sugar", "Diamond sugar (kalkandu)"), ("popcorn-makki", "Popcorn maize"), ("rice-flour", "Rice flour")]),
]

NAV = [("/", "Home"), ("/about/", "About us"), ("/who-we-serve/", "Who we serve"),
       ("/products/", "Our products"), ("/brands/", "Brands"), ("/contact/", "Contact")]

e = html.escape
COLS = ["#0f4a33", "#c8322b", "#d38b07"]

def icon(i):
    c = COLS[i % 3]
    shapes = [
        '<path d="M14 22c0-6 6-8 14-8s14 2 14 8l2 18c0 4-7 6-16 6s-16-2-16-6z" fill="#fff"/><path d="M20 20q8 4 16 0" stroke="%s" stroke-width="2" fill="none"/>' % c,
        '<rect x="16" y="16" width="24" height="28" rx="4" fill="#fff"/><rect x="22" y="10" width="12" height="8" rx="2" fill="#fff"/><rect x="16" y="26" width="24" height="8" fill="%s" opacity=".35"/>' % c,
        '<rect x="18" y="18" width="20" height="26" rx="6" fill="#fff"/><rect x="17" y="12" width="22" height="8" rx="3" fill="#fff" opacity=".75"/>',
    ]
    return f'<svg viewBox="0 0 56 56" aria-hidden="true"><rect width="56" height="56" rx="14" fill="{c}"/>{shapes[i % 3]}</svg>'

LOGO = ('<svg width="42" height="42" viewBox="0 0 40 40" aria-hidden="true"><rect width="40" height="40" rx="10" fill="#0f4a33"/>'
        '<path d="M12 15c0-3 3-4 8-4s8 1 8 4l2 15c0 3-4 4-10 4s-10-1-10-4z" fill="#f2a516"/>'
        '<path d="M15 14q5 3 10 0" stroke="#0f4a33" stroke-width="2" fill="none"/><circle cx="20" cy="24" r="3" fill="#c8322b"/></svg>')

WA_ICON = ('<svg width="30" height="30" viewBox="0 0 32 32" aria-hidden="true"><path fill="#fff" d="M16 3a13 13 0 0 0-11.2 19.6L3 29l6.6-1.7A13 13 0 1 0 16 3zm0 23.6a10.6 10.6 0 0 1-5.4-1.5l-.4-.2-3.9 1 1-3.8-.2-.4A10.6 10.6 0 1 1 16 26.6zm5.8-7.9c-.3-.2-1.9-.9-2.2-1s-.5-.2-.7.2-.8 1-1 1.2-.4.2-.7 0a8.7 8.7 0 0 1-4.3-3.8c-.3-.6.3-.5 1-1.7.1-.2 0-.4 0-.6l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6a1.2 1.2 0 0 0-.9.4 3.7 3.7 0 0 0-1.1 2.7 6.4 6.4 0 0 0 1.3 3.4 14.6 14.6 0 0 0 5.6 5c2.1.9 2.9 1 4 .8a3.4 3.4 0 0 0 2.2-1.6 2.8 2.8 0 0 0 .2-1.6c-.1-.2-.3-.3-.7-.5z"/></svg>')

HERO_SVG = (pathlib.Path(__file__).parent / "hero.svg").read_text()

SCHEMA = {
    "@context": "https://schema.org", "@type": "WholesaleStore",
    "name": BIZ["name"], "url": SITE + "/", "logo": SITE + "/assets/img/logo.svg",
    "telephone": BIZ["tel"], "email": BIZ["email"], "foundingDate": str(BIZ["since"]),
    "description": "B2B dry grocery and HORECA distributor in Chennai serving hotels, restaurants, flight kitchens, hospitals and institutions since 1993.",
    "address": {"@type": "PostalAddress", "streetAddress": BIZ["street"], "addressLocality": BIZ["city"],
                "postalCode": BIZ["pin"], "addressRegion": BIZ["state"], "addressCountry": "IN"},
    "areaServed": ["Chennai", "Tamil Nadu", "South India"],
}

def page(path, title, desc, body, current):
    url = SITE + path
    nav = "".join(f'<a href="{h}"{" aria-current=\"page\"" if h == current else ""}>{e(t)}</a>' for h, t in NAV)
    full_title = title if path == "/" else f"{title} | {BIZ['name']}"
    schema = f'<script type="application/ld+json">{json.dumps(SCHEMA)}</script>' if path == "/" else ""
    return f'''<!DOCTYPE html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(full_title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{BIZ['name']}">
<meta property="og:title" content="{e(full_title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta name="theme-color" content="#0f4a33">
<link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@100..125,500..900&family=Hind:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/css/style.css">
{schema}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header"><div class="hd">
  <a class="logo" href="/" aria-label="{BIZ['name']} home">{LOGO}<span>{BIZ['short']}<small>Chennai · since {BIZ['since']}</small></span></a>
  <button class="menu-btn" aria-label="Open menu" aria-expanded="false" aria-controls="nav"><span></span><span></span><span></span></button>
  <nav class="nav" id="nav" aria-label="Main">{nav}<a class="btn pri" href="/contact/">Get a quote</a></nav>
  <a class="btn pri" href="/contact/">Get a quote</a>
</div></header>
<main id="main">
{body}
</main>
<footer class="site-footer band"><div class="wrap">
  <div class="cols">
    <div><h3>{BIZ['name']}</h3><p>B2B dry grocery and HORECA distribution in Chennai, serving hotels, restaurants, flight kitchens, hospitals and institutions since {BIZ['since']}.</p><p>FSSAI licensed · MSME registered · GST registered</p></div>
    <div><h3>Explore</h3><ul>{"".join(f'<li><a href="{h}">{e(t)}</a></li>' for h, t in NAV[1:])}</ul></div>
    <div><h3>Reach us</h3><ul>
      <li><a href="tel:{BIZ['tel']}">{BIZ['phone']}</a></li>
      <li><a href="mailto:{BIZ['email']}">{BIZ['email']}</a></li>
      <li><a href="https://wa.me/{BIZ['wa']}" target="_blank" rel="noopener">WhatsApp us</a></li>
      <li>{e(ADDR)}</li></ul></div>
  </div>
  <div class="legal">© <span id="yr">2026</span> {BIZ['name']}. All rights reserved.</div>
</div></footer>
<a class="wa" href="https://wa.me/{BIZ['wa']}" target="_blank" rel="noopener" aria-label="Chat with us on WhatsApp">{WA_ICON}</a>
<script src="/assets/js/site.js" defer></script>
</body>
</html>
'''

def page_hero(title, text, crumb):
    return f'''<section class="band page-hero"><div class="wrap"><div>
<div class="crumbs"><a href="/">Home</a> / {e(crumb)}</div>
<h1>{e(title)}</h1><p class="lead">{e(text)}</p></div>
<a class="btn pri" href="/contact/">Request a quote</a></div></section>'''

QUOTE_FORM = f'''<form class="quote" novalidate>
  <h3 style="margin:0">Request a quote</h3>
  <div class="row2">
    <label>Your name<input name="name" required autocomplete="name"></label>
    <label>Business name<input name="business" required autocomplete="organization"></label>
  </div>
  <div class="row2">
    <label>Phone<input name="phone" type="tel" required autocomplete="tel"></label>
    <label>City<input name="city" autocomplete="address-level2" placeholder="Chennai"></label>
  </div>
  <label>Type of kitchen<select name="type"><option>Hotel</option><option>Restaurant / QSR</option><option>Flight kitchen / lounge</option><option>Hospital</option><option>College / institution</option><option>Caterer</option><option>Other</option></select></label>
  <label>Products and quantities<textarea name="need" placeholder="For example: Sona Masoori 25 kg × 20, sunflower oil 15 L × 10, tea bags"></textarea></label>
  <button class="btn pri" type="submit" style="justify-self:start">Send enquiry on WhatsApp</button>
  <div class="out" role="status"></div>
</form>'''

CTA_BAND = f'''<section class="band saff"><div class="wrap ctaband">
<h2>Need a supplier you can count on?</h2>
<div class="cta" style="margin:0"><a class="btn dark" href="/contact/">Request a quote</a><a class="btn ghost" href="tel:{BIZ['tel']}">Call {BIZ['phone']}</a></div>
</div></section>'''

def tile(href, title, text, bg, accent, art):
    return f'''<a class="tile" href="{href}"><svg viewBox="0 0 300 300" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><rect width="300" height="300" fill="{bg}"/><circle cx="225" cy="80" r="85" fill="{accent}"/>{art}<path d="M0 235h300v65H0z" fill="#000" opacity=".22"/></svg><div><h3>{e(title)}</h3><p>{e(text)}</p><span class="go">Learn more</span></div></a>'''

PREMIUM_BAND = """<section class="band premium"><div class="wrap g2" style="align-items:center">
  <img src="/assets/img/sree-premium-label.png" alt="Sree Premium label: Fine quality, hygienically processed, pure and natural. Since 1993." width="706" height="360" loading="lazy">
  <div><h2>Sree Premium, our own label</h2>
  <p class="mute">Spices, pulses and dry fruits cleaned, checked and packed in our own repacking unit, in sizes that suit professional kitchens.</p>
  <div class="badges" style="margin-top:0"><span class="badge">Fine quality</span><span class="badge">Hygienically processed</span><span class="badge">Pure and natural</span></div>
  </div></div></section>"""

def home():
    trust = "".join(f"<span>{e(c)}</span>" for c in CLIENTS)
    years = 2026 - BIZ["since"]
    return f'''
<section class="band green"><div class="wrap hero">
  <div>
    <h1>Your kitchen's supply partner since {BIZ['since']}</h1>
    <p class="lead mute">Rice, pulses, oils, spices, sauces, tea and packaging for hotels, restaurants, flight kitchens and institutions across South India. One supplier, one invoice, delivered on time.</p>
    <div class="cta"><a class="btn pri" href="/contact/">Request a quote</a><a class="btn ghost" href="tel:{BIZ['tel']}">Call {BIZ['phone']}</a></div>
  </div>
  {HERO_SVG}
</div></section>

<section class="band slim" style="border-bottom:1px solid var(--line)"><div class="wrap trust"><span class="l">Trusted by</span>{trust}</div></section>

<section class="band"><div class="wrap">
  <div class="g2" style="align-items:end;margin-bottom:30px">
    <h2 style="margin:0">A family business that keeps professional kitchens stocked</h2>
    <p class="mute" style="margin:0">For more than three decades we have sourced, stored, repacked and delivered the staples kitchens depend on, so chefs and purchase teams can stay focused on the food.</p>
  </div>
  <div class="g3">
    <div class="pt"><h3>One-stop sourcing</h3><p class="mute">Dry grocery, oils, spices, sauces, beverages and packaging from a single supplier and a single invoice.</p></div>
    <div class="pt"><h3>Price you can plan on</h3><p class="mute">Contract pricing on key lines such as edible oil, through our institutional channel partnerships.</p></div>
    <div class="pt"><h3>Delivered on time</h3><p class="mute">Our own vehicles serve Chennai, with scheduled supply across Tamil Nadu and South India.</p></div>
  </div>
  <div class="badges"><span class="badge">FSSAI licensed</span><span class="badge">MSME registered</span><span class="badge">GST registered</span><span class="badge">Unilever Food Solutions channel partner</span><span class="badge">AWL institutional channel partner</span></div>
</div></section>

<section class="band tint"><div class="wrap">
  <h2>Why kitchens choose us</h2>
  <div class="g3" style="margin-top:26px">
    {tile("/about/", f"{years} years of service", "A family business, now in its second generation.", "#0f4a33", "#16603f", '<g fill="#f2a516"><rect x="160" y="70" width="24" height="60"/><rect x="194" y="30" width="24" height="100"/><rect x="228" y="90" width="24" height="40"/></g>')}
    {tile("/who-we-serve/", "Who we serve", "Star hotels, QSR, flight kitchens, hospitals and campuses.", "#c8322b", "#d9493f", '<path d="M150 130a60 60 0 0 1 120 0z" fill="#f4f0e6"/><rect x="140" y="128" width="140" height="10" rx="4" fill="#e5ddca"/><circle cx="210" cy="66" r="7" fill="#f4f0e6"/>')}
    {tile("/products/", "Our products", "Ten categories, national brands and our own Sree Premium.", "#b9780a", "#d38b07", '<g transform="translate(160 60) scale(1.5)"><path d="M6 18c0-10 8-14 26-14s26 4 26 14l4 46c0 8-12 12-30 12S2 72 2 64z" fill="#efe3c4"/><rect x="18" y="34" width="28" height="16" rx="3" fill="#0f4a33"/></g>')}
  </div>
</div></section>

''' + PREMIUM_BAND + f'''
<section class="band saff"><div class="wrap nums">
  <div><b>{BIZ['since']}</b>Serving kitchens since</div>
  <div><b>390+</b>Institutional and HORECA clients</div>
  <div><b>7+</b>National brands, plus our own label</div>
  <div><b>10</b>Product categories</div>
</div></section>

<section class="band"><div class="wrap">
  <h2>How ordering works</h2>
  <div class="steps" style="margin-top:26px">
    <div class="step"><b>1</b><h3>Share your list</h3><p>Send your products and monthly volumes by WhatsApp, phone or the quote form.</p></div>
    <div class="step"><b>2</b><h3>Get your quote</h3><p>We price your list, including contract pricing where it applies.</p></div>
    <div class="step"><b>3</b><h3>Fix a schedule</h3><p>We agree delivery days that fit your kitchen and storage.</p></div>
    <div class="step"><b>4</b><h3>Delivered</h3><p>Our team delivers on schedule, with one invoice and one contact.</p></div>
  </div>
</div></section>

<section class="band tint"><div class="wrap g2" style="align-items:center">
  <p class="promise">"Find it, stock it, deliver it on time. That has been our promise to every kitchen since {BIZ['since']}."</p>
  <div><p class="mute">We work alongside purchase managers and chefs, so the kitchen always has what the menu needs.</p><a class="btn dark" href="/about/">Our story</a></div>
</div></section>

<section class="band green"><div class="wrap g2">
  <div class="info">
    <h2>Get a quote</h2>
    <p class="mute">Tell us what your kitchen needs. We reply with prices and a delivery plan.</p>
    <p><b>Address</b>{e(ADDR)}</p>
    <p><b>Phone and WhatsApp</b><a href="tel:{BIZ['tel']}">{BIZ['phone']}</a></p>
    <p><b>Email</b><a href="mailto:{BIZ['email']}">{BIZ['email']}</a></p>
  </div>
  {QUOTE_FORM}
</div></section>'''

def about():
    return page_hero("About us", f"Started in {BIZ['since']} in Vyasarpadi, Chennai, Sree Provision Stores has grown from a neighbourhood provision business into a trusted B2B supplier for more than 390 kitchens.", "About us") + f'''
<section class="band"><div class="wrap g2">
  <div><h2>Our story</h2>
    <p>Our founder started with a simple idea: a kitchen should never run short. Over three decades that idea became a full institutional supply operation, with our own warehouse, delivery vehicles and repacking unit.</p>
    <p>Today the second generation runs the business with the same promise, now backed by modern supply chain practice, channel partnerships with leading national brands and our own Sree Premium label.</p></div>
  <div><h2>What we value</h2>
    <div class="pt" style="margin-bottom:20px"><h3>Reliability</h3><p class="mute">The right stock, on the agreed day, every time.</p></div>
    <div class="pt" style="margin-bottom:20px"><h3>Quality</h3><p class="mute">FSSAI-licensed handling, trusted brands and checked repacking.</p></div>
    <div class="pt"><h3>Partnership</h3><p class="mute">We work alongside purchase teams and chefs, not just take orders.</p></div></div>
</div></section>
<section class="band tint"><div class="wrap g3">
  <div class="pt"><h3>Our warehouse</h3><p class="mute">Stock held in Chennai so regular lines are always ready to dispatch.</p></div>
  <div class="pt"><h3>Our repacking unit</h3><p class="mute">Staples packed under our Sree Premium label in hotel-size packs.</p></div>
  <div class="pt"><h3>Our team</h3><p class="mute">A family-led team for sourcing, quality, accounts and delivery, with one contact for every client.</p></div>
</div></section>
<section class="band"><div class="wrap">
  <h2>Registrations and partnerships</h2>
  <div class="badges"><span class="badge">FSSAI licensed</span><span class="badge">MSME registered</span><span class="badge">GST registered</span><span class="badge">Unilever Food Solutions channel partner</span><span class="badge">AWL institutional channel partner</span><span class="badge">Te-A-Me authorised distributor</span></div>
</div></section>''' + CTA_BAND

def serve():
    cards = "".join(f'<div class="card">{icon(i)}<div><h3>{e(t)}</h3><p>{e(d)}</p><ul>{"".join(f"<li>{e(x)}</li>" for x in pts)}</ul></div></div>' for i, (t, d, pts) in enumerate(SERVE))
    trust = "".join(f"<span>{e(c)}</span>" for c in CLIENTS)
    return page_hero("Who we serve", "Each kind of kitchen buys differently. We set up supply around your menu, volumes and delivery windows.", "Who we serve") + f'''
<section class="band"><div class="wrap cards">{cards}</div></section>
<section class="band tint slim"><div class="wrap trust"><span class="l">Trusted by</span>{trust}</div></section>''' + CTA_BAND

def products():
    cards = "".join(f'<div class="card">{icon(i)}<div><h3>{e(t)}</h3><p>{e(", ".join(items))}</p></div></div>' for i, (t, items) in enumerate(PRODUCTS))
    return page_hero("Our products", "Bulk and catering packs across ten categories. If it is used in a professional kitchen and it is not listed, ask us and we will source it.", "Our products") + f'''
<section class="band"><div class="wrap cards">{cards}</div></section>
''' + gallery() + PREMIUM_BAND + f'''
<section class="band tint"><div class="wrap ctaband">
  <div><h2>Want our current price list?</h2><p class="mute" style="margin:0">Prices change with the market. Message us and we will send today's rates.</p></div>
  <a class="btn dark" href="https://wa.me/{BIZ['wa']}?text={'Hello%20Sree%20Provision%2C%20please%20share%20your%20current%20price%20list.'}" target="_blank" rel="noopener">Get price list on WhatsApp</a>
</div></section>''' + CTA_BAND

def gallery():
    out = ['<section class="band" style="border-top:1px solid var(--line)"><div class="wrap"><h2>From our godown</h2><p class="mute" style="max-width:44em">A look at some of the spices, pulses and dry fruits we stock. Ask us for grades, pack sizes and today\'s rates.</p>']
    for heading, items in GALLERY:
        figs = "".join(
            f'<figure><img src="{IMG_BASE}{f}.jpg" alt="{e(n)}" loading="lazy" decoding="async" onerror="this.closest(\'figure\').remove()"><figcaption>{e(n)}</figcaption></figure>'
            for f, n in items)
        out.append(f'<h3 style="margin-top:30px">{e(heading)}</h3><div class="gallery">{figs}</div>')
    out.append('</div></section>')
    return "".join(out)

def brands():
    cards = "".join(f'<div class="brand"><b>{e(n)}</b><span>{e(d)}</span><br><span class="tag">{e(t)}</span></div>' for n, d, t in BRANDS)
    return page_hero("Brands we distribute", "Authorised channel partnerships with national brands, plus our own label for everyday kitchen staples.", "Brands") + f'''
<section class="band"><div class="wrap cards">{cards}</div></section>''' + CTA_BAND

def contact():
    return page_hero("Contact us", "Tell us what your kitchen needs. We reply with prices and a delivery plan.", "Contact") + f'''
<section class="band"><div class="wrap g2">
  <div class="info">
    <h2>Talk to us</h2>
    <p><b>Address</b>{e(ADDR)}</p>
    <p><b>Phone and WhatsApp</b><a href="tel:{BIZ['tel']}">{BIZ['phone']}</a></p>
    <p><b>Email</b><a href="mailto:{BIZ['email']}">{BIZ['email']}</a></p>
    <div class="cta"><a class="btn dark" href="https://wa.me/{BIZ['wa']}" target="_blank" rel="noopener">WhatsApp us</a><a class="btn ghost" href="https://www.google.com/maps/search/?api=1&query={MAPQ}" target="_blank" rel="noopener">Get directions</a></div>
  </div>
  {QUOTE_FORM}
</div></section>
<section class="band tint"><div class="wrap">
  <iframe class="map" title="Map to Sree Provision Stores" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://maps.google.com/maps?q={MAPQ}&output=embed"></iframe>
</div></section>
<section class="band"><div class="wrap" style="max-width:860px">
  <h2>Common questions</h2>
  <details><summary>Which areas do you deliver to?</summary><p>We deliver across Chennai with our own vehicles and run scheduled supply to clients across Tamil Nadu and South India.</p></details>
  <details><summary>Can you supply products that are not on your list?</summary><p>Yes. Send us the product and specification and we will source it for you.</p></details>
  <details><summary>Do you offer contract pricing?</summary><p>Yes, on key lines such as edible oil, through our institutional channel partnerships. Ask us for a quote on your monthly volumes.</p></details>
  <details><summary>How do I get a price list?</summary><p>Message us on WhatsApp at {BIZ['phone']}. Prices move with the market, so we share current rates on request.</p></details>
</div></section>'''

def notfound():
    return page_hero("Page not found", "The page you were looking for has moved or does not exist.", "Not found") + '''
<section class="band"><div class="wrap"><a class="btn dark" href="/">Go to the home page</a></div></section>'''

PAGES = [
    ("/", "Sree Provision Stores | HORECA and institutional food supplier, Chennai",
     "Chennai B2B supplier of rice, pulses, oils, spices, sauces, tea and packaging for hotels, restaurants, flight kitchens and institutions since 1993.", home),
    ("/about/", "About us", "Family-run Chennai food distributor since 1993, serving 390+ hotels, restaurants and institutions.", about),
    ("/who-we-serve/", "Who we serve", "Supply for star hotels, restaurants, flight kitchens, hospitals, colleges and caterers across South India.", serve),
    ("/products/", "Our products", "Rice, pulses, edible oils, flour, spices, dry fruits, tea, sauces and packaging in bulk catering packs.", products),
    ("/brands/", "Brands we distribute", "Unilever Food Solutions, Fortune, Daawat, MDH, Te-A-Me, TSK, Pine Valley and our own Sree Premium.", brands),
    ("/contact/", "Contact us", "Call or WhatsApp +91 89253 06684 or visit us in Vyasarpadi, Chennai for a quote.", contact),
]

def main():
    for path, title, desc, fn in PAGES:
        d = OUT / path.strip("/")
        d.mkdir(parents=True, exist_ok=True)
        (d / "index.html").write_text(page(path, title, desc, fn(), path))
    (OUT / "404.html").write_text(page("/404", "Page not found", "Page not found.", notfound(), ""))
    (OUT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"  <url><loc>{SITE}{p}</loc></url>\n" for p, *_ in PAGES) + "</urlset>\n")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
    print("built", len(PAGES) + 1, "pages into", OUT)

if __name__ == "__main__":
    main()
