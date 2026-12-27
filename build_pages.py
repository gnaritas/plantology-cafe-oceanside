#!/usr/bin/env python3
"""Plantology Café (Oceanside CA) — page generator, template v2 floor, 2026-12-27 (card t_c1112736).

Facts sourced 2026-12-27 from: San Diego Union-Tribune 2024-02-14 plant-shops guide,
corner.inc/place/pveeoG6G8Non (updated 2026-11-20), plantology-cafe.wherevi.com +
plantology-cafe.wheree.com listing mirrors, mapquest.com listing, Apple Maps listing
snippet, Facebook Page 100069840644602 (name/phone/address/email), registry GBP notes
(4.8 stars, pid ChIJddrt7FNv3IARs8qesOwhsXM), storefront photos fb-01/fb-08 ("Rooted in
Oceanside" signage). Unverified items omitted (no La Morena claim, no menu prices).
"""
import os

HOST = "https://plantology-cafe-oceanside-demo.up.railway.app"
BIZ = "Plantology Café"
ADDR = "913 S Coast Hwy, Oceanside, CA 92054"
PHONE_DISPLAY = "(760) 805-3258"
PHONE_TEL = "+17608053258"
FB = "https://www.facebook.com/p/Plantology-100069840644602/"
IG = "https://www.instagram.com/plantology_oside/"
MAP_EMBED = "https://google.com/maps?q=913+S+Coast+Hwy,+Oceanside,+CA+92054&output=embed"
TODAY = "2026-12-27"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "public")
os.makedirs(OUT, exist_ok=True)

HOURS = [
    ("Monday", "7:00 am – 1:00 pm"),
    ("Tuesday", "Closed"),
    ("Wednesday", "7:00 am – 4:00 pm"),
    ("Thursday", "7:00 am – 4:00 pm"),
    ("Friday", "7:00 am – 4:00 pm"),
    ("Saturday", "7:00 am – 4:00 pm"),
    ("Sunday", "7:00 am – 4:00 pm"),
]

NAV = """    <nav class="links" aria-label="Main">
      <a href="/">Home</a>
      <a href="/coffee">Coffee</a>
      <a href="/plants">Plants</a>
      <a href="/food">Food</a>
      <a href="/visit">Visit</a>
      <a href="/about">About</a>
      <a href="/contact">Contact</a>
    </nav>"""

MARK = """<svg class="mark" viewBox="0 0 64 64" aria-hidden="true"><rect x="2" y="2" width="60" height="60" rx="16" fill="#e87d63"/><path d="M32 12c-9 6-13 14-13 22 0 9 6 16 13 18 7-2 13-9 13-18 0-8-4-16-13-22z" fill="#1c3a2e"/><path d="M32 16v34" stroke="#e87d63" stroke-width="2.4" stroke-linecap="round"/><path d="M32 26c-4-3-8-4-11-3 1 4 4 7 8 8M32 36c4-3 8-4 11-3-1 4-4 7-8 8" stroke="#e87d63" stroke-width="2.2" stroke-linecap="round" fill="none"/></svg>"""

HEAD_TMPL = """<!DOCTYPE html>
<!-- BUILT-{today} -->
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<meta name="description" content="{desc}">
<link rel="canonical" href="{host}{path}">
<meta property="og:type" content="website">
<meta property="og:title" content="{ogtitle}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{host}{path}">
<meta property="og:image" content="{host}/og.png">
<meta name="twitter:card" content="summary_large_image">
<title>{title}</title>
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/style.css">
{ld}
</head><body>
<a class="skip" href="#top">Skip to content</a>
<header class="site" id="top">
  <div class="nav">
    <a class="brand" href="/">
      {mark}
      <span><b>Plantology Café</b><small>Oceanside · California</small></span>
    </a>
{nav}
  </div>
</header>
"""

FOOTER = """
<footer class="site">
  <div class="inner footline">
    <b>Plantology Café</b> · 913 S Coast Hwy, Oceanside, CA 92054 · <a href="tel:+17608053258">(760) 805-3258</a><br>
    Mon 7 am–1 pm · Tue closed · Wed–Sun 7 am–4 pm<br>
    <a href="/">Home</a> · <a href="/coffee">Coffee</a> · <a href="/plants">Plants</a> · <a href="/food">Food</a> · <a href="/visit">Visit</a> · <a href="/about">About</a> · <a href="/contact">Contact</a> · <a href="/privacy">Privacy</a><br>
    <a href="https://www.instagram.com/plantology_oside/">Instagram</a> · <a href="https://www.facebook.com/p/Plantology-100069840644602/">Facebook</a>
  </div>
</footer>
</body>
</html>
"""

def ld(obj):
    import json
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + '</script>'

def page(fname, title, desc, body, extra_ld=None):
    lds = [ld(o) if isinstance(o, dict) else o for o in (extra_ld or [])]
    html = HEAD_TMPL.format(today=TODAY, desc=desc, host=HOST, path="" if fname == "index.html" else "/" + fname[:-5],
                            ogtitle=title.replace("&amp;", "&"), title=title, ld="\n".join(lds), mark=MARK, nav=NAV)
    html += body + FOOTER
    open(os.path.join(OUT, fname), "w", encoding="utf-8").write(html)
    print("wrote", fname, len(html))

def crumb(*items):
    els = [{"@type": "ListItem", "position": i + 1, "name": n, "item": HOST + p} for i, (n, p) in enumerate(items)]
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": els}

LOCAL_BIZ = {"@context": "https://schema.org", "@type": "CafeOrCoffeeShop", "name": BIZ,
    "alternateName": ["Plantology Cafe", "Plantas y Café"],
    "description": "Family-run coffee shop meets plant nursery in the Townsite district of Oceanside — specialty lattes, cafe de olla, tortas oaxaqueñas, and around 300 locally grown houseplants with a DIY potting room.",
    "address": {"@type": "PostalAddress", "streetAddress": "913 S Coast Hwy", "addressLocality": "Oceanside",
                "addressRegion": "CA", "postalCode": "92054", "addressCountry": "US"},
    "geo": {"@type": "GeoCoordinates", "latitude": 33.1871622, "longitude": -117.3723555},
    "telephone": PHONE_TEL, "priceRange": "$10–20",
    "openingHoursSpecification": [
        {"@type": "OpeningHoursSpecification", "dayOfWeek": "Monday", "opens": "07:00", "closes": "13:00"},
        {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Wednesday", "Thursday", "Friday", "Saturday", "Sunday"], "opens": "07:00", "closes": "16:00"}],
    "sameAs": [FB, IG],
    "url": HOST + "/", "image": HOST + "/og.png"}

# ---------------------------------------------------------------- index
page("index.html",
     "Coffee Shop &amp; Plant Nursery — Plantology Café, Oceanside CA",
     "Plantology Café is a family-run coffee shop meets plant nursery at 913 S Coast Hwy in Oceanside's Townsite district — specialty lattes, cafe de olla, tortas oaxaqueñas, and around 300 locally grown plants with a DIY potting room.",
     """
<section class="hero">
  <p class="kicker light">Townsite · Oceanside, California</p>
  <h1 class="wordmark">PLANTOLOGY<span>CAFÉ</span></h1>
  <p class="tagline">Coffee shop meets plant nursery — rooted in Oceanside.</p>
  <p class="lede">A family-run corner on South Coast Highway where the espresso bar and the greenhouse share a roof: specialty lattes and cafe de olla beside around 300 houseplants, with a little potting room where you can pot your own plant over a latte.</p>
  <p class="btns">
    <a class="btn coral" href="/coffee">See the coffee</a>
    <a class="btn" href="/plants">Browse the plants</a>
  </p>
</section>

<section class="band"><div class="wrap">
  <p class="kicker">The coffee</p>
  <h2>Lattes with an Oaxacan heart.</h2>
  <p>The drinks list leans warm and spiced and sweet where you want it: cafe de olla, a Mazapán latte, the Mi Tierra — espresso folded with Oaxaca chocolate — plus cookie butter and maple cream cold brew on the seasonal side, a La Fresa, a Mexican mocha with oat milk, and matcha and teas for the neither-coffee-nor crowd.</p>
  <div class="grid">
    <div class="card"><h3>Cafe de olla</h3><p>The warm, spiced pick of the room — the savory, comforting cup locals order first.</p></div>
    <div class="card"><h3>Mi Tierra</h3><p>Espresso blended with Oaxaca chocolate — the customers rave about it.</p></div>
    <div class="card"><h3>Mazapán latte</h3><p>Rich, warmly spiced, the signature sip regulars come back for.</p></div>
  </div>
  <p class="more"><a class="btn" href="/coffee">Full coffee list</a></p>
</div></section>

<section class="band alt"><div class="wrap">
  <p class="kicker">The plants</p>
  <h2>Around 300 plants, grown close to home.</h2>
  <p>Everything in the shop is sourced locally — from growers in Vista, Encinitas, San Marcos and Fallbrook — succulents and air plants out on the small back patio included. Browse the racks, or use the DIY potting room to pot your own; plant giveaways and handcrafted cards and candles from local artisans keep things green on the way out.</p>
  <div class="grid">
    <div class="card"><h3>Locally sourced</h3><p>Vista, Encinitas, San Marcos, Fallbrook — growers we know by name.</p></div>
    <div class="card"><h3>Potting room</h3><p>Pot your own plant over a latte in the little back room.</p></div>
    <div class="card"><h3>Patio greens</h3><p>Succulents and air plants waiting on the small back patio.</p></div>
  </div>
  <p class="more"><a class="btn" href="/plants">The plant side</a></p>
</div></section>

<section class="band"><div class="wrap">
  <p class="kicker">The table</p>
  <h2>Tortas, toast and bakes.</h2>
  <p>Come for breakfast or a slow mid-morning: tortas oaxaqueñas, creamy avocado toast, a jalapeño cheddar bagel, blackberry jam toast, croissants and banana bread — with vegetarian and vegan options across the list. Indoor seats among the greenery, outdoor seats when the coast air is good, and free street parking right outside.</p>
  <p class="more"><a class="btn" href="/food">What's eating</a> &nbsp; <a class="btn coral" href="/visit">Hours &amp; directions</a></p>
</div></section>

<section class="band alt"><div class="wrap">
  <p class="kicker">The family</p>
  <h2>Rooted in Oceanside.</h2>
  <p>Erik Baltadano and his sisters Jennifer and Nallely run Plantology with three decades of family garden industry behind them — their father sold plants at the Oceanside swap meet before the shop existed. The room wears its heart on the wall: a colorful plant mural on the front entrance, and stickers, pins and keychains near the register carrying a Latina, women's and LGBT empowerment theme. Latino-owned, family-run, and rated 4.8 stars on Google.</p>
  <p class="more"><a class="btn" href="/about">Our story</a></p>
</div></section>
""",
     [LOCAL_BIZ, crumb(("Home", "/"))])

# ---------------------------------------------------------------- coffee
coffee_items = [
    ("Cafe de olla", "The warm, spiced pick of the room — comforting, traditional, the savory cup locals order first."),
    ("Mi Tierra", "Espresso folded with Oaxaca chocolate — velvety, the drink customers rave about."),
    ("Mazapán latte", "Rich and warmly spiced — the signature latte regulars come back for."),
    ("Cookie butter latte", "On the seasonal side: sweet, speculoos-warm, built for a cold morning."),
    ("Maple cream cold brew", "Cold brew with a maple cream top — sweet without drowning the coffee."),
    ("La Fresa latte", "Strawberry-forward and smooth — the fruity pick of the list."),
    ("Mexican mocha", "Chocolate and spice with oat milk — dairy-free by default on this one."),
    ("Matcha & teas", "Coffee-free branches of the tree: matcha, and a wide tea selection."),
]
page("coffee.html",
     "Specialty Lattes &amp; Cafe de olla — Plantology Café, Oceanside CA",
     "Plantology Café's drink list in Oceanside's Townsite: cafe de olla, the Mi Tierra Oaxacan-chocolate espresso, Mazapán latte, cookie butter and maple cream cold brew, La Fresa, Mexican mocha with oat milk, matcha and teas.",
     """
<section class="band first"><div class="wrap">
  <p class="kicker">Drinks</p>
  <h1 class="ptitle">The coffee list</h1>
  <p class="lede">Warm, spiced, and sweet where you want it — an Oaxacan-threaded espresso bar with a coffee-free branch or two. Everything is made to order at the bar you saw in the photos; walk in, order, and take a seat among the plants.</p>
  <div class="grid two">
""" + "".join(f'    <div class="card"><h3>{n}</h3><p>{d}</p></div>\n' for n, d in coffee_items) + """  </div>
  <p class="note">Drinks rotate with the seasons — cookie butter and friends come and go with the pantry. Milk options run to oat milk and other dairy-free swaps; ask at the register.</p>
  <p class="more"><a class="btn coral" href="/visit">Hours &amp; directions</a> &nbsp; <a class="btn" href="/plants">Then see the plants</a></p>
</div></section>
""",
     [crumb(("Home", "/"), ("Coffee", "/coffee")),
      {"@context": "https://schema.org", "@type": "Menu", "name": "Plantology Café drinks",
       "hasMenuSection": [{"@type": "MenuSection", "name": "Drinks",
         "hasMenuItem": [{"@type": "MenuItem", "name": n, "description": d} for n, d in coffee_items]}]}])

# ---------------------------------------------------------------- plants
plant_items = [
    ("Around 300 plants in the shop", "The racks stay stocked with houseplants for every shelf and sill — from easy starters to the rare and trending varieties collectors hunt."),
    ("Grown close to home", "Every plant is sourced locally — from growers in Vista, Encinitas, San Marcos and Fallbrook. Close roots, healthy stock."),
    ("Succulents & air plants", "The small back patio holds the succulent and air-plant corner — sunny picks that forgive a forgetful week."),
    ("The DIY potting room", "Pot your own plant over a latte: the little back room is yours, soil and pots included in the experience."),
    ("Plant giveaways", "Leaving with something green is the house rule — giveaways happen often enough to plan around."),
    ("Artisan corners", "Handcrafted cards, candles and small-batch goods from local artists sit by the register."),
]
page("plants.html",
     "Houseplants, Succulents &amp; a Potting Room — Plantology Café, Oceanside CA",
     "Plantology Café is part plant nursery: around 300 houseplants sourced from growers in Vista, Encinitas, San Marcos and Fallbrook, a succulent and air-plant patio, a DIY potting room, giveaways, and artisan cards and candles.",
     """
<section class="band first"><div class="wrap">
  <p class="kicker">The nursery side</p>
  <h1 class="ptitle">Plants, for sale — and for you to pot</h1>
  <p class="lede">The plants are the point of the room. Around 300 of them live here at any given time, all sourced from local growers, and the shop is built so you can leave with something green — or make it your own in the potting room before it goes home with you.</p>
  <div class="grid two">
""" + "".join(f'    <div class="card"><h3>{n}</h3><p>{d}</p></div>\n' for n, d in plant_items) + """  </div>
  <p class="note">Stock moves with the seasons and the growers — if you're after a specific variety, call ahead at (760) 805-3258 and we'll see what's rooted and ready.</p>
  <p class="more"><a class="btn coral" href="/visit">Hours &amp; directions</a> &nbsp; <a class="btn" href="/coffee">Coffee first?</a></p>
</div></section>
""",
     [crumb(("Home", "/"), ("Plants", "/plants")),
      {"@context": "https://schema.org", "@type": "Service", "serviceType": "Houseplant retail and potting experience",
       "provider": {"@type": "CafeOrCoffeeShop", "name": BIZ, "telephone": PHONE_TEL},
       "areaServed": {"@type": "City", "name": "Oceanside"},
       "description": "Around 300 houseplants sourced from local growers in Vista, Encinitas, San Marcos and Fallbrook; succulents and air plants on the back patio; DIY potting room; plant giveaways; artisan cards and candles."}])

# ---------------------------------------------------------------- food
food_items = [
    ("Torta oaxaqueña", "The savory warm pick — an Oaxacan-styled torta that anchors the breakfast crowd."),
    ("Avocado toast", "Creamy, freshly made, the standout toast of the room."),
    ("Jalapeño cheddar bagel", "Sharp and satisfying — for the bagel people."),
    ("Blackberry jam toast", "The lighter, sweeter slice of toast."),
    ("Croissant & banana bread", "Buttery bake-case picks, good with a cafe de olla."),
    ("Turkey pesto panini", "Pressed and herby — the sandwich of the list."),
]
page("food.html",
     "Tortas Oaxaqueñas, Toast &amp; Bakes — Plantology Café, Oceanside CA",
     "What Plantology Café serves beyond the espresso bar: tortas oaxaqueñas, avocado toast, jalapeño cheddar bagel, blackberry jam toast, croissants, banana bread and turkey pesto panini — with vegetarian and vegan options.",
     """
<section class="band first"><div class="wrap">
  <p class="kicker">Kitchen</p>
  <h1 class="ptitle">Things to eat, slowly</h1>
  <p class="lede">The food list is short and leans Oaxacan: tortas for the savory crowd, toast for the bright morning, bake-case sweets for the latte. Vegetarian and vegan options run through it — the register knows the swaps.</p>
  <div class="grid two">
""" + "".join(f'    <div class="card"><h3>{n}</h3><p>{d}</p></div>\n' for n, d in food_items) + """  </div>
  <p class="note">No delivery, no reservations — this is a walk-in room. Takeout is always available; come as you are, the plants don't mind.</p>
  <p class="more"><a class="btn coral" href="/visit">Hours &amp; directions</a> &nbsp; <a class="btn" href="/coffee">See the drinks</a></p>
</div></section>
""",
     [crumb(("Home", "/"), ("Food", "/food")),
      {"@context": "https://schema.org", "@type": "Menu", "name": "Plantology Café food",
       "hasMenuSection": [{"@type": "MenuSection", "name": "Food",
         "hasMenuItem": [{"@type": "MenuItem", "name": n, "description": d} for n, d in food_items]}]}])

# ---------------------------------------------------------------- visit
hours_rows = "".join(
    f'    <tr class="{"closed" if h == "Closed" else ""}"><th scope="row">{d}</th><td>{h}</td></tr>\n'
    for d, h in HOURS)
page("visit.html",
     "Hours, Parking &amp; Directions — Plantology Café, Oceanside CA",
     "Find Plantology Café at 913 S Coast Hwy, Oceanside CA 92054 in the Townsite district: hours, free street parking, wheelchair access, pet-friendly seating, Wi-Fi, takeout — walk-ins only, no reservations.",
     """
<section class="band first"><div class="wrap">
  <p class="kicker">Find us</p>
  <h1 class="ptitle">Hours &amp; directions</h1>
  <p class="lede">913 S Coast Hwy (Hwy 101) — the coral storefront with the hummingbird mural, in Oceanside's Townsite district. Free street parking outside; the door is step-free.</p>
</div></section>
<section class="band"><div class="wrap split">
  <div>
    <h2>Hours</h2>
    <table class="hours">
      <tbody>
""" + hours_rows + """      </tbody>
    </table>
    <p class="note">Walk-ins only — we don't take reservations. Call <a href="tel:+17608053258">(760) 805-3258</a> if you're hunting a specific plant.</p>
    <h2>The little things</h2>
    <ul class="ticks">
      <li>Free street parking right outside</li>
      <li>Wheelchair-accessible entrance, parking, restroom and seating</li>
      <li>Pet-friendly — dogs welcome on the patio seats</li>
      <li>Wi-Fi for laptop afternoons</li>
      <li>Indoor and outdoor seating; takeout always, no delivery</li>
      <li>Cards, debit and tap-to-pay at the register</li>
    </ul>
  </div>
  <div class="mapbox">
    <iframe src=""" + MAP_EMBED + """ title="Map to Plantology Café, 913 S Coast Hwy, Oceanside CA" width="100%" height="420" style="border:0;border-radius:14px" allowfullscreen></iframe>
    <p class="note"><a href=""" + FB + """">Facebook</a> · <a href=""" + IG + """">Instagram</a> · <a href="/contact">Contact form</a></p>
  </div></div></section>
""",
     [crumb(("Home", "/"), ("Visit", "/visit")),
      {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": "What are Plantology Café's hours?",
         "acceptedAnswer": {"@type": "Answer", "text": "Monday 7:00 am to 1:00 pm. Closed Tuesdays. Wednesday through Sunday 7:00 am to 4:00 pm."}},
        {"@type": "Question", "name": "Do you take reservations?",
         "acceptedAnswer": {"@type": "Answer", "text": "No — Plantology Café is walk-ins only, with indoor and outdoor seating. Takeout is available."}},
        {"@type": "Question", "name": "Is there parking near Plantology Café?",
         "acceptedAnswer": {"@type": "Answer", "text": "Yes — free street parking along Coast Highway, right outside the shop."}},
        {"@type": "Question", "name": "Is Plantology Café pet-friendly and wheelchair accessible?",
         "acceptedAnswer": {"@type": "Answer", "text": "Yes to both — dogs are welcome, and the entrance, parking lot, restroom and seating are wheelchair accessible."}}]}])

# ---------------------------------------------------------------- about
page("about.html",
     "A Family Rooted in Oceanside — Plantology Café",
     "The story of Plantology Café: siblings Erik, Jennifer and Nallely Baltadano carry three decades of family garden industry — their father sold plants at the Oceanside swap meet — into a Latino-owned coffee shop and plant nursery in Oceanside's Townsite district.",
     """
<section class="band first"><div class="wrap">
  <p class="kicker">Our story</p>
  <h1 class="ptitle">Rooted in Oceanside</h1>
  <p class="lede">Plantology didn't come out of a business plan so much as a family. The Baltadano siblings have been around plants since before they could walk — their father worked in the garden industry for more than thirty years and sold plants at the Oceanside swap meet.</p>
  <p>Erik and his sisters Jennifer and Nallely opened Plantology Café in 2021, and the shop reads like the family it is: a coffee bar on one side, racks of locally grown plants on the other, a potting room in back, and a mural of colorful, detailed plants greeting you on the front entrance.</p>
  <p>The room wears its values where you can see them. Near the register sit stickers, pins and keychains carrying a Latina, women's and LGBT empowerment theme — the shop is Latino-owned, family-run, and built to be a corner where everybody in the neighborhood recognizes themselves. Regulars call it the best of the best in Oceanside; the 4.8-star Google rating agrees.</p>
  <p class="note">Also known as Plantas y Café — same coral door, same plants, same coffee.</p>
  <p class="more"><a class="btn coral" href="/visit">Come see us</a> &nbsp; <a class="btn" href="/contact">Say hello</a></p>
</div></section>
""",
     [crumb(("Home", "/"), ("About", "/about"))])

# ---------------------------------------------------------------- contact
page("contact.html",
     "Contact — Plantology Café, Oceanside CA",
     "Send Plantology Café a note: questions about plants, hours, events or anything else at 913 S Coast Hwy, Oceanside CA — or call (760) 805-3258, or find us on Instagram and Facebook.",
     """
<section class="band first"><div class="wrap">
  <p class="kicker">Say hello</p>
  <h1 class="ptitle">Write to the shop</h1>
  <p class="lede">Question about a plant, a latte, or something for the room? Send it over — a real person at the shop reads these. For anything urgent, call <a href="tel:+17608053258">(760) 805-3258</a>.</p>
  <form class="cform" method="post" action="/contact">
    <label>Your name<input name="name" required maxlength="120" autocomplete="name"></label>
    <label>Phone (optional)<input name="phone" maxlength="60" autocomplete="tel"></label>
    <label>Email (optional)<input name="email" type="email" maxlength="120" autocomplete="email"></label>
    <label>What's this about?
      <select name="kind">
        <option value="question">A question</option>
        <option value="feedback">Feedback</option>
        <option value="other">Something else</option>
      </select>
    </label>
    <label>Your message<textarea name="message" rows="6" required maxlength="4000"></textarea></label>
    <button class="btn coral" type="submit">Send it</button>
  </form>
  <p class="note">Prefer social? <a href="""" + IG + """">Instagram</a> and <a href="""" + FB + """">Facebook</a> both reach us. The shop is at 913 S Coast Hwy, Oceanside CA 92054 — <a href="/visit">hours here</a>.</p>
</div></section>
""",
     [crumb(("Home", "/"), ("Contact", "/contact"))])

# ---------------------------------------------------------------- privacy
page("privacy.html",
     "Privacy Policy — Plantology Café",
     "How Plantology Café handles the information you send through this website: what the contact form collects, why we keep it, and how to ask us to remove it.",
     """
<section class="band first"><div class="wrap">
  <p class="kicker">Privacy</p>
  <h1 class="ptitle">What we keep, and why</h1>
  <p>The contact form on this site collects your name, and optionally your phone, email, and message. That's it — no accounts, no newsletters, no tracking pixels sold to anyone.</p>
  <p>What you send is delivered by email to the shop so we can answer you. We keep it only as long as it takes to reply; if you'd like yours removed sooner, email or call the shop and we'll delete it the same day.</p>
  <p>If you stop by in person, the register takes cards, debit and tap-to-pay like anywhere else. Questions about this policy? <a href="/contact">Use the contact form</a> or call <a href="tel:+17608053258">(760) 805-3258</a>.</p>
  <p class="note">This page last updated """ + TODAY + """.</p>
</div></section>
""",
     [crumb(("Home", "/"), ("Privacy", "/privacy"))])

# ---------------------------------------------------------------- thanks
page("thanks.html",
     "Note sent — Plantology Café",
     "Your note reached Plantology Café in Oceanside. Someone at the shop reads every message and will get back to you by email soon.",
     """
<section class="band first" style="text-align:center"><div class="wrap">
  <h1 class="ptitle">Thank you — your note is on its way.</h1>
  <p class="lede" style="margin:14px auto 24px">Someone at the shop reads every message and will answer by email. Meanwhile, the plants aren't going anywhere.</p>
  <p><a class="btn coral" href="/plants">See the plants</a> &nbsp; <a class="btn" href="/visit">Hours &amp; directions</a></p>
</div></section>
""",
     [crumb(("Home", "/"), ("Thanks", "/thanks"))])

# ---------------------------------------------------------------- 404
page("404.html",
     "Page not found — Plantology Café",
     "That page isn't here — head back to Plantology Café's coffee, plants, or hours in Oceanside's Townsite district.",
     """
<section class="band first" style="text-align:center"><div class="wrap">
  <h1 class="ptitle">This leaf blew away.</h1>
  <p class="lede" style="margin:14px auto 24px">The page you asked for isn't here. The coffee, the plants, and the coral door all are.</p>
  <p><a class="btn coral" href="/">Back home</a> &nbsp; <a class="btn" href="/visit">Hours &amp; directions</a></p>
</div></section>
""",
     [crumb(("Home", "/"))])

# ---------------------------------------------------------------- assets
CSS = """
:root{
  --green:#1c3a2e; --green2:#25503c; --coral:#e87d63; --pink:#f2a08c;
  --cream:#fbf7ee; --sand:#f1e8d6; --ink:#22302a; --line:#ddd2bc;
  --disp:Georgia,'Times New Roman',serif;
}
*{box-sizing:border-box}
body{margin:0;background:var(--cream);color:var(--ink);font:16px/1.6 -apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,Helvetica,Arial,sans-serif}
a{color:var(--green2)}
.skip{position:absolute;left:-9999px}
.site .nav{max-width:1060px;margin:0 auto;padding:14px 18px;display:flex;align-items:center;justify-content:space-between;gap:14px;flex-wrap:wrap}
.brand{display:flex;align-items:center;gap:10px;text-decoration:none;color:var(--green)}
.brand .mark{width:40px;height:40px;flex:0 0 40px}
.brand b{display:block;font-family:var(--disp);font-size:1.12rem;letter-spacing:.02em}
.brand small{display:block;font-size:.72rem;letter-spacing:.14em;text-transform:uppercase;color:#6d7a6f}
.links{display:flex;gap:14px;flex-wrap:wrap}
.links a{text-decoration:none;color:var(--ink);font-size:.92rem;padding:6px 2px;border-bottom:2px solid transparent}
.links a:hover{border-bottom-color:var(--coral)}
.hero{background:linear-gradient(160deg,var(--green) 0%,var(--green2) 78%);color:var(--cream);text-align:center;padding:64px 18px 56px}
.hero .kicker.light{color:var(--pink)}
.kicker{letter-spacing:.18em;text-transform:uppercase;font-size:.74rem;color:var(--coral);margin:0 0 10px}
.wordmark{font-family:var(--disp);font-size:clamp(2.1rem,7vw,3.6rem);margin:6px 0 2px;letter-spacing:.04em}
.wordmark span{display:block;font-size:.42em;letter-spacing:.5em;color:var(--pink)}
.tagline{font-family:var(--disp);font-style:italic;color:var(--pink);margin:10px 0 14px}
.lede{max-width:640px;margin:0 auto 22px;color:#e9e2d2}
.band .lede{color:#5c6a60;margin-left:0;margin-right:auto}
.band{padding:46px 18px}
.band.first{padding-top:38px}
.band.alt{background:var(--sand)}
.wrap{max-width:1060px;margin:0 auto}
.band h2,.ptitle{font-family:var(--disp);color:var(--green);margin:0 0 14px;font-size:clamp(1.5rem,4vw,2.1rem)}
.band p{max-width:760px}
.grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;margin-top:22px}
.grid.two{grid-template-columns:repeat(2,minmax(0,1fr))}
.card{background:#fff;border:1px solid var(--line);border-radius:14px;padding:16px 16px 14px}
.card h3{margin:0 0 6px;font-family:var(--disp);color:var(--green);font-size:1.05rem}
.card p{margin:0;font-size:.92rem;color:#4a5a50}
.more{margin-top:26px}
.btn{display:inline-block;background:var(--green);color:var(--cream);text-decoration:none;padding:11px 20px;border-radius:999px;font-weight:600;font-size:.95rem;border:0}
.btn.coral{background:var(--coral);color:#2a1510}
.btn:hover{filter:brightness(1.08)}
.note{font-size:.88rem;color:#6d7a6f;max-width:760px}
.split{display:grid;grid-template-columns:1.1fr .9fr;gap:26px;align-items:start}
.hours{border-collapse:collapse;width:100%;max-width:420px;margin:8px 0 18px}
.hours th,.hours td{text-align:left;padding:7px 10px;border-bottom:1px solid var(--line);font-size:.95rem}
.hours th{font-weight:600;color:var(--green)}
.hours tr.closed td{color:#a05545}
.ticks{list-style:none;padding:0;margin:8px 0 18px;max-width:460px}
.ticks li{padding:5px 0 5px 24px;position:relative;font-size:.95rem}
.ticks li::before{content:'🪴';position:absolute;left:0;font-size:.9rem}
.mapbox iframe{width:100%}
.cform{display:grid;gap:14px;max-width:560px;margin-top:8px}
.cform label{display:grid;gap:5px;font-size:.9rem;font-weight:600;color:var(--green)}
.cform input,.cform select,.cform textarea{font:inherit;padding:10px 12px;border:1px solid var(--line);border-radius:10px;background:#fff}
.cform button{justify-self:start;cursor:pointer}
.footline{text-align:center;font-size:.88rem;color:#5c6a60;padding:30px 18px 40px;line-height:1.9}
.footline a{color:var(--green2)}
@media(max-width:760px){
  .grid,.grid.two{grid-template-columns:1fr}
  .split{grid-template-columns:1fr}
  .links{gap:10px}
}
"""
open(os.path.join(OUT, "style.css"), "w").write(CSS)

FAV = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect x="2" y="2" width="60" height="60" rx="16" fill="#e87d63"/><path d="M32 12c-9 6-13 14-13 22 0 9 6 16 13 18 7-2 13-9 13-18 0-8-4-16-13-22z" fill="#1c3a2e"/><path d="M32 16v34" stroke="#e87d63" stroke-width="2.4" stroke-linecap="round"/><path d="M32 26c-4-3-8-4-11-3 1 4 4 7 8 8M32 36c4-3 8-4 11-3-1 4-4 7-8 8" stroke="#e87d63" stroke-width="2.2" stroke-linecap="round" fill="none"/></svg>"""
open(os.path.join(OUT, "favicon.svg"), "w").write(FAV)

SM = ['<?xml version="1.0" encoding="UTF-8?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for p in ["/", "/coffee", "/plants", "/food", "/visit", "/about", "/contact", "/privacy"]:
    SM.append(f"  <url><loc>{HOST}{p}</loc><lastmod>{TODAY}</lastmod></url>")
SM.append("</urlset>")
open(os.path.join(OUT, "sitemap.xml"), "w").write("\n".join(SM) + "\n")

open(os.path.join(OUT, "robots.txt"), "w").write(
    "User-agent: *\nAllow: /\n\nSitemap: " + HOST + "/sitemap.xml\n")

print("assets done")
