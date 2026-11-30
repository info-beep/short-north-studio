#!/usr/bin/env python3
"""Builds the Sun Studio Tan inner pages.

Every page shares one header, menu and footer, so they live here once instead of
being pasted into ten files. Edit the copy below, then run:

    python3 _build/pages.py

from the site folder (scrollcraft/builds/sun-studio-tan). Output is plain HTML,
no framework. The homepage (index.html) is hand-built and is not touched.

Facts come from the Sun Studio Tan Business and Brand Report (Nov 26, 2026).
Prices come from Joey's official price sheet (Nov 30, 2026). The sheet's
cost column is internal and never goes on the site.
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BOOK = "https://book.sunstudiotan.com"
TEL = "tel:+16143330051"
PHONE = "(614) 333-0051"
EMAIL = "info@sunstudiotan.com"
ADDRESS = "612 N High St, upstairs, Columbus, OH 43215"

# shades, light to deep
BARE, PALE, SAND, BASE, BUILD, BRONZED, ESPRESSO = (
    "#F1E4D6", "#EDDCCB", "#E2C09E", "#D6A47A", "#8C5C46", "#6A3F25", "#2B1A10")
LIGHT_GROUNDS = {BUILD, BRONZED, ESPRESSO}

SITEMAP = [
    ("Home", "index.html", []),
    ("Spray Tanning", "spray-tanning/index.html", [
        ("Classic Airbrush", "spray-tanning/classic-airbrush/index.html"),
        ("Heated EVOLV Airbrush", "spray-tanning/heated-evolv-airbrush/index.html"),
        ("Find Your Tan", "spray-tanning/find-your-tan/index.html"),
        ("Bridal & Special Events", "spray-tanning/bridal/index.html"),
    ]),
    ("Teeth Whitening", "teeth-whitening/index.html", []),
    ("Pricing & Memberships", "pricing/index.html", []),
    ("About", "about/index.html", []),
    ("FAQs & Tan Prep", "faq/index.html", []),
    ("Contact & Location", "contact/index.html", []),
]
BAR = [("Spray Tanning", "spray-tanning/index.html"), ("Whitening", "teeth-whitening/index.html"),
       ("Pricing", "pricing/index.html"), ("About", "about/index.html"),
       ("FAQs", "faq/index.html"), ("Contact", "contact/index.html")]

BUSINESS = {
    "@context": "https://schema.org", "@type": "BeautySalon", "name": "Sun Studio Tan",
    "description": "Custom airbrush spray tans and LED teeth whitening in Columbus' Short North.",
    "telephone": "+1-614-333-0051", "email": EMAIL, "url": "https://sunstudiotan.com",
    "address": {"@type": "PostalAddress", "streetAddress": "612 N High St", "addressLocality": "Columbus",
                "addressRegion": "OH", "postalCode": "43215", "addressCountry": "US"},
    "areaServed": "Columbus, OH", "priceRange": "$$",
}


def rel(depth):
    return "../" * depth


def menu_panel(r, here):
    items = []
    for name, path, subs in SITEMAP:
        cur = ' aria-current="page"' if path == here else ""
        sub = ""
        if subs:
            sub = '<ul class="menu-sub">' + "".join(
                f'<li><a href="{r}{p}"{" aria-current=\"page\"" if p == here else ""}>{n}</a></li>' for n, p in subs) + "</ul>"
        items.append(f'<li><a href="{r}{path}"{cur}>{name}</a>{sub}</li>')
    return f'''<div class="menu-panel" id="site-menu" role="dialog" aria-modal="true" aria-label="Site menu" inert tabindex="-1">
  <div class="menu-panel__top"><a class="menu-panel__mark" href="{r}index.html">Sun Studio Tan</a><button class="menu-close" type="button">Close</button></div>
  <nav aria-label="All pages"><ul class="menu-list">{"".join(items)}</ul></nav>
  <div class="menu-panel__foot"><a class="menu-book" href="{BOOK}">Book Now</a><span>{ADDRESS}</span><a href="{TEL}">Call or text {PHONE}</a></div>
</div>'''


def header(r, here):
    links = "".join(
        f'<li><a href="{r}{p}"{" aria-current=\"page\"" if here.startswith(p.split("/")[0]) else ""}>{n}</a></li>' for n, p in BAR)
    return f'''<div class="bar"><div class="wrap bar__inner">
    <a class="bar__mark" href="{r}index.html">Sun Studio Tan</a>
    <nav class="bar__nav" aria-label="Main"><ul>{links}<li><a class="bar__book" href="{BOOK}">Book Now</a></li></ul></nav>
  </div></div>
  <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="site-menu"><span class="menu-toggle__bars" aria-hidden="true"></span>Menu</button>'''


def footer(r):
    tan = "".join(f'<li><a href="{r}{p}">{n}</a></li>' for n, p in SITEMAP[1][2])
    more = "".join(f'<li><a href="{r}{p}">{n}</a></li>' for n, p, _ in SITEMAP[2:])
    return f'''<footer class="foot"><div class="wrap">
  <div class="foot__grid">
    <div><p class="foot__mark">Sun Studio Tan</p><p>Custom airbrush spray tans and LED teeth whitening in Columbus' Short North.</p><p>{ADDRESS}</p><p><a href="{TEL}">Call or text {PHONE}</a><br><a href="mailto:{EMAIL}">{EMAIL}</a></p></div>
    <div><h2>Spray Tanning</h2><ul><li><a href="{r}spray-tanning/index.html">All spray tans</a></li>{tan}</ul></div>
    <div><h2>Studio</h2><ul>{more}</ul></div>
    <div><h2>Book</h2><ul><li><a href="{BOOK}">Book online</a></li><li><a href="{TEL}">Call or text</a></li><li><a href="{r}pricing/index.html">Gift cards and bundles</a></li></ul></div>
  </div>
  <p class="foot__fine">UV-free sunless color. Results vary with skin, prep and aftercare. Prices and terms are confirmed at checkout.</p>
</div></footer>'''


def page(path, title, desc, ground, crumbs, h1, lede, actions, body, schema=None):
    depth = path.count("/")
    r = rel(depth)
    light = ground in LIGHT_GROUNDS
    crumb = ""
    if crumbs:
        crumb = '<p class="crumbs">' + " / ".join(
            [f'<a href="{r}index.html">Home</a>'] + [f'<a href="{r}{p}">{n}</a>' for n, p in crumbs]) + "</p>"
    ld = ""
    for s in (schema or []):
        ld += f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>\n'
    html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'><rect width='32' height='32' rx='7' fill='%23F1E4D6'/><rect x='13' width='6' height='32' fill='%236A3F25'/></svg>">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..900&family=Geist:wght@400..600&display=swap">
<link rel="stylesheet" href="{r}site.css">
<link rel="stylesheet" href="{r}menu.css">
{ld}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="hero{' hero--light' if light else ''}" style="--g:{ground}">
  {header(r, path)}
  <div class="wrap hero__body">
    {crumb}
    <h1>{h1}</h1>
    <p class="hero__lede">{lede}</p>
    <div class="hero__actions">{actions.replace("{R}", r)}</div>
  </div>
</header>
<main id="main">
{body.replace("{R}", r)}
</main>
{footer(r)}
{menu_panel(r, path)}
<script src="{r}site.js"></script>
</body>
</html>
'''
    out = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w") as f:
        f.write(html)
    print("wrote", path)


def book(label="Book Your Tan"):
    return f'<a class="btn" href="{BOOK}">{label}</a>'


def cta(h, p, label="Book Your Tan", second=""):
    return f'''<section class="cta-band"><div class="wrap">
  <h2>{h}</h2><p>{p}</p>
  <div class="hero__actions"><a class="btn" href="{BOOK}">{label}</a>{second}</div>
</div></section>'''


TRIO = f'''<div class="trio">
  <a href="{{R}}spray-tanning/classic-airbrush/index.html" style="--g:{BASE};--hi:#2B1A10"><span><b>BASE</b><span class="t-meta">Norvell Original. A classic, understated sun-kissed finish.</span></span><span class="t-price">$42</span></a>
  <a href="{{R}}spray-tanning/classic-airbrush/index.html#build" style="--g:{BUILD};--hi:#FFF4E8"><span><b>BUILD</b><span class="t-meta">Norvell Venetian. Violet-brown tone, olive finish.</span></span><span class="t-price">$52</span></a>
  <a href="{{R}}spray-tanning/heated-evolv-airbrush/index.html" style="--g:{BRONZED};--hi:#FFF4E8"><span><b>BRONZED</b><span class="t-meta">Evolv Heated Custom. Warm mist, fully customized.</span></span><span class="t-price">$62</span></a>
</div>'''

VISIT = '''<ol class="steps">
  <li><div><h3>Talk shade first</h3><p>Tell us the depth you want, the date you need it for, and anything your skin has done with color before. We match the formula and shade to you.</p></div></li>
  <li><div><h3>Airbrushed by hand</h3><p>A real person applies your tan in the studio, adjusting coverage as we go. No booth, no UV.</p></div></li>
  <li><div><h3>Rinse on your schedule</h3><p>You leave with the rinse time for your formula. Need to shower sooner? Add the 2-Hour Rinse or the Express Upgrade, $9 each.</p></div></li>
  <li><div><h3>Let it develop</h3><p>Color can keep developing after the first rinse, often through the next day. About 7 to 10 days of wear is typical, depending on your skin, prep and aftercare.</p></div></li>
</ol>'''

FAQ = [
    ("How long will my spray tan last?", "About 7 to 10 days is typical. Your skin, prep and aftercare all play a part, so think of that as a range, not a promise."),
    ("Will it look orange?", "We tailor the shade and depth to your skin tone and what you want. If you usually pull warm or have had an orange result somewhere else, tell us at your appointment. Our violet-brown BUILD formula is the one to ask about, or we will choose another option with you."),
    ("How do I prep, and what should I wear?", "Gently exfoliate and do any shaving or waxing the day before. Arrive clean, dry and free of heavy lotions, oils and deodorant. Bring loose, dark clothes and easy shoes for afterward. Follow the prep instructions sent with your booking."),
    ("How do I choose BASE, BUILD or BRONZED?", "BASE for an everyday glow, BUILD for a deeper violet-brown tone, BRONZED for the warm Evolv experience and a customized finish. Still undecided? Try <a href=\"{R}spray-tanning/find-your-tan/index.html\">Find Your Tan</a>, or tell us your preferred depth and occasion when you arrive."),
    ("When can I shower, and when is the color finished?", "Follow the rinse time assigned to your formula. Want to shower sooner? Add the 2-Hour Rinse or the Express Upgrade ($9 each) when you book. Color can still develop afterward, often through the next day. Hold off on sweating, swimming or getting wet until your rinse instructions say so."),
    ("How do I keep my color even?", "Follow the first-rinse instructions, pat dry, and moisturize regularly once the color has developed. Go easy on harsh scrubs and long, hot soaks."),
    ("How should I plan for a wedding or photos?", "Book a trial a few weeks ahead if you can. The final tan usually lands one or two days before the event. Give us the date and we will work backward with you. More on the <a href=\"{R}spray-tanning/bridal/index.html\">bridal page</a>."),
    ("What's the cancellation or late policy?", "Cancel or reschedule at least five hours before your appointment. Arriving 10 minutes late forfeits the appointment and a fee applies. Your booking confirmation shows the fee."),
    ("How do I book, and can I walk in?", f"Book online at <a href=\"{BOOK}\">book.sunstudiotan.com</a>, or call or text <a href=\"{TEL}\">{PHONE}</a>. Book ahead for a confirmed time, especially if you want a same-day visit."),
    ("Where's the entrance, and where do I park?", "We're upstairs at 612 N High St in the Short North. The studio lists up to two hours of validated parking at The Joseph Garage on Russell Street. Bring your ticket in, and check validation for your appointment time."),
    ("How do I use my Groupon?", "Pick the matching Groupon option when you book and bring the voucher to check-in. Voucher terms vary by deal, so check which service you bought, the expiration, and any booking or deposit conditions."),
    ("Can I buy a single visit or a package?", "Yes. The booking site has single sessions, memberships, gift cards and prepaid bundles. Review the included visits and the billing or redemption terms before checkout."),
    ("How much is whitening, and how long is the visit?", "A standard in-studio BleachBright LED session is 30 minutes and $139. Check the booking page for current offers and any deposit."),
    ("Will whitening change crowns or veneers?", "Whitening is meant for natural tooth color. Crowns, veneers and fillings generally keep their existing shade. Results vary. Tell us about restorations, recent dental work or sensitivity before your session."),
    ("What if I have sensitivity or a dental concern?", "Some people get temporary sensitivity or gum irritation. Let us know your history. If you have tooth pain, cavities, bleeding gums or mouth sores, check with your dentist before whitening."),
    ("What should I do after whitening?", "Skip dark foods and drinks and smoking for 24 hours, and follow the aftercare sheet from your visit. Contact your dentist for severe or persistent symptoms."),
]


def faq_html(items):
    return '<div class="faq">' + "".join(
        f'<details><summary>{q}</summary><div><p>{a}</p></div></details>' for q, a in items) + "</div>"


def faq_schema(items):
    import re
    strip = lambda s: re.sub(r"<[^>]+>", "", s.replace("{R}", ""))
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in items]}


# =============================================================== pages ====

page("spray-tanning/index.html",
     "Custom Airbrush Spray Tans in Columbus | Sun Studio Tan, Short North",
     "Hand-applied airbrush spray tans in Columbus' Short North. Three levels: BASE $42, BUILD $52 and heated Evolv BRONZED $62. Custom shade matching, UV-free color.",
     BASE, [], "Spray tans, airbrushed by hand.",
     "UV-free sunless color, matched to your skin tone and the depth you actually want. A real person applies every tan, upstairs on North High Street.",
     book() + f'<a class="link" href="{{R}}spray-tanning/find-your-tan/index.html">Not sure which? Find your tan</a>',
     f'''<section class="sec"><div class="wrap">
  <p class="eyebrow">Three levels</p>
  <h2>Pick your depth.</h2>
  <p class="soft prose" style="margin-top:1rem">Every level is applied by hand with custom shade matching. The difference is the formula, the finish and how the application feels.</p>
  {TRIO}
</div></section>

<section class="sec sec--dark" id="bridal"><div class="wrap feature">
  <div>
    <p class="eyebrow">Featured: Bridal &amp; Special Events</p>
    <h2>The wedding glow, planned backward from your date.</h2>
    <p class="soft prose" style="margin-top:1rem">Book a trial a few weeks out so we can lock in your shade, then your final tan one or two days before. Bridal parties and groups welcome.</p>
    <div class="hero__actions"><a class="btn" href="{{R}}spray-tanning/bridal/index.html">Plan your bridal tan</a></div>
  </div>
  <p class="big-price">$125<small>Bridal Trial, on the booking menu.</small></p>
</div></section>

<section class="sec"><div class="wrap split">
  <div><p class="eyebrow">Your visit</p><h2>What actually happens.</h2></div>
  <div>{VISIT}<p class="note">First time? Read <a href="{{R}}faq/index.html">tan prep</a> before you come in. It makes the biggest difference to how even and how long your color lasts.</p></div>
</div></section>

{cta("Show up glowing.", "Book online in a minute, or call or text " + PHONE + ". We'll help you choose a shade and plan the rinse around your schedule.", second=f'<a class="link" href="{{R}}pricing/index.html">See all pricing</a>')}''')

page("spray-tanning/classic-airbrush/index.html",
     "Classic Airbrush Spray Tan Columbus: BASE & BUILD | Sun Studio Tan",
     "Classic airbrush spray tans in the Short North. BASE (Norvell Original, $42) for an everyday glow, BUILD (Norvell Venetian, $52) for violet-brown depth.",
     BASE, [("Spray Tanning", "spray-tanning/index.html")], "Classic Airbrush.",
     "Two Norvell formulas, sprayed by hand and matched to your skin. Start everyday with BASE, or go deeper and cooler with BUILD.",
     book(),
     f'''<section class="sec" id="base"><div class="wrap split">
  <div><p class="eyebrow">BASE · Norvell Original</p><h2>The everyday glow.</h2></div>
  <div class="prose">
    <p>A classic, understated sun-kissed finish. BASE is the tan that looks like a good week of weather, not a filter. It's an easy first tan and an easy habit.</p>
    <ul class="rows"><li><h3>BASE single session</h3><span class="price">$42</span><p>Norvell Original, airbrushed by hand with custom shade matching.</p></li>
    <li><h3>Base membership</h3><span class="price">$24.99/mo</span><p>Up to 2 tans a month, classic finish, upgrade anytime, rewards.</p></li>
    <li><h3>Spray &amp; Stay</h3><span class="price">$9.99/mo</span><p>1 tan a month, no commitment, exclusive promos. Card only.</p></li></ul>
  </div>
</div></section>

<section class="sec sec--tint" id="build"><div class="wrap split">
  <div><p class="eyebrow">BUILD · Norvell Venetian</p><h2>More depth, less orange worry.</h2></div>
  <div class="prose">
    <p>A violet-brown, olive-inspired finish with more depth. If you usually pull warm, or you've had an orange result somewhere else, BUILD is the formula to ask about.</p>
    <ul class="rows"><li><h3>BUILD single session</h3><span class="price">$52</span><p>Norvell Venetian, airbrushed by hand with custom shade matching.</p></li>
    <li><h3>Build membership</h3><span class="price">$39.99/mo</span><p>Unlimited Build tans, any custom color, priority booking, rewards.</p></li></ul>
  </div>
</div></section>

<section class="sec"><div class="wrap split">
  <div><p class="eyebrow">Your visit</p><h2>About 15 minutes on our side, then the rinse is yours.</h2></div>
  <div>{VISIT}</div>
</div></section>

<section class="sec sec--tint"><div class="wrap">
  <p class="eyebrow">Want it warm?</p>
  <h2>Meet BRONZED.</h2>
  <p class="soft prose" style="margin-top:1rem">Our signature heated Evolv airbrush, applied warm and custom-finished. <a class="link" href="{{R}}spray-tanning/heated-evolv-airbrush/index.html">See Heated EVOLV Airbrush</a></p>
</div></section>

{cta("Pick BASE or BUILD.", "Not sure? Tell us your depth and occasion when you arrive, or take the 3-question chooser first.", second=f'<a class="link" href="{{R}}spray-tanning/find-your-tan/index.html">Find your tan</a>')}''')

page("spray-tanning/heated-evolv-airbrush/index.html",
     "Heated EVOLV Airbrush Spray Tan in Columbus | BRONZED at Sun Studio Tan",
     "BRONZED: our signature heated Evolv airbrush spray tan in Columbus' Short North. Applied warm, custom-finished to your skin tone. $62 a session.",
     BRONZED, [("Spray Tanning", "spray-tanning/index.html")], "Heated EVOLV Airbrush.",
     "BRONZED is our signature: the Evolv airbrush, applied warm and finished to your skin tone and the depth you want. No cold-mist gasp. No UV.",
     book("Book BRONZED") + f'<a class="link" href="#price">$62 a session</a>',
     f'''<section class="sec"><div class="wrap split">
  <div><p class="eyebrow">Why heated</p><h2>Warm application. Tailored finish.</h2></div>
  <div class="prose">
    <p>Most spray tans hit cold. The heated Evolv airbrush is applied warm, so the appointment feels more like a treatment and less like standing in a breeze.</p>
    <p>Then we finish it to you. Your skin tone, the depth you asked for, and what you're tanning for all shape the result. It's the most customized airbrush tan on our menu, and the one we'd pick for photos, stages and big days.</p>
  </div>
</div></section>

<section class="sec sec--tint"><div class="wrap split">
  <div><p class="eyebrow">Who it's for</p><h2>When the tan is part of the plan.</h2></div>
  <div><ul class="rows">
    <li><h3>Weddings and events</h3><p>Trial it a few weeks out, then book your final tan one or two days before. See <a href="{{R}}spray-tanning/bridal/index.html">Bridal &amp; Special Events</a>.</p></li>
    <li><h3>Photos, performances, nights out</h3><p>A customized finish built for being looked at.</p></li>
    <li><h3>Anyone who hates the cold mist</h3><p>Warm application, same hand-applied care.</p></li>
    <li><h3>Warm-toned skin</h3><p>Tell us if you pull warm and we'll tailor the shade around it, or talk through BUILD instead.</p></li>
  </ul></div>
</div></section>

<section class="sec"><div class="wrap split">
  <div><p class="eyebrow">Your visit</p><h2>What happens in the room.</h2></div>
  <div>{VISIT}</div>
</div></section>

<section class="sec sec--dark" id="price"><div class="wrap feature">
  <div>
    <p class="eyebrow">BRONZED pricing</p>
    <h2>Heated Evolv, one session.</h2>
    <p class="soft prose" style="margin-top:1rem">Or go unlimited: the Bronzed membership is $59.99 a month for unlimited tans on every solution, plus a whitening session at member pricing. Bought a Groupon for heated airbrush? Choose the matching Groupon option when you book.</p>
    <div class="hero__actions">{book("Book BRONZED")}</div>
  </div>
  <p class="big-price">$62<small>a session, or $59.99/mo unlimited</small></p>
</div></section>

<section class="sec"><div class="wrap">
  <p class="eyebrow">Quick answers</p><h2>Before you book.</h2>
  {faq_html([FAQ[0], FAQ[1], FAQ[4], FAQ[2]])}
</div></section>

{cta("Get BRONZED.", "Upstairs at 612 N High St. Validated parking at The Joseph Garage on Russell Street.", "Book BRONZED", f'<a class="link" href="{{R}}spray-tanning/find-your-tan/index.html">Compare all three</a>')}''',
     schema=[{"@context": "https://schema.org", "@type": "Service", "name": "Heated Evolv airbrush spray tan (BRONZED)",
              "serviceType": "Spray tan", "provider": BUSINESS, "areaServed": "Columbus, OH",
              "offers": {"@type": "Offer", "price": "62", "priceCurrency": "USD"}}])

page("spray-tanning/find-your-tan/index.html",
     "Find Your Tan: Compare BASE, BUILD & BRONZED | Sun Studio Tan Columbus",
     "Compare Sun Studio Tan's three spray tan levels side by side, or answer three questions and get a recommendation. BASE $42, BUILD $52, BRONZED $62.",
     PALE, [("Spray Tanning", "spray-tanning/index.html")], "Find your tan.",
     "Three questions, one recommendation. Or skip ahead and compare all three side by side.",
     '<a class="btn" href="#chooser">Start the chooser</a><a class="link" href="#compare">Compare options</a>',
     f'''<section class="sec" id="chooser"><div class="wrap">
  <p class="eyebrow">The chooser</p><h2>Three questions.</h2>
  <form class="quiz" id="tan-quiz" onsubmit="return false">
    <fieldset><legend>How deep do you want to go?</legend><div class="choices">
      <label><input type="radio" name="depth" value="subtle"><span>Subtle, everyday</span></label>
      <label><input type="radio" name="depth" value="deeper"><span>Noticeably deeper</span></label>
      <label><input type="radio" name="depth" value="full"><span>Full bronze</span></label></div></fieldset>
    <fieldset><legend>Do you pull warm, or ever turned orange?</legend><div class="choices">
      <label><input type="radio" name="warm" value="yes"><span>Yes</span></label>
      <label><input type="radio" name="warm" value="no"><span>No</span></label>
      <label><input type="radio" name="warm" value="unsure"><span>Not sure</span></label></div></fieldset>
    <fieldset><legend>What's it for?</legend><div class="choices">
      <label><input type="radio" name="when" value="everyday"><span>Everyday</span></label>
      <label><input type="radio" name="when" value="trip"><span>Vacation or a night out</span></label>
      <label><input type="radio" name="when" value="event"><span>Wedding, photos or stage</span></label></div></fieldset>
    <div class="result" id="tan-result" role="status" aria-live="polite" hidden>
      <p class="eyebrow">Start with</p>
      <b data-r="name">BASE</b>
      <p data-r="formula"></p>
      <p data-r="why"></p>
      <div class="hero__actions"><a class="btn" href="{BOOK}">Book Your Tan</a><a class="link" data-r="bridal" href="{{R}}spray-tanning/bridal/index.html" hidden>Plan your bridal tan</a></div>
    </div>
  </form>
  <p class="note">This is a starting point. At your appointment we'll confirm the shade with you before we spray.</p>
</div></section>

<section class="sec sec--tint" id="compare"><div class="wrap">
  <p class="eyebrow">Side by side</p><h2>Compare options.</h2>
  <table class="table">
    <caption>Spray tan levels compared</caption>
    <thead><tr><th scope="col">Level</th><th scope="col">Formula</th><th scope="col">Finish</th><th scope="col">Application</th><th scope="col" class="num">Single</th></tr></thead>
    <tbody>
      <tr><th scope="row">BASE</th><td data-label="Formula">Norvell Original</td><td data-label="Finish">Classic, understated sun-kissed</td><td data-label="Application">Airbrushed by hand</td><td class="num" data-label="Single">$42</td></tr>
      <tr><th scope="row">BUILD</th><td data-label="Formula">Norvell Venetian</td><td data-label="Finish">Violet-brown, olive-inspired, more depth</td><td data-label="Application">Airbrushed by hand</td><td class="num" data-label="Single">$52</td></tr>
      <tr><th scope="row">BRONZED</th><td data-label="Formula">Evolv Heated Custom</td><td data-label="Finish">Warm, custom-finished to you</td><td data-label="Application">Heated airbrush, applied warm</td><td class="num" data-label="Single">$62</td></tr>
    </tbody>
  </table>
  {TRIO}
</div></section>

{cta("Still deciding?", "Tell us your preferred depth and occasion at your appointment. We'll help you choose before anything gets sprayed.", second=f'<a class="link" href="{TEL}">Call or text {PHONE}</a>')}''')

page("spray-tanning/bridal/index.html",
     "Bridal Spray Tan Columbus: Trials & Wedding Week Glow | Sun Studio Tan",
     "Bridal spray tans in Columbus' Short North. Bridal Trial $125. Plan a trial a few weeks out and your final tan one or two days before the wedding. Groups welcome.",
     BARE, [("Spray Tanning", "spray-tanning/index.html")], "Bridal &amp; Special Events.",
     "Your wedding, your photos, your color. We'll plan your tan backward from the date so the glow lands exactly when it should.",
     book("Book a Bridal Trial") + f'<a class="link" href="{TEL}">Booking a group? Call or text</a>',
     f'''<section class="sec"><div class="wrap split">
  <div><p class="eyebrow">The timeline</p><h2>Work backward from the big day.</h2></div>
  <div><ol class="steps">
    <li><div><h3>A few weeks out: the trial</h3><p>We try your shade and formula, you live with it, and we adjust. Wedding photos are not the time for surprises.</p></div></li>
    <li><div><h3>One or two days before: the final tan</h3><p>Timed so the color has developed and settled by the ceremony. Give us the date and we'll tell you exactly when to book.</p></div></li>
    <li><div><h3>The day of: nothing</h3><p>Moisturize, get dressed, glow. Your tan's job is done.</p></div></li>
  </ol></div>
</div></section>

<section class="sec sec--dark"><div class="wrap feature">
  <div>
    <p class="eyebrow">Bridal pricing</p>
    <h2>Bridal Trial.</h2>
    <p class="soft prose" style="margin-top:1rem">On the booking menu as Bridal Trial. Ask us how your final tan is booked alongside it, and about Wedding Week Glow for the full plan.</p>
    <div class="hero__actions">{book("Book a Bridal Trial")}</div>
  </div>
  <p class="big-price">$125<small>Bridal Trial</small></p>
</div></section>

<section class="sec"><div class="wrap split">
  <div><p class="eyebrow">Which level?</p><h2>Most brides go warm.</h2></div>
  <div class="prose">
    <p>Our signature <a href="{{R}}spray-tanning/heated-evolv-airbrush/index.html">heated Evolv BRONZED</a> is the most customized finish on the menu, which is why it's a favorite for photos. If you pull warm, BUILD's violet-brown formula is worth a trial too. We'll decide together at the trial.</p>
    <ul class="rows">
      <li><h3>Bridal parties and groups</h3><p>Bridesmaids, moms, the whole party. Call or text <a href="{TEL}">{PHONE}</a> to line up appointments together.</p></li>
      <li><h3>Not a wedding?</h3><p>Same plan for prom, photo shoots, performances, pageants, vacations and anything with a date on it.</p></li>
      <li><h3>Smile too</h3><p>Pair your tan with <a href="{{R}}teeth-whitening/index.html">LED teeth whitening</a> before the big day.</p></li>
    </ul>
  </div>
</div></section>

<section class="sec sec--tint"><div class="wrap">
  <p class="eyebrow">Bridal questions</p><h2>The usual worries, answered.</h2>
  {faq_html([FAQ[6], FAQ[1], FAQ[2], FAQ[0]])}
</div></section>

{cta("Say yes to the trial.", "Send us your date and we'll build the plan.", "Book a Bridal Trial", f'<a class="link" href="{TEL}">Call or text {PHONE}</a>')}''')

page("teeth-whitening/index.html",
     "LED Teeth Whitening in Columbus | BleachBright at Sun Studio Tan",
     "In-studio BleachBright LED teeth whitening in Columbus' Short North. 30-minute session $139, 3-session package $299, $34 for Bronzed members. Pair it with a spray tan.",
     "#FBF7F2", [], "LED teeth whitening.",
     "A 30-minute BleachBright LED session, in the same studio as your tan. Glow and smile in one trip.",
     book("Book Whitening") + '<a class="link" href="#price">$139 a session</a>',
     f'''<section class="sec" id="price"><div class="wrap split">
  <div><p class="eyebrow">Pricing</p><h2>Simple.</h2></div>
  <div><ul class="rows">
    <li><h3>Single session</h3><span class="price">$139</span><p>One 30-minute in-studio BleachBright LED appointment.</p></li>
    <li><h3>3-session package</h3><span class="price">$299</span><p>Best for lasting results. Three sessions, redeemed one visit at a time.</p></li>
    <li><h3>Bronzed member price</h3><span class="price">$34</span><p>One session a month at member pricing with a <a href="{{R}}pricing/index.html#memberships">Bronzed membership</a>.</p></li>
  </ul><p class="note">Check the booking page for current offers and any deposit.</p></div>
</div></section>

<section class="sec sec--tint"><div class="wrap split">
  <div><p class="eyebrow">Your visit</p><h2>Thirty minutes, start to finish.</h2></div>
  <div><ol class="steps">
    <li><div><h3>Quick check-in</h3><p>Tell us about crowns, veneers, fillings, recent dental work or sensitivity. Those change what to expect.</p></div></li>
    <li><div><h3>The session</h3><p>BleachBright gel and LED light, in the studio, about 30 minutes.</p></div></li>
    <li><div><h3>Aftercare</h3><p>Skip dark foods and drinks and smoking for 24 hours, and follow the aftercare sheet from your visit.</p></div></li>
  </ol></div>
</div></section>

<section class="sec"><div class="wrap">
  <p class="eyebrow">Good to know</p><h2>Honest expectations.</h2>
  {faq_html(FAQ[12:16])}
</div></section>

{cta("Bronzed and bright.", "Party photos, family dinners, the office thing you can't skip. Book whitening on its own or right after your tan.", "Book Whitening", f'<a class="link" href="{{R}}spray-tanning/index.html">Add a spray tan</a>')}''')

page("pricing/index.html",
     "Spray Tan Prices & Memberships Columbus | Sun Studio Tan Pricing",
     "Sun Studio Tan pricing: BASE $42, BUILD $52, heated Evolv BRONZED $62, memberships from $9.99/month, LED whitening $139, Bridal Trial $125. Short North, Columbus.",
     BUILD, [], "Pricing &amp; Memberships.",
     "Every price in one place. Memberships and package terms are confirmed at checkout.",
     book() + '<a class="link" href="#memberships">Memberships</a>',
     f'''<section class="sec"><div class="wrap">
  <p class="eyebrow">Spray tans</p><h2>Single sessions.</h2>
  <table class="table">
    <caption>Spray tan single-session prices</caption>
    <thead><tr><th scope="col">Level</th><th scope="col">Formula</th><th scope="col">Finish</th><th scope="col" class="num">Price</th></tr></thead>
    <tbody>
      <tr><th scope="row">BASE</th><td data-label="Formula">Norvell Original</td><td data-label="Finish">Classic, understated sun-kissed</td><td class="num" data-label="Price">$42</td></tr>
      <tr><th scope="row">BUILD</th><td data-label="Formula">Norvell Venetian</td><td data-label="Finish">Violet-brown, more depth</td><td class="num" data-label="Price">$52</td></tr>
      <tr><th scope="row">BRONZED</th><td data-label="Formula">Evolv Heated Custom</td><td data-label="Finish">Warm application, tailored finish</td><td class="num" data-label="Price">$62</td></tr>
    </tbody>
  </table>
  <h3 style="margin-top:3rem">Add-ons</h3>
  <ul class="rows">
    <li><h3>2-Hour Rinse</h3><span class="price">$9</span><p>Rinse add-on for any tan.</p></li>
    <li><h3>Express Upgrade</h3><span class="price">$9</span><p>5-minute rinse for any tan.</p></li>
    <li><h3>Wellness Boosts: Lift, Recover, Balance</h3><span class="price">$7 each</span><p>Lift for firmer-feeling skin, Recover to hydrate, Balance to calm and restore. Added to your tan, per visit.</p></li>
  </ul>
</div></section>

<section class="sec sec--dark" id="memberships"><div class="wrap">
  <p class="eyebrow">Memberships</p>
  <h2>Tan more. Pay less.</h2>
  <table class="table table--dark">
    <caption>Monthly memberships</caption>
    <thead><tr><th scope="col">Membership</th><th scope="col">What you get</th><th scope="col" class="num">Monthly</th></tr></thead>
    <tbody>
      <tr><th scope="row">Spray &amp; Stay</th><td data-label="What you get">1 tan a month, no commitment, exclusive promos. Card only.</td><td class="num" data-label="Monthly">$9.99</td></tr>
      <tr><th scope="row">Base</th><td data-label="What you get">Up to 2 tans a month, classic finish, upgrade anytime, rewards.</td><td class="num" data-label="Monthly">$24.99</td></tr>
      <tr><th scope="row">Build</th><td data-label="What you get">Unlimited Build tans, any custom color, priority booking, rewards.</td><td class="num" data-label="Monthly">$39.99</td></tr>
      <tr><th scope="row">Bronzed</th><td data-label="What you get">Unlimited tans on every solution, the heated booth, our longest-lasting finish, rewards, and whitening at the $34 member price.</td><td class="num" data-label="Monthly">$59.99</td></tr>
    </tbody>
  </table>
  <p class="note note--dark">$30 annual facility fee, charged at signup. Cancel or pause anytime within the year at no additional charge.</p>
  <div class="hero__actions"><a class="btn" href="{BOOK}">Join on the booking site</a></div>
</div></section>

<section class="sec"><div class="wrap split">
  <div><p class="eyebrow">Everything else</p><h2>Whitening, bridal, gifts.</h2></div>
  <div><ul class="rows">
    <li><h3>LED teeth whitening</h3><span class="price">$139</span><p>One 30-minute BleachBright session. <a href="{{R}}teeth-whitening/index.html">Details</a></p></li>
    <li><h3>Whitening, 3 sessions</h3><span class="price">$299</span><p>Best for lasting results. Redeemed one at a time.</p></li>
    <li><h3>Whitening, Bronzed members</h3><span class="price">$34</span><p>One session a month at member pricing.</p></li>
    <li><h3>Bridal Trial</h3><span class="price">$125</span><p>Lock in your wedding shade a few weeks out. <a href="{{R}}spray-tanning/bridal/index.html">Bridal planning</a></p></li>
    <li><h3>Gift cards and prepaid bundles</h3><p>Available on the booking site. Bundles redeem one visit at a time.</p></li>
  </ul></div>
</div></section>

<section class="sec sec--tint"><div class="wrap split">
  <div><p class="eyebrow">Policies</p><h2>The fine print, in plain English.</h2></div>
  <div><ul class="rows">
    <li><h3>Cancel or reschedule</h3><p>At least five hours before your appointment.</p></li>
    <li><h3>Running late</h3><p>Arriving 10 minutes late forfeits the appointment and a fee applies. Your booking confirmation shows the fee.</p></li>
    <li><h3>Groupon</h3><p>Choose the matching Groupon option when you book and bring your voucher. Terms vary by deal.</p></li>
  </ul></div>
</div></section>

{cta("Pick a level. Book it.", "Not sure which level? Three questions and we'll point you to one.", second=f'<a class="link" href="{{R}}spray-tanning/find-your-tan/index.html">Find your tan</a>')}''')

page("about/index.html",
     "About Sun Studio Tan | Joey Anthony, Columbus Spray Tan Expert",
     "Sun Studio Tan is owner-led by Joey Anthony, with more than 20 years in tanning. Custom airbrush spray tans and LED whitening, upstairs at 612 N High St in the Short North.",
     ESPRESSO, [], "Real hands. Real shade matching.",
     "Sun Studio Tan is an owner-led studio in Columbus' Short North, built on one idea: a real person should match your color to you.",
     book() + f'<a class="link" href="{{R}}contact/index.html">Visit the studio</a>',
     f'''<section class="sec"><div class="wrap split">
  <div><p class="eyebrow">Joey Anthony</p><h2>Twenty-plus years of getting color right.</h2></div>
  <div class="prose">
    <p>Joey Anthony has spent more than two decades in the tanning industry, launching and running salons in Los Angeles, Studio City, New York and Powell, with a client list that has included celebrity clientele on both coasts.</p>
    <p>Sun Studio Tan has served Columbus since 2016. In March 2024 the studio opened in the Short North, upstairs at 612 N High St, next to The Joseph Hotel.</p>
    <p>The approach hasn't changed: you talk to the person who's going to tan you. We match the shade to your skin and the depth you want, talk you through prep and timing, and plan the rinse around your actual life.</p>
  </div>
</div></section>

<section class="sec sec--tint"><div class="wrap">
  <p class="eyebrow">What we do</p><h2>Two services. Done properly.</h2>
  <div class="cols3">
    <div><h3>Custom airbrush tans</h3><p class="soft">Three levels, all applied by hand: BASE, BUILD and our signature heated Evolv BRONZED. <a href="{{R}}spray-tanning/index.html">Spray tanning</a></p></div>
    <div><h3>LED teeth whitening</h3><p class="soft">30-minute in-studio BleachBright sessions, often booked the same visit as a tan. <a href="{{R}}teeth-whitening/index.html">Whitening</a></p></div>
    <div><h3>Big days</h3><p class="soft">Bridal trials, wedding parties, stage and photo prep, planned backward from your date. <a href="{{R}}spray-tanning/bridal/index.html">Bridal</a></p></div>
  </div>
</div></section>

<section class="sec"><div class="wrap split">
  <div><p class="eyebrow">In the neighborhood</p><h2>Part of the Short North.</h2><figure class="photo"><picture><source srcset="{{R}}assets/short-north-street.webp" type="image/webp"><img src="{{R}}assets/short-north-street.jpg" width="1000" height="1333" loading="lazy" alt="North High Street at East Poplar in the Short North: brick sidewalk, flower planters and storefronts"></picture><figcaption>Our block of North High Street.</figcaption></figure></div>
  <div class="prose">
    <p>From Highball Halloween with live neon body art to Glow Bingo nights, the studio shows up for the neighborhood it calls home. Follow along for the next one.</p>
  </div>
</div></section>

{cta("Come meet us.", "Upstairs at 612 N High St. Call or text " + PHONE + " with any question before you book.", second=f'<a class="link" href="{{R}}contact/index.html">Directions and parking</a>')}''',
     schema=[BUSINESS])

page("faq/index.html",
     "Spray Tan FAQs & Tan Prep Guide | Sun Studio Tan Columbus",
     "How to prep for a spray tan, what to wear, when to shower, how long it lasts, and answers about booking, parking, Groupon and LED teeth whitening at Sun Studio Tan.",
     PALE, [], "FAQs &amp; tan prep.",
     "Prep is half the tan. Here's how to get the most even, longest-lasting color, plus answers to everything people ask us.",
     '<a class="btn" href="#prep">Tan prep checklist</a><a class="link" href="#faqs">All FAQs</a>',
     f'''<section class="sec" id="prep"><div class="wrap">
  <p class="eyebrow">Tan prep</p><h2>Before, during, after.</h2>
  <div class="cols3">
    <div><h3>The day before</h3><ul class="check">
      <li>Gently exfoliate.</li><li>Shave or wax now, not tomorrow.</li><li>Moisturize dry spots like elbows, knees and feet.</li></ul></div>
    <div><h3>Day of</h3><ul class="check">
      <li>Arrive clean and dry.</li><li>No heavy lotions, oils, makeup or deodorant.</li><li>Wear loose, dark clothes and easy shoes.</li><li>Tell us if you pull warm or have an event date.</li></ul></div>
    <div><h3>After</h3><ul class="check">
      <li>Follow your formula's rinse time.</li><li>No sweating, swimming or getting wet until then.</li><li>Pat dry. Moisturize daily once it's developed.</li><li>Go easy on scrubs and long hot soaks.</li></ul></div>
  </div>
  <p class="note">Your booking confirmation includes prep instructions for your appointment. When they differ from this page, follow the confirmation.</p>
</div></section>

<section class="sec sec--tint" id="faqs"><div class="wrap">
  <p class="eyebrow">Spray tanning</p><h2>Tanning questions.</h2>
  {faq_html(FAQ[0:8])}
</div></section>

<section class="sec"><div class="wrap">
  <p class="eyebrow">Booking and visiting</p><h2>Getting here.</h2>
  {faq_html(FAQ[8:12])}
</div></section>

<section class="sec sec--tint"><div class="wrap">
  <p class="eyebrow">Teeth whitening</p><h2>Whitening questions.</h2>
  {faq_html(FAQ[12:16])}
</div></section>

{cta("Prepped? Book it.", "Still have a question? Call or text " + PHONE + ". You'll get a real answer.", second=f'<a class="link" href="{TEL}">Call or text</a>')}''',
     schema=[faq_schema(FAQ)])

page("contact/index.html",
     "Contact & Directions | Sun Studio Tan, 612 N High St, Columbus OH",
     "Sun Studio Tan is upstairs at 612 N High St in Columbus' Short North. Call or text (614) 333-0051. Validated parking at The Joseph Garage on Russell Street.",
     SAND, [], "Contact &amp; location.",
     "Upstairs at 612 N High St in the Short North, next to The Joseph Hotel. By appointment.",
     book() + f'<a class="link" href="{TEL}">Call or text {PHONE}</a>',
     f'''<section class="sec"><div class="wrap split">
  <div>
    <p class="eyebrow">Find us</p><h2>Upstairs on High.</h2>
    <ul class="facts">
      <li><b>Address</b>612 N High St, upstairs<br>Columbus, OH 43215</li>
      <li><b>Call or text</b><a href="{TEL}">{PHONE}</a></li>
      <li><b>Email</b><a href="mailto:{EMAIL}">{EMAIL}</a></li>
      <li><b>Parking</b>Up to two hours of validated parking at The Joseph Garage on Russell Street. Bring your ticket in and check validation for your appointment time.</li>
      <li><b>Hours</b>By appointment. See open times on the <a href="{BOOK}">booking calendar</a>.</li>
    </ul>
  </div>
  <iframe class="map" title="Map to Sun Studio Tan, 612 N High St, Columbus" loading="lazy" referrerpolicy="no-referrer-when-downgrade"
    src="https://maps.google.com/maps?q=612%20N%20High%20St%2C%20Columbus%2C%20OH%2043215&amp;z=16&amp;output=embed"></iframe>
</div></section>

<section class="sec sec--tint"><div class="wrap split">
  <div><p class="eyebrow">First visit</p><h2>Getting in.</h2><figure class="photo"><picture><source srcset="{{R}}assets/short-north-street.webp" type="image/webp"><img src="{{R}}assets/short-north-street.jpg" width="1000" height="1333" loading="lazy" alt="North High Street at East Poplar in the Short North: brick sidewalk, flower planters and storefronts"></picture><figcaption>North High Street at East Poplar. We're upstairs at 612.</figcaption></figure></div>
  <div><ol class="steps">
    <li><div><h3>Park</h3><p>The Joseph Garage on Russell Street. Keep your ticket for validation.</p></div></li>
    <li><div><h3>Head upstairs</h3><p>We're on the upper floor at 612 N High St. Your booking confirmation has the access details.</p></div></li>
    <li><div><h3>Arrive on time</h3><p>Ten minutes late forfeits the appointment. Need to move it? Reschedule at least five hours ahead.</p></div></li>
  </ol></div>
</div></section>

{cta("See you upstairs.", "Book online, or call or text and we'll find you a time.", second=f'<a class="link" href="mailto:{EMAIL}">Email us</a>')}''',
     schema=[BUSINESS])
