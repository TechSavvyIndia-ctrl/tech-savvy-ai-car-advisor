#!/usr/bin/env python3
"""Builds the Tech Savvy AI Car Advisor website pages into the website folder.

Run from the project folder:  python tools/build_site.py website
Edit APP_URL and EMAIL below, or the page text, then run it again.
If the app address changes, also update APP_URL in website/site.js.
styles.css and site.js are edited directly (they are not generated).
"""
import re
import sys
from html import escape as html_escape
from pathlib import Path

OUT = Path(sys.argv[1])
APP_URL = "https://dwnvkwxtlpw5gcbwgece2a.streamlit.app"
EMAIL = "prakash.techsavvyindia@gmail.com"

# ---------------------------------------------------------------- icons
ICONS = {
    "car": '<path d="M5 16H3.8A.8.8 0 0 1 3 15.2v-2.7c0-.5.3-1 .8-1.2l1.7-2.7a2.4 2.4 0 0 1 2.1-1.3h8.2c.8 0 1.5.3 2 .9L20 11l.8.2c.5.2.8.7.8 1.2v2.8c0 .5-.4.8-.8.8H19"/><circle cx="7.5" cy="16" r="2"/><circle cx="16.5" cy="16" r="2"/><path d="M9.5 16h5"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "check": '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
    "link": '<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1"/><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/>',
    "spark": '<path d="M12 3l1.9 5.1L19 10l-5.1 1.9L12 17l-1.9-5.1L5 10l5.1-1.9z"/><path d="M18.5 15.5l.7 1.8 1.8.7-1.8.7-.7 1.8-.7-1.8-1.8-.7 1.8-.7z"/>',
    "rupee": '<path d="M7 5h10M7 9.5h10"/><path d="M8 5c4.2 0 6 1.7 6 4.2s-1.8 4.3-6 4.3h-.2l6.2 6.5"/>',
    "gauge": '<path d="M4.5 17a8 8 0 1 1 15 0"/><path d="M12 14l3.6-4.6"/><circle cx="12" cy="14" r="1.3"/>',
    "scale": '<path d="M12 4v16M7 20h10M12 6.5L6 8M12 6.5L18 8"/><path d="M6 8l-3 6a3.5 3.5 0 0 0 6 0L6 8zM18 8l-3 6a3.5 3.5 0 0 0 6 0l-3-6z"/>',
    "camera": '<rect x="3" y="7" width="18" height="13" rx="2.5"/><path d="M8 7l1.5-2.5h5L16 7"/><circle cx="12" cy="13.5" r="3.5"/>',
    "sliders": '<path d="M4 7h10M18 7h2M4 17h2M10 17h10"/><circle cx="16" cy="7" r="2"/><circle cx="8" cy="17" r="2"/>',
    "table": '<rect x="3.5" y="4.5" width="17" height="15" rx="2"/><path d="M3.5 10h17M10 10v9.5"/>',
    "shield": '<path d="M12 3l7 3v5.5c0 4.2-2.9 7.6-7 9.5-4.1-1.9-7-5.3-7-9.5V6l7-3z"/><path d="M9 12l2.2 2.2L15.5 10"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="M3.5 7.5l8.5 6 8.5-6"/>',
    "chat": '<path d="M4 6.5A2.5 2.5 0 0 1 6.5 4h11A2.5 2.5 0 0 1 20 6.5v7a2.5 2.5 0 0 1-2.5 2.5H11l-4.5 4v-4H6.5A2.5 2.5 0 0 1 4 13.5v-7z"/>',
    "alert": '<path d="M12 4l9 16H3L12 4z"/><path d="M12 10v4M12 17.3v.1"/>',
    "external": '<path d="M14 4h6v6M20 4l-8.5 8.5"/><path d="M18 14v4a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h4"/>',
    "lock": '<rect x="5" y="10.5" width="14" height="9.5" rx="2.5"/><path d="M8.5 10.5V8a3.5 3.5 0 0 1 7 0v2.5"/>',
    "pin": '<path d="M12 21s6.5-5.6 6.5-11a6.5 6.5 0 1 0-13 0c0 5.4 6.5 11 6.5 11z"/><circle cx="12" cy="10" r="2.3"/>',
    "search": '<circle cx="11" cy="11" r="6.5"/><path d="M16 16l4.5 4.5"/>',
}


def icon(name, size=22):
    return (
        f'<svg class="ico" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" '
        f'stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" '
        f'aria-hidden="true" focusable="false">{ICONS[name]}</svg>'
    )


def fill_icons(html):
    return re.sub(r"@I:(\w+)(?::(\d+))?@", lambda m: icon(m.group(1), int(m.group(2) or 22)), html)


# ---------------------------------------------------------------- shared chrome
NAV = [
    ("index.html", "Home", "home"),
    ("how-it-works.html", "How it works", "how"),
    ("about.html", "About", "about"),
    ("contact.html", "Contact", "contact"),
]

BRAND = (
    '<a class="brand" href="index.html" aria-label="Tech Savvy AI Car Advisor, home">'
    '<span class="brand-mark" aria-hidden="true">@I:car:24@</span>'
    '<span>Tech Savvy<small>AI Car Advisor</small></span></a>'
)

HEAD_SCRIPT = (
    "<script>(function(){var d=document.documentElement;"
    "if('IntersectionObserver' in window&&!window.matchMedia('(prefers-reduced-motion: reduce)').matches){"
    "d.classList.add('reveal-ready');"
    "setTimeout(function(){if(!window.__tsReady)d.classList.remove('reveal-ready')},3500)}})();</script>"
)


def header(active):
    parts = []
    for href, label, key in NAV:
        current = ' aria-current="page"' if key == active else ""
        parts.append(f'<a href="{href}"{current}>{label}</a>')
    links = "".join(parts)
    cta_current = ' aria-current="page"' if active == "advisor" else ""
    return f"""<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap nav">
    {BRAND}
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="nav-links" aria-label="Open menu"><span></span><span></span><span></span></button>
    <nav id="nav-links" class="nav-links" aria-label="Main">
      {links}
      <a class="btn btn-primary nav-cta" href="advisor.html"{cta_current}>Open the advisor</a>
    </nav>
  </div>
</header>"""


FOOTER = f"""<footer class="site-footer">
  <div class="wrap">
    <div class="footer-grid">
      <div class="footer-brand">
        {BRAND}
        <p>Smart, sourced car advice for buyers in India. Researched by AI, checked by you.</p>
      </div>
      <div>
        <h4>Explore</h4>
        <ul>
          <li><a href="index.html">Home</a></li>
          <li><a href="how-it-works.html">How it works</a></li>
          <li><a href="advisor.html">The advisor</a></li>
          <li><a href="about.html">About</a></li>
        </ul>
      </div>
      <div>
        <h4>Legal</h4>
        <ul>
          <li><a href="privacy.html">Privacy notice</a></li>
          <li><a href="terms.html">Terms of use</a></li>
        </ul>
      </div>
      <div>
        <h4>Contact</h4>
        <ul>
          <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
          <li><a href="contact.html">Send a message</a></li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <span>&copy; <span data-year>2026</span> Tech Savvy. All rights reserved.</span>
      <span>Recommendations are AI-generated guidance. Confirm prices and details with a dealer before buying.</span>
    </div>
  </div>
</footer>"""


def page(filename, title, desc, active, body, robots=None, extra_head=""):
    robots_tag = f'<meta name="robots" content="{robots}">\n' if robots else ""
    html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#070d1a">
{robots_tag}<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:site_name" content="Tech Savvy AI Car Advisor">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="styles.css">
{HEAD_SCRIPT}
{extra_head}
</head>
<body>
{header(active)}
<main id="main">
{body}
</main>
{FOOTER}
<script src="site.js" defer></script>
</body>
</html>
"""
    (OUT / filename).write_text(fill_icons(html), encoding="utf-8", newline="\n")
    print("wrote", filename)


def esc(text):
    return html_escape(text, quote=True)


def chips(key, values, mode, selected):
    out = []
    for v in values:
        pressed = "true" if (v in selected if isinstance(selected, list) else v == selected) else "false"
        out.append(
            f'<button type="button" class="chip" data-key="{key}" data-value="{esc(v)}" data-mode="{mode}" aria-pressed="{pressed}">{esc(v)}</button>'
        )
    return "\n          ".join(out)


CAR_TYPES = ["Any", "Hatchback", "Sedan", "Compact SUV", "Mid-size SUV", "MPV / 7-Seater", "Electric Vehicle"]
FUELS = ["Petrol", "Diesel", "CNG", "Hybrid", "Electric"]
TRANS = ["Manual", "Automatic", "AMT", "CVT", "DCT"]
MILEAGES = ["Any", "12+ km/l", "15+ km/l", "18+ km/l", "20+ km/l", "25+ km/l"]
USAGES = ["City commute", "Highway / long distance", "Family trips", "Mixed city & highway", "Business / commercial", "Off-road"]
PRIORITIES = ["Balanced", "Best mileage", "Safety", "Comfort", "Performance", "Low maintenance", "Resale value", "Features & technology"]

CTA_BAND = """<section class="section tight">
  <div class="wrap">
    <div class="cta rv">
      <h2>Ready to find your car?</h2>
      <p>Tell the advisor what you need and get three researched picks, with prices and sources.</p>
      <div class="hero-actions">
        <a class="btn btn-primary btn-lg" href="advisor.html">Open the advisor @I:arrow:20@</a>
        <a class="btn btn-dark btn-lg" href="contact.html">Ask a question</a>
      </div>
    </div>
  </div>
</section>"""

# ================================================================ HOME
usage_options = "\n            ".join(
    f'<option value="{esc(u)}"{" selected" if u == "Family trips" else ""}>{esc(u)}</option>' for u in USAGES
)

HOME = f"""
<section class="hero">
  <div class="wrap hero-grid">
    <div>
      <span class="pill"><span class="dot"></span>AI car research &middot; Built for India</span>
      <h1>Find the car that <span class="grad">fits your life.</span></h1>
      <p class="lead">Tell us your budget, how you drive and what matters most. Our AI advisor researches current prices, specifications and reviews, then recommends three cars, with the trade-offs and sources to back them up.</p>
      <div class="hero-actions">
        <a class="btn btn-primary btn-lg" href="advisor.html">Start your search @I:arrow:20@</a>
        <a class="btn btn-dark btn-lg" href="how-it-works.html">See how it works</a>
      </div>
      <ul class="trust">
        <li>@I:check:18@ No sign-up needed</li>
        <li>@I:check:18@ Sources linked for every pick</li>
        <li>@I:check:18@ Ex-showroom and on-road prices</li>
      </ul>
    </div>

    <div class="mock-wrap" aria-hidden="true">
      <div class="float-badge a">@I:link:18@ Sources on every pick</div>
      <div class="mock">
        <div class="mock-bar"><i></i><i></i><i></i><span>Tech Savvy AI Car Advisor</span></div>
        <div class="mock-body">
          <div class="mock-label">Your brief</div>
          <div class="mock-chips"><span>Compact SUV</span><span>Up to &#8377;15 lakh</span><span>Petrol</span><span>Automatic</span><span>City commute</span></div>
          <div class="mock-flow">@I:spark:16@ The advisor researches</div>
          <div class="mock-label">Your shortlist</div>
          <div class="mock-cards">
            <div class="mini top"><div class="mini-img">@I:car:28@</div><div><b>Pick 1</b><div class="tags"><i>Petrol</i><i>Auto</i></div><div class="bar m"></div><div class="bar s"></div></div></div>
            <div class="mini"><div class="mini-img">@I:car:28@</div><div><b>Pick 2</b><div class="tags"><i>Petrol</i><i>Auto</i></div><div class="bar l"></div><div class="bar m"></div></div></div>
            <div class="mini"><div class="mini-img">@I:car:28@</div><div><b>Pick 3</b><div class="tags"><i>Petrol</i><i>Auto</i></div><div class="bar m"></div><div class="bar s"></div></div></div>
          </div>
        </div>
      </div>
      <div class="float-badge b">@I:rupee:18@ Ex-showroom + on-road</div>
    </div>
  </div>
</section>

<section class="strip">
  <div class="wrap strip-grid">
    <div class="strip-item"><b>3</b><span>researched picks per search</span></div>
    <div class="strip-item"><b>2 prices</b><span>ex-showroom and on-road, side by side</span></div>
    <div class="strip-item"><b>Sources</b><span>linked for every recommendation</span></div>
    <div class="strip-item"><b>0</b><span>accounts or sign-ups needed</span></div>
  </div>
</section>

<section class="section" id="try">
  <div class="wrap">
    <div class="section-head rv">
      <span class="eyebrow">Try it now</span>
      <h2>Build your brief in seconds</h2>
      <p class="lead">Pick what matters to you and we will open the advisor with your answers already filled in. You can change anything before you search.</p>
    </div>

    <div class="builder rv" id="builder">
      <div class="builder-controls">
        <div class="field">
          <span class="label">Car type</span>
          <div class="chips" role="group" aria-label="Car type">
          {chips("car_type", CAR_TYPES, "single", "Compact SUV")}
          </div>
        </div>

        <div class="field">
          <div class="budget-row"><span class="label">Budget (on-road)</span><span class="budget-val" id="budget-val">&#8377;15 lakh</span></div>
          <input type="range" id="budget" min="3" max="60" step="0.5" value="15" aria-label="Maximum budget in lakh rupees">
          <div class="range-scale"><span>&#8377;3 lakh</span><span>&#8377;60 lakh+</span></div>
        </div>

        <div class="field">
          <span class="label">Fuel</span>
          <div class="chips" role="group" aria-label="Fuel type">
          {chips("fuel", FUELS, "multi", ["Petrol"])}
          </div>
        </div>

        <div class="field">
          <span class="label">Transmission</span>
          <div class="chips" role="group" aria-label="Transmission">
          {chips("transmission", TRANS, "multi", ["Automatic"])}
          </div>
        </div>

        <div class="field">
          <span class="label">Minimum mileage</span>
          <div class="chips" role="group" aria-label="Minimum mileage">
          {chips("mileage", MILEAGES, "single", "15+ km/l")}
          </div>
        </div>

        <div class="field">
          <label for="usage">Main usage</label>
          <select id="usage">
            {usage_options}
          </select>
        </div>
      </div>

      <aside class="builder-preview" aria-live="polite">
        <span class="tag">Your brief</span>
        <p class="brief-text" id="brief-text"></p>
        <ul class="brief-list">
          <li><span>Car type</span><span id="row-car"></span></li>
          <li><span>Budget</span><span id="row-budget"></span></li>
          <li><span>Fuel</span><span id="row-fuel"></span></li>
          <li><span>Transmission</span><span id="row-trans"></span></li>
          <li><span>Mileage</span><span id="row-mileage"></span></li>
          <li><span>Usage</span><span id="row-usage"></span></li>
        </ul>
        <p class="tip">You can still set your city, top priority and any extra notes in the advisor.</p>
        <a class="btn btn-primary btn-lg" id="brief-go" href="advisor.html">Open in the advisor @I:arrow:20@</a>
        <p class="fine">Opens the advisor with these answers filled in.</p>
      </aside>
    </div>
  </div>
</section>

<section class="section alt" id="how">
  <div class="wrap">
    <div class="section-head rv">
      <span class="eyebrow">How it works</span>
      <h2>From a few answers to a clear shortlist</h2>
      <p class="lead">No spreadsheets and no jumping between ten websites. Describe what you need and the advisor does the legwork.</p>
    </div>
    <div class="grid c3">
      <div class="card step hover-lift rv">
        <div class="num">01</div>
        <h3>Tell us what you need</h3>
        <p>Car type, budget, fuel, gearbox, mileage and how you will use the car. Defaults are fine if you are unsure.</p>
      </div>
      <div class="card step hover-lift rv d1">
        <div class="num">02</div>
        <h3>The advisor researches</h3>
        <p>It searches the web for current prices, specifications and reviews for cars that match your brief.</p>
      </div>
      <div class="card step hover-lift rv d2">
        <div class="num">03</div>
        <h3>Compare three picks</h3>
        <p>Get three recommendations with ex-showroom and on-road prices, mileage, pros and cons, and links to the sources.</p>
      </div>
    </div>
    <a class="link-arrow rv" href="how-it-works.html">Read the full walkthrough @I:arrow:18@</a>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head center rv">
      <span class="eyebrow">What you get</span>
      <h2>Everything you need to shortlist with confidence</h2>
    </div>
    <div class="grid c3">
      <div class="card hover-lift rv"><div class="icon-tile">@I:rupee:26@</div><h3>Ex-showroom and on-road prices</h3><p>Both prices side by side, so there are fewer surprises at the dealership. On-road prices are estimated for your city.</p></div>
      <div class="card hover-lift rv d1"><div class="icon-tile">@I:gauge:26@</div><h3>Mileage and fuel comparison</h3><p>See the mileage, fuel type and transmission for each pick, plus a side-by-side comparison table.</p></div>
      <div class="card hover-lift rv d2"><div class="icon-tile">@I:scale:26@</div><h3>Honest pros and cons</h3><p>Plain-language advantages and drawbacks for every recommendation, and who each car is best for.</p></div>
      <div class="card hover-lift rv"><div class="icon-tile">@I:link:26@</div><h3>Sources you can check</h3><p>Every pick links to the web sources it relied on, so you can read the details for yourself.</p></div>
      <div class="card hover-lift rv d1"><div class="icon-tile">@I:camera:26@</div><h3>Photos of each car</h3><p>See what you are looking at, with photos of each recommended car where they are available.</p></div>
      <div class="card hover-lift rv d2"><div class="icon-tile">@I:sliders:26@</div><h3>Built around how you drive</h3><p>City commute, highway runs or family trips. Pick a top priority, from mileage and safety to comfort and resale value.</p></div>
    </div>
  </div>
</section>

<section class="section alt">
  <div class="wrap split">
    <div class="rv">
      <span class="eyebrow">Honest by design</span>
      <h2>Advice you can check, not a black box.</h2>
      <p class="lead">AI can be wrong and prices change, so the advisor is built to show its work.</p>
      <ul class="checks">
        <li><span class="tick">@I:check:16@</span>It is instructed never to invent prices or specifications.</li>
        <li><span class="tick">@I:check:16@</span>Every recommendation links to the sources behind it.</li>
        <li><span class="tick">@I:check:16@</span>It tells you what it could not verify.</li>
        <li><span class="tick">@I:check:16@</span>It reminds you to confirm with a dealer before you buy.</li>
      </ul>
    </div>
    <div class="note-card rv d1" aria-hidden="true">
      <div class="label"><span>Sample layout</span><span class="badge">Example</span></div>
      <div class="sample-row"><div class="thumb">@I:car:26@</div><div class="lines"><i></i><i></i></div><div class="price"></div></div>
      <div class="sample-row"><div class="thumb">@I:car:26@</div><div class="lines"><i></i><i></i></div><div class="price"></div></div>
      <div class="sample-row"><div class="thumb">@I:car:26@</div><div class="lines"><i></i><i></i></div><div class="price"></div></div>
      <div class="callout">@I:alert:20@<span><b>Verification note.</b> If a price or specification could not be confirmed, the advisor says so here.</span></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head center rv">
      <span class="eyebrow">Questions</span>
      <h2>Frequently asked questions</h2>
    </div>
    <div class="faq rv">
      <details><summary>Do I need to sign up?</summary><p>No. You can use the advisor without creating an account or giving your name or email.</p></details>
      <details><summary>How accurate are the recommendations?</summary><p>They are AI-generated from public web sources. Prices and specifications can be out of date or wrong, so treat the results as a starting point and confirm details with the manufacturer or an authorised dealer.</p></details>
      <details><summary>How many searches can I run?</summary><p>Each visit allows up to 5 searches, which keeps the service sustainable for everyone. An identical search reuses its answer for up to an hour.</p></details>
      <details><summary>Does it sell cars?</summary><p>No. The advisor only suggests cars and links to its sources. Every buying decision is yours.</p></details>
      <details><summary>What happens to what I type?</summary><p>Your search details are sent to AI and web-search providers (Google Gemini and Tavily) to produce your results. We do not ask for your name or email to search. Read the <a href="privacy.html">privacy notice</a> for the details.</p></details>
      <details><summary>Which cities does it cover?</summary><p>It is built for the Indian market. Enter your city and the advisor looks for on-road price estimates there.</p></details>
    </div>
  </div>
</section>

{CTA_BAND}
"""

page(
    "index.html",
    "Tech Savvy AI Car Advisor | Find the car that fits your life",
    "Tell us your budget and how you drive. Our AI advisor researches current prices, specifications and reviews in India and recommends three cars, with sources.",
    "home",
    HOME,
)

# ================================================================ HOW IT WORKS
def opt_card(title, values):
    chips_html = "".join("<span>" + re.sub(r"&(?!#)", "&amp;", v) + "</span>" for v in values)
    return f'<div class="opt-card rv"><h3>{title}</h3><div class="chips">{chips_html}</div></div>'


HOW = f"""
<section class="hero page-hero">
  <div class="wrap">
    <span class="pill"><span class="dot"></span>How it works</span>
    <h1>From a few answers to <span class="grad">a clear shortlist.</span></h1>
    <p class="lead">Here is what happens between your brief and your recommendations, and what you can tell the advisor.</p>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="timeline">
      <div class="t-step rv">
        <div class="t-num">1</div>
        <div>
          <h3>Describe your brief</h3>
          <p>You answer a short form in four parts. Defaults are fine if you are unsure about anything.</p>
          <ul>
            <li>@I:check:18@ Vehicle and budget</li>
            <li>@I:check:18@ Engine and performance</li>
            <li>@I:check:18@ How you will use the car</li>
            <li>@I:check:18@ Anything else, in your own words</li>
          </ul>
        </div>
      </div>
      <div class="t-step rv">
        <div class="t-num">2</div>
        <div>
          <h3>The advisor researches</h3>
          <p>The AI searches the web for current prices, specifications and reviews, and compares cars that match your brief. A search can take a minute while it works.</p>
        </div>
      </div>
      <div class="t-step rv">
        <div class="t-num">3</div>
        <div>
          <h3>You get three picks</h3>
          <p>You receive a short summary and three recommended cars, each with prices, mileage, pros, cons and sources, followed by a side-by-side comparison table.</p>
        </div>
      </div>
      <div class="t-step rv">
        <div class="t-num">4</div>
        <div>
          <h3>You check and decide</h3>
          <p>Use the shortlist to plan test drives, and confirm prices, specifications and availability with a dealer before you buy. The final decision is always yours.</p>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section alt">
  <div class="wrap">
    <div class="section-head rv">
      <span class="eyebrow">What you can tell us</span>
      <h2>Shape the search around you</h2>
      <p class="lead">These are the options the advisor understands today.</p>
    </div>
    <div class="grid c3">
      {opt_card("Car type", ["Hatchback", "Sedan", "SUV", "Compact SUV", "Mid-size SUV", "Full-size SUV", "MPV / 7-Seater", "Electric Vehicle"])}
      {opt_card("Budget (on-road)", ["&#8377;3 lakh to &#8377;200 lakh", "New, used or both"])}
      {opt_card("Fuel", FUELS)}
      {opt_card("Transmission", TRANS)}
      {opt_card("Minimum mileage", MILEAGES[1:])}
      {opt_card("Main usage", USAGES)}
      {opt_card("Top priority", PRIORITIES)}
      {opt_card("Your city", ["For on-road price estimates"])}
      {opt_card("Anything else", ["7 seats", "Sunroof", "Ground clearance", "Low service cost"])}
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap split">
    <div class="rv">
      <div class="result-card" aria-hidden="true">
        <div class="result-img">@I:car:64@</div>
        <div class="result-body">
          <div class="tags"><span>Fuel type</span><span>Transmission</span></div>
          <div class="kv">
            <span>Ex-showroom</span><i></i>
            <span>Estimated on-road</span><i></i>
            <span>Mileage</span><i></i>
            <span>Best for</span><i></i>
          </div>
          <div class="expanders">
            <div>Pros @I:check:16@</div>
            <div>Cons @I:alert:16@</div>
            <div>Sources @I:link:16@</div>
          </div>
        </div>
      </div>
    </div>
    <div class="rv d1">
      <span class="eyebrow">What you get back</span>
      <h2>Three picks, explained</h2>
      <p class="lead">Each recommendation is laid out the same way, so comparing is easy.</p>
      <ul class="annot" style="margin-top:30px">
        <li><span class="n">1</span><div><b>Prices that are clearly labelled</b><span>Ex-showroom and estimated on-road prices are shown separately.</span></div></li>
        <li><span class="n">2</span><div><b>The facts that matter</b><span>Mileage, fuel type, transmission and who the car is best for.</span></div></li>
        <li><span class="n">3</span><div><b>Pros, cons and sources</b><span>Open each list to see the trade-offs and the links the advisor used.</span></div></li>
        <li><span class="n">4</span><div><b>A verification note</b><span>If something could not be confirmed, the advisor tells you what and why.</span></div></li>
      </ul>
    </div>
  </div>
</section>

<section class="section alt">
  <div class="wrap">
    <div class="section-head center rv">
      <span class="eyebrow">Good to know</span>
      <h2>A few things to keep in mind</h2>
    </div>
    <div class="grid c3">
      <div class="card hover-lift rv"><div class="icon-tile">@I:search:26@</div><h3>Search limits</h3><p>Each visit allows up to 5 searches. An identical search reuses its answer for up to an hour.</p></div>
      <div class="card hover-lift rv d1"><div class="icon-tile">@I:rupee:26@</div><h3>Prices are estimates</h3><p>Prices vary by city, dealer and time. Always confirm with a dealer before you buy.</p></div>
      <div class="card hover-lift rv d2"><div class="icon-tile">@I:lock:26@</div><h3>Your privacy</h3><p>No account is needed. Read the <a href="privacy.html">privacy notice</a> to see how your search details are handled.</p></div>
    </div>
  </div>
</section>

{CTA_BAND}
"""

page(
    "how-it-works.html",
    "How it works | Tech Savvy AI Car Advisor",
    "See how the Tech Savvy AI Car Advisor turns your brief into three researched car recommendations, and what you can tell it.",
    "how",
    HOW,
)

# ================================================================ ABOUT
ABOUT = f"""
<section class="hero page-hero">
  <div class="wrap">
    <span class="pill"><span class="dot"></span>About</span>
    <h1>Smart car advice, <span class="grad">built around you.</span></h1>
    <p class="lead">Tech Savvy AI Car Advisor helps car buyers in India turn a long list of options into a short, well-researched shortlist.</p>
  </div>
</section>

<section class="section">
  <div class="wrap split">
    <div class="rv">
      <span class="eyebrow">What we are building</span>
      <h2>Less searching. More confidence.</h2>
    </div>
    <div class="rv d1">
      <p class="lead" style="margin-top:0">Choosing a car means juggling prices, running costs, features and reviews across many websites. The advisor does the legwork: it researches current information for your brief, compares the options and shows its sources.</p>
      <p class="lead">That way you can spend your time on what matters, such as test drives and the final decision.</p>
    </div>
  </div>
</section>

<section class="section alt">
  <div class="wrap">
    <div class="section-head center rv">
      <span class="eyebrow">Our principles</span>
      <h2>Independent, sourced and straight with you</h2>
    </div>
    <div class="grid c3">
      <div class="card hover-lift rv"><div class="icon-tile">@I:scale:26@</div><h3>Independent</h3><p>Recommendations come from your brief and public sources, not from paid placements.</p></div>
      <div class="card hover-lift rv d1"><div class="icon-tile">@I:link:26@</div><h3>Sourced</h3><p>Every pick links to the pages it relied on, so you can verify the details yourself.</p></div>
      <div class="card hover-lift rv d2"><div class="icon-tile">@I:shield:26@</div><h3>Honest about limits</h3><p>AI can be wrong and prices change. The advisor flags what it could not verify, and we remind you to confirm with a dealer.</p></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap split">
    <div class="rv">
      <span class="eyebrow">Under the hood</span>
      <h2>How it is built</h2>
      <p class="lead">The advisor uses Google&rsquo;s Gemini AI model to write recommendations and Tavily to search the web for current prices, specifications and photos. It runs on Streamlit, and this website is hosted on Netlify.</p>
      <p class="lead">You can read exactly what happens to your search details in the <a href="privacy.html">privacy notice</a>.</p>
    </div>
    <div class="rv d1">
      <div class="info-card" style="margin-bottom:18px">
        <div class="icon-tile">@I:spark:26@</div>
        <div><h3>AI that does the research</h3><p>It reads current web sources and compares cars that fit your brief.</p></div>
      </div>
      <div class="info-card" style="margin-bottom:18px">
        <div class="icon-tile">@I:search:26@</div>
        <div><h3>Live web search</h3><p>Prices and specifications come from the web, not from a fixed list.</p></div>
      </div>
      <div class="info-card">
        <div class="icon-tile">@I:lock:26@</div>
        <div><h3>No account needed</h3><p>You do not have to give your name or email to search.</p></div>
      </div>
    </div>
  </div>
</section>

<section class="section tight">
  <div class="wrap">
    <div class="cta rv">
      <h2>Questions or ideas?</h2>
      <p>We would love to hear from you. Send a message and we will reply by email.</p>
      <div class="hero-actions">
        <a class="btn btn-primary btn-lg" href="contact.html">Get in touch @I:arrow:20@</a>
        <a class="btn btn-dark btn-lg" href="advisor.html">Try the advisor</a>
      </div>
    </div>
  </div>
</section>
"""

page(
    "about.html",
    "About | Tech Savvy AI Car Advisor",
    "About Tech Savvy AI Car Advisor: independent, sourced car research for buyers in India.",
    "about",
    ABOUT,
)

# ================================================================ CONTACT
CONTACT = f"""
<section class="hero page-hero">
  <div class="wrap">
    <span class="pill"><span class="dot"></span>Contact</span>
    <h1>Let&rsquo;s <span class="grad">talk.</span></h1>
    <p class="lead">Questions, feedback or a problem with the advisor? Send us a message and we will reply by email.</p>
  </div>
</section>

<section class="section">
  <div class="wrap split" style="align-items:start">
    <div class="stack rv">
      <div class="info-card">
        <div class="icon-tile">@I:mail:26@</div>
        <div><h3>Email</h3><p><a href="mailto:{EMAIL}">{EMAIL}</a></p></div>
      </div>
      <div class="info-card">
        <div class="icon-tile">@I:alert:26@</div>
        <div><h3>Reporting a problem?</h3><p>Tell us what you searched for and what went wrong. Please do not include personal or sensitive details.</p></div>
      </div>
      <div class="info-card">
        <div class="icon-tile">@I:chat:26@</div>
        <div><h3>Feedback and ideas</h3><p>Tell us what would make the advisor more useful for you.</p></div>
      </div>
    </div>

    <div class="form-card rv d1">
      <form name="contact" method="POST" action="thank-you.html" data-netlify="true" netlify-honeypot="bot-field">
        <input type="hidden" name="form-name" value="contact">
        <p class="hp"><label>Leave this empty: <input name="bot-field" tabindex="-1" autocomplete="off"></label></p>
        <label>Your name
          <input type="text" name="name" required autocomplete="name">
        </label>
        <label>Email address
          <input type="email" name="email" required autocomplete="email">
        </label>
        <label>Topic
          <select name="topic">
            <option>General question</option>
            <option>Feedback on the advisor</option>
            <option>Report a problem</option>
            <option>Partnership</option>
          </select>
        </label>
        <label>Message
          <textarea name="message" required></textarea>
        </label>
        <div><button class="btn btn-primary btn-lg" type="submit">Send message @I:arrow:20@</button></div>
      </form>
    </div>
  </div>
</section>
"""

page(
    "contact.html",
    "Contact | Tech Savvy AI Car Advisor",
    "Contact the Tech Savvy AI Car Advisor team with questions, feedback or problems.",
    "contact",
    CONTACT,
)

# ================================================================ THANK YOU
THANKS = """
<section class="section center-page">
  <div class="wrap">
    <div class="icon-tile" style="margin:0 auto 22px;width:68px;height:68px;border-radius:20px">@I:check:34@</div>
    <h1 class="h2" style="font-size:clamp(32px,4vw,48px);font-weight:800">Thank you, message sent.</h1>
    <p class="lead" style="max-width:520px;margin:16px auto 0">We have received your message and will reply by email.</p>
    <div class="hero-actions" style="justify-content:center">
      <a class="btn btn-primary btn-lg" href="index.html">Back to home</a>
      <a class="btn btn-light btn-lg" href="advisor.html">Try the advisor</a>
    </div>
  </div>
</section>
"""
page("thank-you.html", "Thank you | Tech Savvy AI Car Advisor", "Your message has been sent.", "contact", THANKS, robots="noindex")

# ================================================================ 404
NOT_FOUND = """
<section class="section center-page">
  <div class="wrap">
    <div class="big-code grad">404</div>
    <h1 class="h2" style="font-size:clamp(28px,3.6vw,40px);font-weight:800;margin-top:6px">This page took a wrong turn.</h1>
    <p class="lead" style="max-width:480px;margin:14px auto 0">The page you are looking for does not exist or has moved.</p>
    <div class="hero-actions" style="justify-content:center">
      <a class="btn btn-primary btn-lg" href="index.html">Back to home</a>
      <a class="btn btn-light btn-lg" href="advisor.html">Open the advisor</a>
    </div>
  </div>
</section>
"""
page("404.html", "Page not found | Tech Savvy AI Car Advisor", "Page not found.", "", NOT_FOUND, robots="noindex")

# ================================================================ ADVISOR
ADVISOR = f"""
<section class="advisor-top">
  <div class="wrap">
    <div>
      <h1>Your AI car advisor</h1>
      <p>Answer a few questions to get three researched recommendations. A search can take a minute.</p>
    </div>
    <a class="btn btn-dark" data-open-app href="{APP_URL}/" target="_blank" rel="noopener">Open in a new tab @I:external:18@</a>
  </div>
</section>

<section class="frame-shell">
  <div class="frame-wrap" id="frame-wrap">
    <div class="frame-loading" id="frame-loading">
      <div><div class="spinner"></div><b>Starting the advisor&hellip;</b>If it has been idle, it can take up to a minute to wake up.</div>
    </div>
    <iframe id="advisor-frame" title="Tech Savvy AI Car Advisor" allow="clipboard-write" referrerpolicy="strict-origin-when-cross-origin"></iframe>
  </div>
  <div class="wrap">
    <p class="frame-help">Having trouble? <a data-open-app href="{APP_URL}/" target="_blank" rel="noopener">Open the advisor in a new tab</a>. Prices are estimates, so confirm details with a dealer before you buy.</p>
    <noscript><p class="frame-help">Please turn on JavaScript, or <a href="{APP_URL}/" target="_blank" rel="noopener">open the advisor in a new tab</a>.</p></noscript>
  </div>
</section>
"""
page(
    "advisor.html",
    "The advisor | Tech Savvy AI Car Advisor",
    "Use the Tech Savvy AI Car Advisor: describe your needs and get three researched car recommendations for India.",
    "advisor",
    ADVISOR,
)

# ================================================================ PRIVACY
PRIVACY = f"""
<section class="hero page-hero">
  <div class="wrap">
    <span class="pill"><span class="dot"></span>Legal</span>
    <h1>Privacy notice</h1>
    <p class="lead">How Tech Savvy AI Car Advisor handles the information you enter.</p>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="prose">
      <p class="updated">Last updated: 7 December 2026</p>

      <p>Tech Savvy AI Car Advisor (&ldquo;we&rdquo;, &ldquo;the service&rdquo;) helps you compare cars. This notice explains what information the service handles and why.</p>

      <h2>1. What you enter</h2>
      <p>When you run a search, the service uses the details you choose or type: car type, budget range, fuel types, transmission, minimum mileage, main usage, city, and any notes you add.</p>
      <p>We do not ask for your name, email address, phone number or any account details to use the search.</p>

      <h2>2. How it is used</h2>
      <p>Your search details are sent to third-party AI and search providers so that we can produce car recommendations and photos. These providers are:</p>
      <ul>
        <li>Google, for the Gemini AI model that writes the recommendations.</li>
        <li>Tavily, for the web search that finds current prices, specifications and photos.</li>
      </ul>
      <p>Those providers process requests under their own privacy policies. Please do not enter personal, financial or sensitive information in the notes field.</p>

      <h2>3. Temporary storage</h2>
      <p>To save time and cost, the service may keep the answer to an identical search for up to one hour, and car photo results for up to one day. This storage is temporary and is not linked to your identity.</p>

      <h2>4. Contact messages</h2>
      <p>If you send us a message through the contact form, we receive your name, email address, the topic you choose and your message. We use them only to reply to you. The form is processed by our website host, Netlify. Please do not include sensitive information in your message.</p>

      <h2>5. Server logs and cookies</h2>
      <p>The hosting platforms that run the website and the advisor (currently Netlify for the website and Streamlit Community Cloud for the advisor) may keep standard server logs, such as the time of a visit, the browser type and the IP address, to operate and protect the service. When you use the advisor on this website, it is loaded from Streamlit&rsquo;s servers inside the page, so Streamlit receives the same technical information as it would if you opened the advisor directly. The service does not use advertising or tracking cookies. It uses only the cookies needed to run the page securely.</p>

      <h2>6. Your choices</h2>
      <p>You can use the site without creating an account. You can close the page at any time, which ends your session. If you have questions about your information, contact us using the details below.</p>

      <h2>7. Changes to this notice</h2>
      <p>We may update this notice from time to time. The date at the top shows when it was last changed.</p>

      <div class="contact-box">
        <strong>Contact</strong>
        <p><a href="mailto:{EMAIL}">{EMAIL}</a></p>
      </div>
    </div>
  </div>
</section>
"""
page(
    "privacy.html",
    "Privacy notice | Tech Savvy AI Car Advisor",
    "How Tech Savvy AI Car Advisor handles the information you enter.",
    "",
    PRIVACY,
)

# ================================================================ TERMS
TERMS = f"""
<section class="hero page-hero">
  <div class="wrap">
    <span class="pill"><span class="dot"></span>Legal</span>
    <h1>Terms of use</h1>
    <p class="lead">The terms for using Tech Savvy AI Car Advisor.</p>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="prose">
      <p class="updated">Last updated: 7 December 2026</p>

      <p>By using Tech Savvy AI Car Advisor (&ldquo;the service&rdquo;), you agree to these terms. If you do not agree, please do not use the service.</p>

      <h2>1. What the service is</h2>
      <p>The service helps you research and compare cars using AI and public web sources. It gives general information to help you shortlist options. It is not financial, legal, insurance or professional advice.</p>

      <h2>2. Accuracy of information</h2>
      <p>Prices, specifications, mileage figures and photos come from web sources and AI-generated summaries. They can be out of date, incomplete or wrong. Prices shown are estimates. On-road prices depend on your city, dealer, taxes, insurance and offers.</p>
      <p>Always confirm details with the manufacturer or an authorised dealer before you buy, and check any source links yourself.</p>

      <h2>3. Your responsibility</h2>
      <p>Decisions about buying, financing or insuring a vehicle are yours. We are not responsible for losses that follow from relying on the information on this service, to the extent the law allows.</p>

      <h2>4. Acceptable use</h2>
      <ul>
        <li>Use the service for personal, lawful car research only.</li>
        <li>Do not try to disrupt, overload or misuse the service, or get around its usage limits.</li>
        <li>Do not enter personal or sensitive information in the search fields.</li>
      </ul>

      <h2>5. Availability and limits</h2>
      <p>The service may be limited, changed, paused or withdrawn at any time. Each visit has a set number of searches, and results for identical searches may be reused for a short time.</p>

      <h2>6. Third-party content</h2>
      <p>The service links to and summarises content from third-party websites. We do not control that content and are not responsible for it.</p>

      <h2>7. Intellectual property</h2>
      <p>The name, design and text of this website belong to its owner. Car photos and other third-party images belong to their respective owners and are shown for reference only.</p>

      <h2>8. Changes to these terms</h2>
      <p>We may update these terms from time to time. Continued use of the service after an update means you accept the updated terms.</p>

      <div class="contact-box">
        <strong>Contact and governing law</strong>
        <p>Contact: <a href="mailto:{EMAIL}">{EMAIL}</a>. Governing jurisdiction: India.</p>
      </div>
    </div>
  </div>
</section>
"""
page(
    "terms.html",
    "Terms of use | Tech Savvy AI Car Advisor",
    "Terms for using Tech Savvy AI Car Advisor.",
    "",
    TERMS,
)

# ================================================================ favicon
(OUT / "favicon.svg").write_text(
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">'
    '<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2563eb"/><stop offset="1" stop-color="#7c3aed"/></linearGradient></defs>'
    '<rect width="64" height="64" rx="16" fill="url(#g)"/>'
    '<g transform="translate(13 13) scale(1.6)" fill="none" stroke="#fff" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">'
    + ICONS["car"]
    + "</g></svg>\n",
    encoding="utf-8",
    newline="\n",
)
print("wrote favicon.svg")
