#!/usr/bin/env python3
"""Generates the Fair Cape Finance static pages into dist/."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import svgart
import articles as A
import re
from datetime import date

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'dist')

SAIL_PHOTO = "assets/catamaran-sailing.jpg"
SAIL_FILM = "https://videos.pexels.com/video-files/18883623/18883623-hd_1920_1080_50fps.mp4"
AERIAL_PHOTO = "assets/catamaran-aerial.jpg"
AERIAL_FILM = "https://videos.pexels.com/video-files/19714235/19714235-hd_1920_1080_30fps.mp4"
CAPE_PHOTO = "https://images.unsplash.com/photo-1580060839134-75a5edca2e99?auto=format&amp;fit=crop&amp;w=1800&amp;q=80"

# ---------------------------------------------------------------- icons
def icon(name, cls=""):
    paths = {
        "anchor": '<circle cx="24" cy="9" r="4"/><path d="M24 13v29M16 20h16M8 28c0 8 7 14 16 14s16-6 16-14M8 28l-3 3M8 28l4 1M40 28l3 3M40 28l-4 1"/>',
        "horizon": '<path d="M4 32h40M14 32a10 10 0 0 1 20 0M24 12v5M11 18l3 3M37 18l-3 3M6 39c4-2 8-2 12 0s8 2 12 0 8-2 12 0"/>',
        "tide": '<path d="M4 17c5-4 10-4 15 0s10 4 15 0 7-3 10-2M4 27c5-4 10-4 15 0s10 4 15 0 7-3 10-2M4 37c5-4 10-4 15 0s10 4 15 0 7-3 10-2"/>',
        "logbook": '<path d="M12 6h24a2 2 0 0 1 2 2v34H12a4 4 0 0 1-4-4V10a4 4 0 0 1 4-4zM8 38a4 4 0 0 1 4-4h26M16 14h14M16 20h14M16 26h8"/>',
        "sail": '<path d="M25 5v33M27 8l13 28H27zM23 12 11 36h12M6 41h36l-4 4H10z"/>',
        "compass": '<circle cx="24" cy="24" r="19"/><path d="m24 10 5 14-5 14-5-14z"/><path d="M24 3v4M24 41v4M3 24h4M41 24h4"/>',
        "lighthouse": '<path d="M19 44 21 18h6l2 26M18 18h12M20 18l1-6h6l1 6M24 6v6M8 9l8 4M40 9l-8 4M14 44h20M22 26h4M22 33h4"/>',
        "wheel": '<circle cx="24" cy="24" r="12"/><circle cx="24" cy="24" r="3"/><path d="M24 4v17M24 27v17M4 24h17M27 24h17M10 10l12 12M26 26l12 12M38 10 26 22M22 26 10 38"/>',
        "chat": '<path d="M8 10h32a3 3 0 0 1 3 3v18a3 3 0 0 1-3 3H22l-9 8v-8H8a3 3 0 0 1-3-3V13a3 3 0 0 1 3-3z"/><path d="M14 20h20M14 26h12"/>',
        "mail": '<rect x="5" y="10" width="38" height="28" rx="3"/><path d="m6 12 18 14 18-14"/>',
        "pin": '<path d="M24 44s14-13 14-24a14 14 0 0 0-28 0c0 11 14 24 14 24z"/><circle cx="24" cy="20" r="5"/>',
        "info": '<circle cx="24" cy="24" r="19"/><path d="M24 21v12M24 14v1"/>',
        "print": '<path d="M13 18V6h22v12M13 34H8a3 3 0 0 1-3-3V21a3 3 0 0 1 3-3h32a3 3 0 0 1 3 3v10a3 3 0 0 1-3 3h-5"/><path d="M13 28h22v14H13z"/>',
        "folder": '<path d="M5 12a3 3 0 0 1 3-3h10l4 5h18a3 3 0 0 1 3 3v19a3 3 0 0 1-3 3H8a3 3 0 0 1-3-3z"/>',
    }
    c = f' class="{cls}"' if cls else ""
    return f'<svg{c} viewBox="0 0 48 48" aria-hidden="true" focusable="false">{paths[name]}</svg>'

BOAT = ('<svg class="{cls}" viewBox="0 0 120 120" aria-hidden="true" focusable="false">'
        '<path d="M63 8v80h38z"/><path d="M58 22v66H24z"/><path class="hull" d="M12 94h96l-13 16H26z"/></svg>')

def wave_band(cls):
    p = "M0 35 Q 180 {a} 360 35 T 720 35 T 1080 35 T 1440 35 T 1800 35 T 2160 35 T 2520 35 T 2880 35 V70 H0 Z"
    layers = "".join(
        f'<svg viewBox="0 0 2880 70" preserveAspectRatio="none" focusable="false"><path d="{p.format(a=a)}"/></svg>'
        for a in (8, 18, 26))
    return f'<div class="wave-band {cls}" aria-hidden="true">{layers}</div>'

INTRO_WAVE = ('<svg viewBox="0 0 2880 40" preserveAspectRatio="none" focusable="false">'
              '<path d="M0 20 Q 180 0 360 20 T 720 20 T 1080 20 T 1440 20 T 1800 20 T 2160 20 T 2520 20 T 2880 20"/></svg>')

ARROW = ""

# ---------------------------------------------------------------- shared parts
NAV = [("index.html", "Home"), ("services.html", "Services"), ("about.html", "About"), ("articles.html", "Articles"), ("learn.html", "Learn"),
       ("documents.html", "Documents"), ("contact.html", "Contact")]

def head(title, desc, current, intro=False):
    html_attr = ' data-intro' if intro else ''
    nav = "\n".join(
        f'        <a href="{href}"{" aria-current=\"page\"" if href == current else ""}>{label}</a>'
        for href, label in NAV)
    return f'''<!doctype html>
<html lang="en-ZA"{html_attr}>
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <meta name="theme-color" content="#0f2c4a">
  <link rel="icon" href="assets/fair-cape-finance-logo.jpg">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <script>
    (function () {{
      var d = document.documentElement;
      d.classList.add('js');
      try {{
        if (!d.hasAttribute('data-intro') || sessionStorage.getItem('fcf-intro') || matchMedia('(prefers-reduced-motion: reduce)').matches) d.classList.add('no-intro');
      }} catch (e) {{ d.classList.add('no-intro'); }}
      setTimeout(function () {{ d.classList.add('hero-ready', 'intro-done'); }}, 6500);
    }})();
  </script>
  <link rel="stylesheet" href="style.css">
</head>
<body>
  {svgart.sprite()}
  <a class="skip-link" href="#main">Skip to main content</a>

  <header class="site-header">
    <div class="wrap header-inner">
      <a class="brand" href="index.html" aria-label="Fair Cape Finance home">
        <img src="assets/fair-cape-finance-logo.jpg" alt="" width="62" height="62">
        <span>Fair Cape Finance<small>FINANCIAL SERVICES</small></span>
      </a>
      <nav class="main-nav" id="main-navigation" aria-label="Main navigation">
{nav}
      </nav>
      <a class="button button-gold nav-cta" href="contact.html#book">Book a conversation</a>
    </div>
  </header>
'''

FOOT = f'''
  <a class="button button-gold float-cta" href="contact.html#book" tabindex="-1">Book a conversation</a>
  <footer class="site-footer">
    {svgart.footer_boat()}
    <div class="wrap">
      <p class="footer-sign">Fair winds <em>&amp; following seas.</em></p>
      <div class="footer-grid">
        <div>
          <a class="brand" href="index.html" aria-label="Fair Cape Finance home">
            <img src="assets/fair-cape-finance-logo.jpg" alt="" width="62" height="62">
            <span>Fair Cape Finance<small>FINANCIAL SERVICES</small></span>
          </a>
          <p style="margin-top:20px">Clear water. No hidden currents. Honest guidance for the voyage ahead.</p>
        </div>
        <div class="footer-col">
          <h2>Find your way</h2>
          <nav aria-label="Footer navigation">
            <a href="index.html">Home</a>
            <a href="services.html">Services</a>
            <a href="about.html">About</a>
            <a href="articles.html">Articles</a>
            <a href="learn.html">Learn</a>
            <a href="documents.html">Documents</a>
            <a href="contact.html">Contact</a>
          </nav>
        </div>
        <div class="footer-col">
          <h2>Home port</h2>
          <address>Howard Centre<br>Corner Howard &amp; Forest Drive<br>Pinelands, Cape Town</address>
          <p style="margin-top:12px">Office suite and visiting hours to be confirmed.</p>
        </div>
      </div>
      <p class="footer-note">© <span id="year">2026</span> Fair Cape Finance (Pty) Ltd · Pinelands, Cape Town.<br>
        Website concept: company information, services, licensing (FSP number) and regulatory disclosures, and contact details await confirmation.
        Content here is general educational information, not personalised financial or legal advice.</p>
    </div>
  </footer>

  <script src="app.js"></script>
</body>
</html>
'''

def page_hero(eyebrow, h1, lead, back=None, extra="", art="yacht"):
    back_html = f'\n      <a class="back-link" href="{back[0]}">{back[1]}</a>' if back else ""
    return f'''
    <section class="page-hero on-dark">
      <div class="wrap">{back_html}
        <p class="eyebrow">{eyebrow}</p>
        <h1>{h1}</h1>
        <p class="lead">{lead}</p>{extra}
      </div>
      {svgart.hero_art(art)}
      {wave_band("to-foam")}
    </section>'''

# ---------------------------------------------------------------- shared sections
PROMISES = f'''
    <section class="promises section on-dark" id="promises">
      <div class="promise-rose" aria-hidden="true">{svgart.compass_rose(cls="rose-deco", light="#ffffff", dark="#a3a7ab", line="#c4c8cc", letters="#c4c8cc")}</div>
      <div class="wrap">
        <div class="section-head">
          <div>
            <p class="eyebrow reveal">How we keep the water clear</p>
            <h2 class="reveal reveal-d1">Four promises,<br><em>plainly made.</em></h2>
          </div>
          <p class="reveal reveal-d2">You should never have to squint to see what's going on with your money. Here's what you can expect from every conversation with us.</p>
        </div>
        <div class="promise-grid">
          <article class="promise reveal">
            <span class="num">01</span>
            {icon("sail")}
            <h3>Clear water</h3>
            <p>Plain language, always. If something needs a dictionary, we'll explain it simply or leave it out.</p>
          </article>
          <article class="promise reveal reveal-d1">
            <span class="num">02</span>
            {icon("compass")}
            <h3>No hidden currents</h3>
            <p>Ask what anything costs, and why. You deserve a straight answer before you decide anything.</p>
          </article>
          <article class="promise reveal reveal-d2">
            <span class="num">03</span>
            {icon("lighthouse")}
            <h3>Honest forecasts</h3>
            <p>Markets, like weather, can't be promised. We'll talk about risk as openly as we talk about returns.</p>
          </article>
          <article class="promise reveal reveal-d3">
            <span class="num">04</span>
            {icon("wheel")}
            <h3>Your hand on the tiller</h3>
            <p>No rush and no pressure. You set the pace, and every decision stays yours to make.</p>
          </article>
        </div>
      </div>
    </section>'''

CONTACT = f'''
    <section class="contact section on-dark" id="contact">
      <div class="wrap">
        <div class="section-head">
          <div>
            <p class="eyebrow reveal">Signal the harbour</p>
            <h2 class="reveal reveal-d1">Drop anchor for<br><em>a conversation.</em></h2>
          </div>
          <p class="reveal reveal-d2">Choose whichever way feels most comfortable. There's no obligation, and no question is too small.</p>
        </div>
        <div class="contact-grid">
          <div class="contact-method reveal">
            {icon("chat")}
            <h3>WhatsApp</h3>
            <p>A simple, convenient way to start a conversation.</p>
            <span class="pending">WhatsApp number coming soon</span>
          </div>
          <div class="contact-method reveal reveal-d1">
            {icon("mail")}
            <h3>Email</h3>
            <p>Write to us in your own words, in your own time.</p>
            <span class="pending">Email address coming soon</span>
          </div>
          <div class="contact-method reveal reveal-d2">
            {icon("pin")}
            <h3>Visit us</h3>
            <p>Prefer to talk face to face?</p>
            <address>Howard Centre, Pinelands</address>
            <a class="text-link" href="contact.html#office">Directions &amp; map {ARROW}</a>
          </div>
        </div>
        <p class="contact-notice">Our contact details are being finalised, so these options aren't active just yet.</p>
      </div>
    </section>'''

OFFICE = '''
    <section class="office section" id="office">
      <div class="wrap office-grid">
        <div class="reveal">
          <p class="eyebrow">Home port</p>
          <h2>Find us at<br><em>Howard Centre.</em></h2>
          <address>Howard Centre<br>Corner Howard &amp; Forest Drive<br>Pinelands, Cape Town</address>
          <p>The map shows the shopping centre. Our office suite number and visiting hours will be added once confirmed.</p>
          <div class="button-row">
            <a class="button button-sea" href="https://www.google.com/maps/dir/?api=1&amp;destination=Howard+Centre+Pinelands+Cape+Town">Get directions in Google Maps</a>
          </div>
          <a class="source" href="https://howardcentre.co.za/">Centre information and facilities</a>
        </div>
        <div class="map-panel reveal reveal-d1">
          <iframe title="Google Maps showing Howard Centre in Pinelands, Cape Town" src="https://maps.google.com/maps?q=Howard%20Centre%20Pinelands%20Cape%20Town&amp;z=16&amp;output=embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe>
          <p>You can also use the directions button to open Google Maps.</p>
        </div>
      </div>
    </section>'''

def cta(h2, p, buttons):
    btns = "".join(f'\n          <a class="button {c}" href="{h}">{t} {ARROW}</a>' for t, h, c in buttons)
    return f'''
    <section class="section cta-band">
      <div class="wrap">
        <h2 class="reveal">{h2}</h2>
        <p class="reveal reveal-d1">{p}</p>
        <div class="button-row reveal reveal-d2">{btns}
        </div>
      </div>
    </section>'''

# ---------------------------------------------------------------- articles & guides helpers
def nice_date(iso):
    d = date.fromisoformat(iso)
    return f"{d.day} {d.strftime('%B %Y')}"

def slugify(text):
    text = re.sub(r"<[^>]+>|&[a-z]+;", "", text).lower()
    return re.sub(r"[^a-z0-9]+", "-", text).strip("-")

def with_ids(body):
    toc = []
    def sub(m):
        txt = m.group(1)
        hid = slugify(txt)
        toc.append((hid, txt))
        return f'<h2 id="{hid}">{txt}</h2>'
    return re.sub(r"<h2>(.*?)</h2>", sub, body), toc

ARTICLES = sorted(A.ARTICLES, key=lambda a: a["date"], reverse=True)

def post_card(a, key, cls=""):
    label = A.CAT_LABEL[a["cat"]]
    return f'''
          <article class="post-card reveal {cls}" data-cat="{a["cat"]}">
            <a class="post-link" href="{a["slug"]}.html">
              <span class="port-art-wrap">{svgart.vignette(a["art"], key)}</span>
              <span class="post-body">
                <span class="post-cat">{label}</span>
                <span class="post-meta"><span>{nice_date(a["date"])}</span><span>{a["minutes"]} min read</span></span>
                <span class="post-title">{a["plain"]}</span>
                <span class="post-standfirst">{a["standfirst"]}</span>
                <span class="go">Read the article</span>
              </span>
            </a>
          </article>'''

def latest_section(eyebrow, h2, lead, key, n=3, cls="", bg=""):
    cards = "".join(post_card(a, f"{key}{i}") for i, a in enumerate(ARTICLES[:n]))
    return f'''
    <section class="latest section {bg}" aria-labelledby="latest-{key}">
      <div class="wrap">
        <div class="section-head">
          <div>
            <p class="eyebrow reveal">{eyebrow}</p>
            <h2 class="reveal reveal-d1" id="latest-{key}">{h2}</h2>
          </div>
          <div class="reveal reveal-d2">
            <p>{lead}</p>
            <a class="button button-sea" href="articles.html" style="margin-top:22px">Read all articles</a>
          </div>
        </div>
        <div class="post-grid">{cards}
        </div>
      </div>
    </section>'''

LATEST_HOME = latest_section("From the logbook", "Reading the weather.<br><em>Our honest view.</em>",
    "What's happening in markets, tax and retirement, and what it could mean for your money. Plain language, no hype.", "home")

SPEAKER = ('<svg viewBox="0 0 48 48" aria-hidden="true" focusable="false"><path d="M8 19h8l11-9v28l-11-9H8z"/>'
           '<path d="M33 18c3 3 3 9 0 12M37 13c6 6 6 16 0 22"/></svg>')

def long_read(kind, item, current, related_html, back):
    """Shared layout for an article ("article") or a Learn guide ("guide")."""
    body, toc = with_ids(item["body"])
    toc_html = "".join(f'<li><a href="#{h}">{t}</a></li>' for h, t in toc)
    short = "".join(f"<li>{x}</li>" for x in item["short"])
    qs = "".join(f"<li>{q}</li>" for q in item["questions"])
    extra_btns = "".join(f'<a class="button button-line" href="{h}">{t}</a>' for t, h in item.get("extra_buttons", []))
    if kind == "article":
        eyebrow = f'The Logbook · {A.CAT_LABEL[item["cat"]]}'
        meta = f'<span>{A.AUTHOR}</span><span><time datetime="{item["date"]}">{nice_date(item["date"])}</time></span><span>{item["minutes"]} min read</span>'
        noun = "article"
        title = item["plain"] + " | Fair Cape Finance"
    else:
        eyebrow = f'Guide · {item["cat"]} · {item["kicker"]}'
        meta = f'<span>Plain-language guide</span><span>{item["minutes"]} min read</span><span>Printable</span>'
        noun = "guide"
        title = item["plain"] + " | Fair Cape Finance"
    return head(title, re.sub("<[^>]+>", "", item["standfirst"]), current) + f'''
  <main id="main">
    <div class="read-progress" aria-hidden="true"><span></span></div>
    <section class="article-hero on-dark">
      <div class="wrap article-hero-grid">
        <div class="article-hero-copy">
          <a class="back-link" href="{back[0]}">{back[1]}</a>
          <p class="eyebrow">{eyebrow}</p>
          <h1>{item["title"]}</h1>
          <p class="lead">{item["standfirst"]}</p>
          <p class="article-meta">{meta}</p>
        </div>
        <div class="article-hero-art"><span class="port-art-wrap">{svgart.vignette(item["art"], "-hero")}</span></div>
      </div>
      {wave_band("to-foam")}
    </section>

    <section class="section article-section">
      <div class="wrap article-layout">
        <aside class="article-aside" aria-label="About this {noun}">
          <div class="aside-card">
            <p class="aside-title">In this {noun}</p>
            <ol class="toc" role="list">{toc_html}</ol>
            <div class="aside-tools">
              <button type="button" class="tool-btn" data-read-aloud data-read-target="#article-body" data-label="Listen to this {noun}" aria-pressed="false" hidden>{SPEAKER}<span class="label">Listen to this {noun}</span></button>
              <button type="button" class="tool-btn print-button">{icon("print")}<span>Print this {noun}</span></button>
            </div>
            <span class="sr-only" role="status" id="reading-status"></span>
          </div>
          <div class="aside-cta">
            <p>Questions about this?</p>
            <a class="button button-gold" href="contact.html?topic={item["topic"]}#book">Book a conversation</a>
          </div>
        </aside>

        <article class="article-body" id="article-body">
          <div class="in-short">
            <p class="in-short-title">In short</p>
            <ul role="list">{short}</ul>
          </div>
{body}
          <div class="takeaway">
            <p class="eyebrow">What this means for you</p>
            <p class="takeaway-text">{item["takeaway"]}</p>
            <h3>Questions you could ask us</h3>
            <ul class="tick-list" role="list">{qs}</ul>
            <div class="button-row">
              <a class="button button-gold" href="contact.html?topic={item["topic"]}#book">Talk to us about this</a>{extra_btns}
            </div>
          </div>
          <p class="article-disclaimer">This {noun} is general information to help you prepare for a conversation. It is not personalised financial, tax or legal advice, and it doesn't take your circumstances into account. Rules and limits change, so please speak to a qualified adviser before making decisions.</p>
        </article>
      </div>
    </section>
{related_html}
  </main>
''' + FOOT

def related_articles(a):
    others = [x for x in ARTICLES if x is not a]
    same = [x for x in others if x["cat"] == a["cat"]]
    picks = (same + [x for x in others if x not in same])[:3]
    cards = "".join(post_card(x, f"-rel{i}") for i, x in enumerate(picks))
    return f'''
    <section class="latest section bg-sand" aria-labelledby="more-title">
      <div class="wrap">
        <div class="section-head">
          <div>
            <p class="eyebrow reveal">Keep reading</p>
            <h2 class="reveal reveal-d1" id="more-title">More from <em>the logbook.</em></h2>
          </div>
          <div class="reveal reveal-d2"><a class="button button-sea" href="articles.html">All articles</a></div>
        </div>
        <div class="post-grid">{cards}
        </div>
      </div>
    </section>'''

def guide_card(g, key, cls=""):
    return f'''
          <a class="port reveal {cls}" href="{g["slug"]}.html">
            <span class="port-art-wrap">{svgart.vignette(g["art"], key)}</span>
            <span class="port-body">
              <p class="kicker">{g["kicker"]} · {g["cat"]}</p>
              <h3>{g["plain"]}</h3>
              <p>{g["standfirst"]}</p>
              <span class="go">Read the guide · {g["minutes"]} min</span>
            </span>
          </a>'''

def related_guides(g):
    others = [x for x in A.GUIDES if x is not g][:3]
    cards = "".join(guide_card(x, f"-rg{i}") for i, x in enumerate(others))
    return f'''
    <section class="section bg-sand" aria-labelledby="more-guides">
      <div class="wrap">
        <div class="section-head">
          <div>
            <p class="eyebrow reveal">Keep exploring</p>
            <h2 class="reveal reveal-d1" id="more-guides">More plain-language <em>guides.</em></h2>
          </div>
          <div class="reveal reveal-d2"><a class="button button-sea" href="learn.html">Back to Learn</a></div>
        </div>
        <div class="port-grid port-grid-3">{cards}
        </div>
      </div>
    </section>'''

# ---------------------------------------------------------------- HOME
home = head("Fair Cape Finance | Clear water. No hidden currents.",
            "Fair Cape Finance — honest, plain-language financial guidance in Pinelands, Cape Town. Retirement, wills and making your savings last.",
            "index.html", intro=True) + f'''
  <div class="intro" id="intro">
    {svgart.intro_scene()}
    <div class="intro-copy" aria-hidden="true">
      <p>No one can promise the wind.</p>
      <p><em>But you can be ready for it.</em></p>
      <p class="intro-brand">Fair Cape Finance</p>
    </div>
    <button type="button" class="intro-skip">Skip intro</button>
  </div>

  <main id="main">
    <section class="hero" aria-labelledby="hero-title">
      <div class="hero-media">
        <img src="{SAIL_PHOTO}" alt="" fetchpriority="high" width="1600" height="900">
        <video data-film muted loop playsinline preload="none" aria-hidden="true" tabindex="-1" poster="{SAIL_PHOTO}" data-src="{SAIL_FILM}"></video>
      </div>
      <div class="hero-shade"></div>
      <button type="button" class="film-toggle" data-film-toggle hidden>Play sailing film</button>
      <span class="sr-only" role="status" data-film-status></span>

      <div class="wrap hero-copy">
        <p class="eyebrow">Financial advice · Pinelands, Cape Town</p>
        <h1 id="hero-title" aria-label="Clear water for your investments, tax, will and retirement.">
          <span class="split-line" aria-hidden="true"><span>Clear water for your</span></span>
          <span class="split-line" aria-hidden="true"><span><em class="rotator" data-rotator><span class="rot-word is-on">investments.</span><span class="rot-word">tax.</span><span class="rot-word">will.</span><span class="rot-word">retirement.</span></em></span></span>
        </h1>
        <p class="hero-kicker">No hidden currents. No jargon. No pressure.</p>
        <p class="lead">Honest, plain-language advice on investing, tax, wills and retirement. We'll tell you exactly how the water looks, what everything costs, and help you chart a course you're comfortable with.</p>
        <div class="button-row">
          <a class="button button-gold button-big" href="contact.html#book">Book your first conversation</a>
          <a class="button button-ghost" href="#services">Explore our services</a>
        </div>
        <p class="hero-assure">No obligation · Plain language · Face to face in Pinelands</p>
        <nav class="hero-services" aria-label="Our services">
          <a href="services.html#investments"><span class="hs-num">01</span><strong>Investment advice</strong><small>Set a course for growth</small></a>
          <a href="services.html#tax"><span class="hs-num">02</span><strong>Tax planning</strong><small>Keep more wind in your sails</small></a>
          <a href="services.html#wills"><span class="hs-num">03</span><strong>Wills &amp; estates</strong><small>Safe harbour for loved ones</small></a>
          <a href="services.html#retirement"><span class="hs-num">04</span><strong>Retirement planning</strong><small>Reach the next horizon</small></a>
        </nav>
      </div>
      {wave_band("")}
    </section>

    <div class="marquee" aria-hidden="true">
      <div class="marquee-track">
        <span>Investment advice</span><span>Tax planning</span><span>Wills &amp; estates</span><span>Retirement planning</span><span>Plain language</span><span>No hidden currents</span>
        <span>Investment advice</span><span>Tax planning</span><span>Wills &amp; estates</span><span>Retirement planning</span><span>Plain language</span><span>No hidden currents</span>
      </div>
    </div>


    <section class="services section" id="services" aria-labelledby="services-title">
      <div class="wrap">
        <div class="section-head">
          <div>
            <p class="eyebrow reveal">What we help with</p>
            <h2 class="reveal reveal-d1" id="services-title">Your money, <em>in steady hands.</em></h2>
          </div>
          <p class="reveal reveal-d2">Four areas where clear, honest advice makes the biggest difference. Start with whichever matters most to you today.</p>
        </div>
        <div class="service-grid">
          <article class="service reveal">
            <span class="port-art-wrap">{svgart.vignette("invest", "-s")}</span>
            <div class="service-body">
              <p class="kicker">Set a course for growth</p>
              <h3>Investment advice</h3>
              <p>Lump sums, monthly saving or investments you already hold. Understand what you own, the risk you're taking and exactly what it costs.</p>
              <a class="button button-sea" href="services.html#investments">Find out more<span class="sr-only"> about investment advice</span></a>
            </div>
          </article>
          <article class="service reveal reveal-d1">
            <span class="port-art-wrap">{svgart.vignette("tax", "-s")}</span>
            <div class="service-body">
              <p class="kicker">Keep more wind in your sails</p>
              <h3>Tax planning</h3>
              <p>See where tax touches your income, investments and retirement savings, and make sensible use of the allowances available to you.</p>
              <a class="button button-sea" href="services.html#tax">Find out more<span class="sr-only"> about tax planning</span></a>
            </div>
          </article>
          <article class="service reveal reveal-d2">
            <span class="port-art-wrap">{svgart.vignette("harbour", "-s")}</span>
            <div class="service-body">
              <p class="kicker">Safe harbour for loved ones</p>
              <h3>Wills &amp; estates</h3>
              <p>Make sure your wishes are clear, your will is up to date and the people you love aren't left to navigate alone.</p>
              <a class="button button-sea" href="services.html#wills">Find out more<span class="sr-only"> about wills &amp; estates</span></a>
            </div>
          </article>
          <article class="service reveal reveal-d3">
            <span class="port-art-wrap">{svgart.vignette("horizon", "-s")}</span>
            <div class="service-body">
              <p class="kicker">Reach the next horizon</p>
              <h3>Retirement planning</h3>
              <p>Work out what you'll need, make your savings last and turn a lifetime of saving into a dependable income.</p>
              <a class="button button-sea" href="services.html#retirement">Find out more<span class="sr-only"> about retirement planning</span></a>
            </div>
          </article>
        </div>
        <div class="services-cta reveal">
          <p><strong>Not sure where to start?</strong> Most people begin with one question. Bring yours, and we'll help you find your bearings.</p>
          <a class="button button-gold" href="contact.html#book">Book your first conversation</a>
        </div>
      </div>
    </section>

    <section class="statement section" aria-labelledby="statement-title">
      <div class="wrap statement-grid">
        <div>
        <p class="eyebrow" id="statement-title">Open water</p>
        <p class="statement-text" data-light-words>The ocean is honest. It never pretends to be calmer than it is. We believe financial guidance should be the same: <em>open, clear and easy to read.</em></p>
        <div class="statement-foot">
          <p class="reveal"><strong>No one can control the wind.</strong>We can help you prepare for it, so the rough patches feel less like storms and more like weather.</p>
        </div>
        </div>
        {svgart.statement_art()}
      </div>
    </section>

    <section class="clearwater" aria-labelledby="clearwater-title">
      <div class="clearwater-media">
        <img src="{AERIAL_PHOTO}" alt="" loading="lazy" width="1600" height="900">
        <video data-film muted loop playsinline preload="none" aria-hidden="true" tabindex="-1" poster="{AERIAL_PHOTO}" data-src="{AERIAL_FILM}"></video>
      </div>
      <button type="button" class="film-toggle" data-film-toggle hidden>Play sailing film</button>
      <span class="sr-only" role="status" data-film-status></span>
      <div class="wrap">
        <div class="clearwater-card reveal">
          <p class="eyebrow">Clear water</p>
          <h2 id="clearwater-title">In clear water, you can see <em>all the way to the bottom.</em></h2>
          <p>That's how your finances should feel. Every cost, every risk and every option in plain view, so nothing is lurking beneath the surface.</p>
        </div>
      </div>
      {wave_band("over-deep")}
    </section>
{PROMISES}
    {wave_band("to-foam")}

    <section class="voyage section" id="voyage">
      <div class="wrap">
        <div class="section-head">
          <div>
            <p class="eyebrow reveal">The voyage</p>
            <h2 class="reveal reveal-d1">How we'll<br><em>sail together.</em></h2>
          </div>
          <p class="reveal reveal-d2">Four simple legs. You can stop, ask questions or change course at any point. It's your voyage.</p>
        </div>
        {svgart.chart()}
        <ol class="course" role="list">
          <li class="leg reveal">
            <span class="leg-marker" aria-hidden="true">1</span>
            <h3><small>Leg one</small>Cast off</h3>
            <p>A relaxed first conversation about your goals, worries and questions. No obligation.</p>
          </li>
          <li class="leg reveal reveal-d1">
            <span class="leg-marker" aria-hidden="true">2</span>
            <h3><small>Leg two</small>Read the chart</h3>
            <p>Together we look at what you already have: investments, retirement savings, tax and your will.</p>
            <a class="text-link" href="conversation-checklist.html">Open the checklist {ARROW}</a>
          </li>
          <li class="leg reveal reveal-d2">
            <span class="leg-marker" aria-hidden="true">3</span>
            <h3><small>Leg three</small>Set the sails</h3>
            <p>A clear plan in plain language, with every cost and risk explained before you decide.</p>
          </li>
          <li class="leg reveal reveal-d3">
            <span class="leg-marker" aria-hidden="true">4</span>
            <h3><small>Leg four</small>Hold the course</h3>
            <p>Regular reviews keep you on course as markets, tax rules and your life change.</p>
          </li>
        </ol>
      </div>
    </section>


    {wave_band("foam-to-deep")}
    <section class="cta-big on-dark" aria-labelledby="cta-big-title">
      <div class="wrap cta-big-grid">
        <div>
          <p class="eyebrow reveal">Your first conversation</p>
          <h2 class="reveal reveal-d1" id="cta-big-title">Ready to chart <em>your course?</em></h2>
          <p class="reveal reveal-d2">Whether it's investing for the first time, paying less tax, updating your will or planning retirement, it starts with one honest conversation.</p>
          <ul class="cta-list reveal reveal-d2" role="list">
            <li>Plain language, no jargon</li>
            <li>Every cost explained up front</li>
            <li>No obligation, no pressure</li>
          </ul>
          <div class="button-row reveal reveal-d3">
            <a class="button button-gold button-big" href="contact.html#book">Book your first conversation</a>
            <a class="button button-ghost" href="conversation-checklist.html">Prepare with our checklist</a>
          </div>
        </div>
        {svgart.cta_art()}
      </div>
    </section>
    {wave_band("to-sand")}

    <section class="ports section" id="guides">
      <div class="wrap">
        <div class="section-head">
          <div>
            <p class="eyebrow reveal">Free tools &amp; guides</p>
            <h2 class="reveal reveal-d1">Prepare at<br><em>your own pace.</em></h2>
          </div>
          <p class="reveal reveal-d2">Try the growth calculator, print a checklist, or read a short guide before we talk. <a class="text-link" href="wills.html">Why your will matters</a> · <a class="text-link" href="retirement.html">Thinking about retirement</a></p>
        </div>
        <div class="port-grid">
          <a class="port reveal" href="learn.html#growth">
            <span class="port-art-wrap">{svgart.vignette("tide")}</span>
            <span class="port-body">
              <p class="kicker">Let the tide do the work</p>
              <h3>See compound growth</h3>
              <p>Move a few sliders to see how a steady habit could grow over the years.</p>
              <span class="go">Try the calculator {ARROW}</span>
            </span>
          </a>
          <a class="port reveal reveal-d1" href="documents.html">
            <span class="port-art-wrap">{svgart.vignette("logbook")}</span>
            <span class="port-body">
              <p class="kicker">Your logbook</p>
              <h3>Printable checklists</h3>
              <p>Large-print checklists to fill in by hand before your first conversation.</p>
              <span class="go">Browse documents {ARROW}</span>
            </span>
          </a>
        </div>
      </div>
    </section>

    <section class="homeport on-dark">
      <div class="wrap homeport-copy">
        <p class="eyebrow reveal">Home port</p>
        <h2 class="reveal reveal-d1">Between two oceans,<br><em>beneath the mountain.</em></h2>
        <p class="reveal reveal-d2">We're based in Pinelands, Cape Town, close by for a face-to-face conversation.</p>
        <div class="button-row reveal reveal-d3">
          <a class="button button-ghost" href="contact.html#office">Find our office {ARROW}</a>
        </div>
        <p class="coords reveal reveal-d3">33.93° S · 18.51° E</p>
      </div>
      {svgart.panorama()}
    </section>
    {wave_band("to-foam")}

{LATEST_HOME}

    {wave_band("foam-to-deep")}
{CONTACT}
    {wave_band("to-foam")}
{OFFICE}
  </main>
''' + FOOT

# ---------------------------------------------------------------- ABOUT
about = head("About | Fair Cape Finance",
             "About Fair Cape Finance — a steady hand and an honest word on the weather. Plain-language financial guidance in Cape Town.",
             "about.html") + f'''
  <main id="main">{page_hero("About Fair Cape Finance",
      "A steady hand.<br><em>An honest word on the weather.</em>",
      "A Cape Town financial services business built around one simple idea: you should always be able to see clearly where you're going, and why.")}

    <section class="section">
      <div class="wrap story">
        <div class="reveal">
          <p class="eyebrow">First, the destination</p>
          <h2>It starts with your life.<br><em>Then we talk about money.</em></h2>
          <p style="margin-top:26px">Financial decisions don't happen in isolation. The home you love, the people you care for and the freedom you're working towards all belong in the same conversation.</p>
          <p>A good plan is like a good passage plan: it knows the destination, respects the weather, and leaves room to adjust when the wind shifts.</p>
          <a class="text-link" href="contact.html#book" style="margin-top:20px">Book a conversation {ARROW}</a>
        </div>
        <figure class="story-figure reveal reveal-d1">
          <img src="{CAPE_PHOTO}" alt="Table Mountain overlooking Cape Town and the Atlantic coast" loading="lazy">
          <figcaption>Our home port. Your next chapter.<span>CAPE TOWN, SOUTH AFRICA</span></figcaption>
        </figure>
      </div>
    </section>

    <section class="statement section" style="padding-top:0">
      <div class="wrap">
        <p class="eyebrow">How we see it</p>
        <p class="statement-text" data-light-words>A good skipper doesn't promise calm seas. They read the weather honestly, prepare the boat well, and keep everyone on board <em>informed.</em></p>
      </div>
    </section>

    {wave_band("foam-to-deep")}
{PROMISES}
    {wave_band("to-foam")}

    <section class="section">
      <div class="wrap">
        <div class="placeholder-card reveal">
          <p class="eyebrow">Meet the crew</p>
          <h3>More about Fair Cape, soon</h3>
          <p>The company story, team profiles, confirmed services and regulatory details will be added here once supplied. We'd rather leave this space empty than fill it with anything that isn't true.</p>
        </div>
      </div>
    </section>
{cta("Ready to <em>cast off?</em>", "Start with a relaxed conversation. No obligation, no pressure.",
     [("Book a conversation", "contact.html#book", "button-sea"), ("Explore the guides", "learn.html", "button-line")])}
  </main>
''' + FOOT

GROWTH = f'''
    <section class="growth section" id="growth" style="padding-top:0">
      <div class="wrap growth-grid">
        <div class="growth-copy reveal">
          <p class="eyebrow">Small steps. Long horizons.</p>
          <h2>Let the tide<br><em>do the work.</em></h2>
          <p style="margin-top:24px">Compounding means earning returns on your contributions <em>and</em> on the returns already earned. Like a rising tide, that reinvested growth can lift things gradually, then noticeably.</p>
          <p>Move the sliders to see what a consistent habit could become.</p>
          <a class="source-link" href="https://www.investor.gov/introduction-investing/investing-basics/save-and-invest/small-savings-add-big-money" target="_blank" rel="noopener">The principle of compounding · Investor.gov (opens in a new tab)</a>
          <div class="callout" style="margin-top:28px">
            {icon("lighthouse")}
            <p><strong>An honest forecast:</strong> real returns rise and fall like the sea. This calculator uses a steady rate to show the idea, not to predict your future.</p>
          </div>
        </div>
        <div class="calculator reveal reveal-d1">
          <div class="calc-head"><span>THE POWER OF COMPOUNDING</span><span>ILLUSTRATION</span></div>
          <div class="calc-controls">
            <label>Monthly contribution <output id="monthly-out"></output><input id="monthly" type="range" min="250" max="10000" step="250" value="2000"></label>
            <label>Time to grow <output id="years-out"></output><input id="years" type="range" min="1" max="40" value="20"></label>
            <label>Illustrative yearly return <output id="rate-out"></output><input id="rate" type="range" min="0" max="15" step="0.5" value="8"></label>
          </div>
          <div class="calc-result" aria-live="polite">
            <span>ILLUSTRATIVE FUTURE VALUE</span>
            <strong id="total"></strong>
            <p><span id="contributions"></span> contributed · <span id="earned"></span> growth</p>
          </div>
          <svg id="chart" viewBox="0 0 500 110" role="img" aria-label="Illustrative accumulated value and contributions over time"><path class="chart-grid" d="M0 25h500M0 65h500M0 105h500"/><path id="area"/><path id="principal-line"/><path id="growth-line"/></svg>
          <div class="legend"><span class="g">━ With compound growth</span><span class="c">┅ Your contributions</span></div>
          <p class="fine">Starts at R0. Contributions at month-end; constant nominal annual rate compounded monthly. Excludes fees, tax and inflation. Actual returns vary and may be negative. This is an illustration, not a forecast or investment recommendation.</p>
        </div>
      </div>
    </section>
'''

# ---------------------------------------------------------------- LEARN
GLOSS = "".join(f'''
          <div class="gloss-item reveal"><dt>{t}</dt><dd>{d}</dd></div>''' for t, d in A.GLOSSARY)
GUIDE_CARDS = "".join(guide_card(g, f"-lg{i}", f"reveal-d{i % 2}") for i, g in enumerate(A.GUIDES))

learn = head("Learn | Fair Cape Finance",
             "The chart room: plain-language guides to investing, tax, wills and retirement, a glossary of money words and a simple growth calculator.",
             "learn.html") + f'''
  <main id="main">{page_hero("The learning centre",
      "The chart room.<br><em>Understand a little more.</em>",
      "Plain-language guides, a glossary of money words and a simple calculator. Take your time, read at your own pace, and jot down any questions you'd like to ask.",
      extra=f'''
        <div class="topic-links">
          <a class="button button-gold" href="#guides">Guides</a>
          <a class="button button-ghost" href="#glossary">Money words explained</a>
          <a class="button button-ghost" href="#growth">Growth calculator</a>
          <a class="button button-ghost" href="articles.html">Articles &amp; views</a>
        </div>''', art="rose")}

    <section class="section" id="guides">
      <div class="wrap">
        <div class="section-head">
          <div>
            <p class="eyebrow reveal">Plain-language guides</p>
            <h2 class="reveal reveal-d1">A little understanding.<br><em>A lasting difference.</em></h2>
          </div>
          <p class="reveal reveal-d2">Four short guides to life's important money conversations. Each one takes about five minutes to read, and prints neatly if you'd rather read on paper.</p>
        </div>
        <div class="port-grid">{GUIDE_CARDS}
        </div>
      </div>
    </section>

    {wave_band("foam-to-deep")}
    <section class="glossary-section section on-dark" id="glossary" aria-labelledby="glossary-title">
      <div class="wrap">
        <div class="section-head">
          <div>
            <p class="eyebrow reveal">Speaking the language</p>
            <h2 class="reveal reveal-d1" id="glossary-title">Money words,<br><em>plainly explained.</em></h2>
          </div>
          <p class="reveal reveal-d2">Every trade has its jargon, sailing included. Here are the financial terms we hear asked about most, in one sentence each.</p>
        </div>
        <dl class="glossary">{GLOSS}
        </dl>
      </div>
    </section>
    {wave_band("to-foam")}
{GROWTH}
{latest_section("Articles &amp; views", "Our view on<br><em>the weather ahead.</em>", "Short, honest articles on what's happening in markets, tax and retirement, and what it could mean for you.", "learn", bg="bg-sand")}
{cta("Prefer something <em>on paper?</em>", "Our preparation checklists are easy to read and print in large type.",
     [("View documents", "documents.html", "button-sea"), ("Book a conversation", "contact.html#book", "button-line")])}
  </main>
''' + FOOT

# ---------------------------------------------------------------- GUIDE PAGES
guide_pages = {}
for g in A.GUIDES:
    guide_pages[f'{g["slug"]}.html'] = long_read("guide", g, "learn.html", related_guides(g), ("learn.html", "Back to Learn"))

# ---------------------------------------------------------------- ARTICLES
article_pages = {}
for a in ARTICLES:
    article_pages[f'{a["slug"]}.html'] = long_read("article", a, "articles.html", related_articles(a), ("articles.html", "All articles"))

FEATURED = ARTICLES[0]
filters = '<button type="button" class="chip" data-filter="all" aria-pressed="true">All articles</button>' + "".join(
    f'<button type="button" class="chip" data-filter="{k}" aria-pressed="false">{v}</button>' for k, v in A.CATEGORIES)
all_cards = "".join(post_card(a, f"-ix{i}", "is-featured" if a is FEATURED else "") for i, a in enumerate(ARTICLES))

articles_index = head("Articles & views | Fair Cape Finance",
                      "The Logbook: Fair Cape Finance's honest views on markets, tax, retirement and estate planning, and what they could mean for your money.",
                      "articles.html") + f'''
  <main id="main">{page_hero("The Logbook · Articles &amp; views",
      "Reading the weather.<br><em>Our honest view.</em>",
      "What's happening in markets, tax and retirement, and what it could mean for your investments. Written in plain language, with no hype and no sales pitch.", art="lighthouse")}

    <section class="section articles-section">
      <div class="wrap">
        <article class="featured-post reveal" data-featured>
          <a class="featured-link" href="{FEATURED["slug"]}.html">
            <span class="port-art-wrap">{svgart.vignette(FEATURED["art"], "-feat")}</span>
            <span class="featured-body">
              <span class="featured-badge">Latest from the logbook</span>
              <span class="post-cat">{A.CAT_LABEL[FEATURED["cat"]]}</span>
              <span class="post-meta"><span>{nice_date(FEATURED["date"])}</span><span>{FEATURED["minutes"]} min read</span></span>
              <span class="featured-title">{FEATURED["title"]}</span>
              <span class="post-standfirst">{FEATURED["standfirst"]}</span>
              <span class="button button-gold">Read the article</span>
            </span>
          </a>
        </article>

        <div class="filter-bar">
          <h2 class="filter-title">Browse by topic</h2>
          <div class="chips" role="group" aria-label="Show articles about">{filters}</div>
          <p class="sr-only" role="status" id="filter-status"></p>
        </div>
        <div class="post-grid post-grid-index" id="post-grid">{all_cards}
        </div>
        <p class="filter-empty" id="filter-empty" hidden>No articles on this topic yet. Choose another topic, or <a class="text-link" href="contact.html#book">ask us directly</a>.</p>

        <div class="placeholder-card reveal">
          <p class="eyebrow">About these articles</p>
          <h3>Honest views, not personal advice</h3>
          <p>Our articles share how we see the financial weather and what it could mean for people in your position. They're general information and don't take your circumstances into account. If an article raises a question about your own money, <a class="text-link" href="contact.html#book">book a conversation</a> and we'll look at it together.</p>
          <p class="fine-note">Starter articles: drafted for Fair Cape Finance's advisers to review and approve before launch.</p>
        </div>
      </div>
    </section>
{cta("Something on <em>your mind?</em>", "If the news has you wondering about your own investments, tax or retirement, talk it through with us.",
     [("Book a conversation", "contact.html#book", "button-gold button-big"), ("Explore our guides", "learn.html", "button-line")])}
  </main>
''' + FOOT

# ---------------------------------------------------------------- DOCUMENTS
DOCS = [
    ("Before we meet", "Get ready for your first conversation", [
        ("conversation-checklist", "chat", "Your first conversation", "Your goals, worries and questions in one place, so nothing gets forgotten on the day.", "1 page"),
        ("bring-checklist", "folder", "Documents to bring along", "A tick-list of the statements and papers that help us understand where you are today.", "1 page"),
    ]),
    ("Planning ahead", "Check your bearings", [
        ("retirement-checklist", "horizon", "Planning your retirement", "Questions about the life you'd like, your income and the savings you already have.", "2 pages"),
        ("investment-checklist", "compass", "Reviewing your investments", "What you own, what it costs and whether it still fits. Use one for each investment.", "1 page"),
        ("tax-checklist", "logbook", "Before the tax year ends", "The allowances and paperwork worth checking before the end of February.", "1 page"),
    ]),
    ("Leaving things in good order", "Safe harbour for loved ones", [
        ("will-checklist", "anchor", "Preparing to discuss your will", "Organise your thoughts before speaking to a qualified professional.", "1 page"),
        ("papers-checklist", "lighthouse", "Where to find my important papers", "A record of where your will, policies and accounts are kept, for the people you trust.", "2 pages"),
    ]),
]
doc_groups = ""
for gi, (group, sub, items) in enumerate(DOCS):
    cards = "".join(f'''
          <article class="doc-card reveal reveal-d{i % 3}">
            <span class="doc-icon">{icon(ic)}</span>
            <p class="kicker">Printable checklist · {pages}</p>
            <h3>{t}</h3>
            <p>{d}</p>
            <a class="button button-sea" href="{slug}.html">Open checklist<span class="sr-only">: {t}</span></a>
          </article>''' for i, (slug, ic, t, d, pages) in enumerate(items))
    doc_groups += f'''
        <div class="doc-group">
          <div class="doc-group-head reveal">
            <span class="doc-group-num">0{gi + 1}</span>
            <h2>{group}<small>{sub}</small></h2>
          </div>
          <div class="doc-grid">{cards}
          </div>
        </div>'''

documents = head("Documents | Fair Cape Finance",
                 "Your logbook: printable, large-print checklists to prepare for conversations about investments, tax, retirement and your will.",
                 "documents.html") + f'''
  <main id="main">{page_hero("Documents &amp; checklists",
      "A little preparation.<br><em>A smoother passage.</em>",
      "Seven large-print checklists to read online or print and fill in by hand, in your own time. Nothing you write is collected by this website.", art="rose",
      extra='''
        <div class="topic-links">
          <a class="button button-gold" href="#before">Before we meet</a>
          <a class="button button-ghost" href="#planning">Planning ahead</a>
          <a class="button button-ghost" href="#order">Leaving things in good order</a>
        </div>''')}

    <section class="section docs-section">
      <div class="wrap">
        <ol class="how-strip reveal" role="list" aria-label="How to use these checklists">
          <li><span>1</span><p><strong>Choose</strong> a checklist that matches what's on your mind.</p></li>
          <li><span>2</span><p><strong>Print</strong> it, or read it on screen. Every page prints in large type.</p></li>
          <li><span>3</span><p><strong>Bring it along</strong> to your conversation, and we'll go through it together.</p></li>
        </ol>
{doc_groups}
        <div class="placeholder-card reveal">
          <p class="eyebrow">Company forms &amp; official documents</p>
          <h3>Coming into harbour soon</h3>
          <p>Approved client forms, disclosure documents and Fair Cape Finance's licensing details will appear here once supplied. No official forms are available yet.</p>
        </div>
      </div>
    </section>
{cta("Ready to <em>talk it through?</em>", "Bring your checklist along. We'll go through it together, at your pace.",
     [("Book a conversation", "contact.html#book", "button-gold button-big"), ("Read our guides", "learn.html", "button-line")])}
  </main>
''' + FOOT
documents = documents.replace('<div class="doc-group">', '<div class="doc-group" id="before">', 1) \
                     .replace('<div class="doc-group">', '<div class="doc-group" id="planning">', 1) \
                     .replace('<div class="doc-group">', '<div class="doc-group" id="order">', 1)

# ---------------------------------------------------------------- CHECKLISTS
def checklist_page(fname, title, h1, sections, intro=None, table=None):
    """sections: list of (heading or None, [items]). table: list of row labels for a write-in table."""
    body = ""
    for heading, items in sections:
        if heading:
            body += f"\n        <h2 class=\"cl-head\">{heading}</h2>"
        lis = "\n".join(f'          <li><span class="box" aria-hidden="true"></span><span class="cl-text">{t}</span><div class="note-line"></div></li>' for t in items)
        body += f'\n        <ul class="checklist" role="list">\n{lis}\n        </ul>'
    if table:
        rows = "\n".join(f'            <tr><th scope="row">{r}</th><td></td><td></td></tr>' for r in table)
        body += f'''
        <table class="papers-table">
          <caption class="sr-only">Where my important papers are kept</caption>
          <thead><tr><th scope="col">Document</th><th scope="col">Where it is kept</th><th scope="col">Notes</th></tr></thead>
          <tbody>
{rows}
          </tbody>
        </table>'''
    lead = intro or "Print this page and make notes at your own pace. Bring it along to your conversation. This is a preparation aid, not a legal document or personalised advice."
    return head(f"{title} | Fair Cape Finance", f"Printable large-print checklist: {title}.", "documents.html") + f'''
  <main id="main">{page_hero("Printable checklist", h1, lead,
      back=("documents.html", "Back to Documents"),
      extra='''
        <div class="button-row"><button class="button button-gold print-button" type="button">Print checklist</button></div>''')}

    <section class="section">
      <div class="wrap reading printable">
        <p class="print-brand">Fair Cape Finance · {title}</p>
        <div class="cl-fields"><span>Name<i></i></span><span>Date<i></i></span></div>{body}
        <h2 class="cl-head">Other notes &amp; questions</h2>
        <div class="note-line"></div>
        <div class="note-line"></div>
        <div class="note-line"></div>
        <div class="note-line"></div>
        <p class="print-note">Keep completed checklists private. This website does not collect or store anything you write on your printed copy.</p>
        <div class="button-row no-print">
          <button class="button button-sea print-button" type="button">Print checklist</button>
          <a class="button button-line" href="contact.html#book">Book a conversation</a>
        </div>
      </div>
    </section>
  </main>
''' + FOOT

checklists = {
    "conversation-checklist.html": checklist_page("conversation-checklist.html", "Your first conversation", "Your first<br><em>conversation.</em>", [
        ("What matters to me", ["My main goals for the next few years", "What worries me most about my money", "The people I want to look after"]),
        ("Where I am today", ["An overview of my income and regular expenses", "My savings, investments and retirement funds", "Any debts and other financial commitments", "Important changes in my family, work or health"]),
        ("What I'd like to ask", ["Question one", "Question two", "Question three"]),
    ]),
    "bring-checklist.html": checklist_page("bring-checklist.html", "Documents to bring along", "Documents to<br><em>bring along.</em>", [
        (None, ["Your ID document or smart card", "Latest statements for any investments or unit trusts", "Latest statements for retirement funds, retirement annuities or living annuities",
                "Your most recent tax assessment from SARS", "A copy of your current will, if you have one", "Policy schedules for life, disability and funeral cover",
                "Your medical aid details", "A rough list of your monthly expenses", "Any letters or documents you have questions about"]),
    ], intro="Bring whatever you can find. Don't worry if something is missing; we can request most statements on your behalf with your permission."),
    "retirement-checklist.html": checklist_page("retirement-checklist.html", "Planning your retirement", "Planning your<br><em>retirement.</em>", [
        ("The life I'd like", ["When I'd like work to become optional", "Where I'd like to live", "What I'd like to do with my time: travel, family, hobbies", "Help I'd like to give children or grandchildren"]),
        ("My income and costs", ["My expected monthly expenses in retirement", "Income I already expect: pensions, annuities, rental", "Healthcare and medical aid costs", "Large expenses ahead: a car, home repairs, travel"]),
        ("What I have today", ["Retirement funds and retirement annuities", "Living or guaranteed annuities", "Other savings and investments", "Property and other assets"]),
    ]),
    "investment-checklist.html": checklist_page("investment-checklist.html", "Reviewing your investments", "Reviewing your<br><em>investments.</em>", [
        ("For each investment", ["The name of the investment and the company that holds it", "What it is invested in: cash, bonds, property, shares", "What it is for, and when I'll need the money", "Its total yearly cost as a percentage, and in rands", "How it has performed over the past five years"]),
        ("Questions to ask", ["Am I comfortable with the ups and downs?", "Is this still the right home for this money?", "Are there costs or penalties if I change it?"]),
    ]),
    "tax-checklist.html": checklist_page("tax-checklist.html", "Before the tax year ends", "Before the<br><em>tax year ends.</em>", [
        ("Allowances to check before the end of February", ["Tax-free savings contributions made this tax year", "Retirement annuity contributions made this tax year", "Interest earned this year, and where my cash is held", "Any investments or property I plan to sell", "Medical expenses and receipts not covered by medical aid"]),
        ("Paperwork to gather", ["Tax certificates from banks and investment companies (IT3 certificates)", "Retirement annuity contribution certificates", "Medical aid tax certificate", "My SARS tax number"]),
    ], intro="The South African tax year ends on the last day of February. Tick off each item and bring this list to a year-end review. Limits change each year, so we'll check the current figures with you."),
    "will-checklist.html": checklist_page("will-checklist.html", "Preparing to discuss your will", "Preparing to discuss<br><em>your will.</em>", [
        ("My estate", ["A list of my assets: property, investments, policies, vehicles", "A list of my debts and commitments", "Any existing will, and where the original is stored"]),
        ("My wishes", ["The people and causes I would like to provide for", "Who I would like to nominate as executor", "Guardians and arrangements for any minor children", "Life changes since my last will: marriage, divorce, grandchildren"]),
    ]),
    "papers-checklist.html": checklist_page("papers-checklist.html", "Where to find my important papers", "Where to find my<br><em>important papers.</em>", [],
        intro="Fill this in by hand and keep it with your will, or give a copy to someone you trust. Write where things are kept, never passwords or PINs.",
        table=["My will (original)", "ID document and passport", "Marriage certificate or antenuptial contract", "Title deeds", "Life and funeral policies",
               "Retirement funds and annuities", "Investment statements", "Bank accounts", "Medical aid", "SARS tax number",
               "My attorney, executor and adviser", "Funeral wishes", "Online accounts (list only, no passwords)"]),
}

# ---------------------------------------------------------------- CONTACT

BOOKING = f"""
    <section class="booking section" id="book" aria-labelledby="book-title">
      <div class="wrap booking-grid">
        <div class="booking-card">
          <p class="eyebrow">Book a conversation</p>
          <h2 id="book-title">Request your <em>first conversation.</em></h2>
          <p class="booking-intro">Fill in as much or as little as you like. Only the fields marked <strong>required</strong> are needed. We'll contact you to agree a time that suits you.</p>

          <div class="form-banner" id="booking-not-live" role="note">
            <strong>Please note:</strong> online booking isn't switched on yet, so requests can't be sent from this page for now.
          </div>

          <div class="error-summary" id="booking-errors" tabindex="-1" hidden>
            <h3>Please check the highlighted questions</h3>
            <ul></ul>
          </div>

          <form id="booking-form" class="booking-form" method="post" novalidate data-endpoint="">
            <fieldset>
              <legend><span class="step">1</span> About you</legend>
              <div class="field">
                <label for="bk-name">Your full name <span class="req">required</span></label>
                <input id="bk-name" name="name" type="text" autocomplete="name" required aria-describedby="bk-name-err">
                <p class="field-error" id="bk-name-err" hidden>Please tell us your name.</p>
              </div>
              <div class="field-row">
                <div class="field">
                  <label for="bk-phone">Phone number <span class="req">required</span></label>
                  <input id="bk-phone" name="phone" type="tel" autocomplete="tel" inputmode="tel" required aria-describedby="bk-phone-hint bk-phone-err">
                  <p class="hint" id="bk-phone-hint">For example 082 123 4567</p>
                  <p class="field-error" id="bk-phone-err" hidden>Please enter a phone number we can reach you on.</p>
                </div>
                <div class="field">
                  <label for="bk-email">Email address <span class="opt">optional</span></label>
                  <input id="bk-email" name="email" type="email" autocomplete="email" aria-describedby="bk-email-err">
                  <p class="field-error" id="bk-email-err" hidden>Please check your email address, for example name@example.com</p>
                </div>
              </div>
              <div class="field">
                <span class="label" id="bk-contact-label">How should we contact you?</span>
                <div class="choice-row" role="radiogroup" aria-labelledby="bk-contact-label">
                  <label class="choice"><input type="radio" name="contact_by" value="Phone call" checked><span>Phone call</span></label>
                  <label class="choice"><input type="radio" name="contact_by" value="WhatsApp"><span>WhatsApp</span></label>
                  <label class="choice"><input type="radio" name="contact_by" value="Email"><span>Email</span></label>
                </div>
              </div>
            </fieldset>

            <fieldset id="bk-topics" aria-describedby="bk-topics-err">
              <legend><span class="step">2</span> What would you like to talk about? <span class="req">required</span></legend>
              <p class="hint">Choose one or more.</p>
              <div class="topic-grid">
                <label class="topic-choice"><input type="checkbox" name="topics" value="Investment advice" data-topic="investments"><span class="tc-box">{icon("tide")}<strong>Investment advice</strong><small>Investing, reviewing what you hold</small></span></label>
                <label class="topic-choice"><input type="checkbox" name="topics" value="Tax planning" data-topic="tax"><span class="tc-box">{icon("compass")}<strong>Tax planning</strong><small>Allowances, investment and retirement tax</small></span></label>
                <label class="topic-choice"><input type="checkbox" name="topics" value="Wills and estates" data-topic="wills"><span class="tc-box">{icon("anchor")}<strong>Wills &amp; estates</strong><small>Your will, executor, estate</small></span></label>
                <label class="topic-choice"><input type="checkbox" name="topics" value="Retirement planning" data-topic="retirement"><span class="tc-box">{icon("horizon")}<strong>Retirement planning</strong><small>Making savings last, retirement income</small></span></label>
                <label class="topic-choice topic-wide"><input type="checkbox" name="topics" value="Not sure yet" data-topic="unsure"><span class="tc-box">{icon("chat")}<strong>Not sure yet</strong><small>I'd just like to talk things through</small></span></label>
              </div>
              <p class="field-error" id="bk-topics-err" hidden>Please choose at least one topic, or "Not sure yet".</p>
            </fieldset>

            <fieldset>
              <legend><span class="step">3</span> When and how to meet</legend>
              <div class="field">
                <span class="label" id="bk-meet-label">How would you like to meet?</span>
                <div class="choice-row" role="radiogroup" aria-labelledby="bk-meet-label">
                  <label class="choice"><input type="radio" name="meeting" value="At the Pinelands office" checked><span>At our Pinelands office</span></label>
                  <label class="choice"><input type="radio" name="meeting" value="Phone call"><span>By phone</span></label>
                  <label class="choice"><input type="radio" name="meeting" value="Video call"><span>Video call</span></label>
                </div>
              </div>
              <div class="field-row">
                <div class="field">
                  <label for="bk-time">Best time for us to call you</label>
                  <select id="bk-time" name="best_time">
                    <option>Any time</option>
                    <option>Weekday mornings</option>
                    <option>Weekday afternoons</option>
                  </select>
                </div>
                <div class="field">
                  <label for="bk-date">Preferred date <span class="opt">optional</span></label>
                  <input id="bk-date" name="preferred_date" type="date" aria-describedby="bk-date-hint">
                  <p class="hint" id="bk-date-hint">We'll confirm the exact time with you.</p>
                </div>
              </div>
              <div class="field">
                <label for="bk-message">Anything you'd like us to know? <span class="opt">optional</span></label>
                <textarea id="bk-message" name="message" rows="5" aria-describedby="bk-message-hint"></textarea>
                <p class="hint" id="bk-message-hint">Please don't include ID numbers, account numbers or passwords.</p>
              </div>
            </fieldset>

            <div class="hp" aria-hidden="true"><label for="bk-website">Leave this empty</label><input id="bk-website" name="website" type="text" tabindex="-1" autocomplete="off"></div>

            <div class="consent field">
              <label class="consent-choice"><input id="bk-consent" name="consent" type="checkbox" value="yes" required aria-describedby="bk-consent-err">
                <span>I agree that Fair Cape Finance may use these details to contact me about this request, in line with the Protection of Personal Information Act (POPIA). <span class="req">required</span></span></label>
              <p class="field-error" id="bk-consent-err" hidden>Please tick this box so we may contact you.</p>
            </div>

            <div class="form-actions">
              <button type="submit" class="button button-gold button-big">Request my conversation</button>
              <p>Requesting a conversation doesn't commit you to anything.</p>
            </div>
          </form>

          <div class="booking-done" id="booking-done" tabindex="-1" hidden role="status" aria-live="polite">
            <h3 id="booking-done-title"></h3>
            <p id="booking-done-text"></p>
            <button type="button" class="button button-line" id="booking-again">Back to the form</button>
          </div>
        </div>

        <aside class="booking-aside" aria-labelledby="next-title">
          <div class="booking-aside-art" aria-hidden="true">{svgart.vignette("harbour", "-bk")}</div>
          <h2 id="next-title">What happens next</h2>
          <ol class="next-steps" role="list">
            <li><span>1</span><div><strong>We contact you</strong><p>Usually by phone, to agree a day and time that suits you.</p></div></li>
            <li><span>2</span><div><strong>A relaxed first conversation</strong><p>At our Pinelands office, by phone or by video call. Bring your questions.</p></div></li>
            <li><span>3</span><div><strong>Clear next steps</strong><p>You leave knowing your options and what they would cost. No obligation.</p></div></li>
          </ol>
          <a class="text-link" href="conversation-checklist.html">Prepare with our checklist</a>
        </aside>
      </div>
    </section>"""

contact = head("Contact | Fair Cape Finance",
               "Drop anchor for a conversation with Fair Cape Finance at Howard Centre, Pinelands, Cape Town.",
               "contact.html") + f'''
  <main id="main">{page_hero("Contact Fair Cape Finance",
      "Drop anchor.<br><em>Let's talk.</em>",
      "Book a conversation about investments, tax, your will or retirement. Fill in the short form below and we'll contact you to agree a time.", art="lighthouse",
      extra='''
        <div class="topic-links">
          <a class="button button-gold" href="#book">Book a conversation</a>
          <a class="button button-ghost" href="#office">Find our office</a>
        </div>''')}
{BOOKING}
    {wave_band("sand-to-foam")}
{OFFICE}
    {wave_band("foam-to-deep")}
{CONTACT.replace('<a class="text-link" href="contact.html#office">', '<a class="text-link" href="#office">')}
    {wave_band("to-foam")}
{cta("While you're <em>in harbour.</em>", "Explore a guide, or print a checklist to prepare for your first conversation.",
     [("Visit the chart room", "learn.html", "button-sea"), ("View documents", "documents.html", "button-line")])}
  </main>
''' + FOOT


def service_block(sid, kicker, title, vg, intro, questions, extra, cta):
    qs = "\n".join(f"          <li>{q}</li>" for q in questions)
    return f'''
    <section class="svc section" id="{sid}" aria-labelledby="{sid}-title">
      <div class="wrap svc-grid">
        <div class="svc-art reveal"><span class="port-art-wrap">{svgart.vignette(vg)}</span></div>
        <div class="svc-copy reveal reveal-d1">
          <p class="eyebrow">{kicker}</p>
          <h2 id="{sid}-title">{title}</h2>
          <p class="lead">{intro}</p>
          <h3>Questions we'll help you answer</h3>
          <ul class="tick-list" role="list">
{qs}
          </ul>{extra}
          <div class="button-row">
            <a class="button button-gold" href="contact.html?topic={sid}#book">{cta}</a>
          </div>
        </div>
      </div>
    </section>'''

services = head("Services | Fair Cape Finance",
                "Investment advice, tax planning, wills and estates, and retirement planning in plain language, from Fair Cape Finance in Pinelands, Cape Town.",
                "services.html") + f'''
  <main id="main">{page_hero("Our services",
      "Honest advice for<br><em>every leg of the voyage.</em>",
      "Investment advice, tax planning, wills and estates, and retirement planning, explained in plain language with every cost in clear view.",
      extra='''
        <div class="topic-links">
          <a class="button button-gold" href="#investments">Investments</a>
          <a class="button button-ghost" href="#tax">Tax</a>
          <a class="button button-ghost" href="#wills">Wills &amp; estates</a>
          <a class="button button-ghost" href="#retirement">Retirement</a>
        </div>''')}
{service_block("investments", "Investment advice · Set a course for growth", "Investing with <em>your eyes open.</em>", "invest",
    "Whether you're investing a lump sum, saving every month or reviewing investments you already have, we'll help you understand your options: what you're invested in, how much risk you're taking, and what it all costs.",
    ["What am I invested in today, and why?", "How much risk am I comfortable with, at this stage of life?", "What do my investments cost me each year, in rands?", "Is my money actually working towards my goals?"],
    '''
          <p class="svc-note">Read our short guide, <a class="text-link" href="investing.html">understanding your investments</a>, or our latest view in <a class="text-link" href="articles.html">the Logbook</a>.</p>''', "Talk to us about investing")}
    {wave_band("to-sand")}
    <div class="svc-alt">
{service_block("tax", "Tax planning · Keep more wind in your sails", "Keep more of <em>what you've earned.</em>", "tax",
    "Tax touches your income, your investments, your retirement savings and, eventually, your estate. We'll help you see where it applies and make sensible use of the allowances available to you.",
    ["Am I making good use of tax-free savings and retirement allowances?", "How are my investments taxed?", "What tax applies when I retire or start drawing an income?", "How could tax affect what I leave behind?"],
    '''
          <p class="svc-note">Tax rules change every year. Advice is always checked against the current rules from <a class="text-link" href="https://www.sars.gov.za/" target="_blank" rel="noopener">SARS (opens in a new tab)</a>. Start with our guide, <a class="text-link" href="tax.html">tax and your savings</a>.</p>''',
    "Talk to us about tax")}
    </div>
    {wave_band("sand-to-foam")}
{service_block("wills", "Wills &amp; estates · Safe harbour", "Clear wishes. <em>A calmer passage for loved ones.</em>", "harbour",
    "A valid, up-to-date will gives your wishes a voice. Without one, South Africa's intestate succession rules decide who inherits. We'll help you think through your estate and what to discuss when your will is drawn up.",
    ["Is my current will still valid and up to date?", "Who should I nominate as executor?", "How will my estate be shared, and what will it cost to wind up?", "What arrangements do I need for children or dependants?"],
    '''
          <p class="svc-note">Read our short guide, <a class="text-link" href="wills.html">why your will matters</a>, or print the <a class="text-link" href="will-checklist.html">will preparation checklist</a>.</p>''',
    "Talk to us about your will")}
    {wave_band("to-sand")}
    <div class="svc-alt">
{service_block("retirement", "Retirement planning · The next horizon", "Turn your savings into <em>a dependable income.</em>", "horizon",
    "Retirement can last thirty years or more. We'll help you work out what you'll need, how to make your savings last, and how to draw an income you can rely on, without unpleasant surprises.",
    ["When could work become optional for me?", "Will my savings last as long as I do?", "How should I draw an income in retirement?", "How do inflation and healthcare costs change the picture?"],
    '''
          <p class="svc-note">Start with our guide, <a class="text-link" href="retirement.html">thinking about retirement</a>.</p>''',
    "Talk to us about retirement")}
    </div>
    {wave_band("sand-to-foam")}

    <section class="section">
      <div class="wrap">
        <div class="placeholder-card reveal">
          <p class="eyebrow">Licensing &amp; disclosures</p>
          <h3>Regulatory details, in plain view</h3>
          <p>Fair Cape Finance's licensing details (including its FSP number), the products and services it is authorised to advise on, and how fees are charged will be published here once confirmed. You should always be able to see these before you receive advice.</p>
        </div>
      </div>
    </section>
{cta("Ready to <em>cast off?</em>", "Start with one honest conversation about whatever matters most to you.",
     [("Book your first conversation", "contact.html#book", "button-gold button-big"), ("Prepare with our checklist", "conversation-checklist.html", "button-line")])}
  </main>
''' + FOOT

pages = {
    "index.html": home, "services.html": services, "about.html": about, "learn.html": learn,
    "articles.html": articles_index, "documents.html": documents, "contact.html": contact,
    **guide_pages, **article_pages, **checklists,
}
for name, html in pages.items():
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(html)
    print("wrote", name, len(html))
