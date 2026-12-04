#!/usr/bin/env python3
"""Generate the Slowverb static site into dist/ from content JSON."""

import argparse
import json
import shutil
from html import escape
from pathlib import Path
from string import Template

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "content"
ORIGINALS = ROOT / "media" / "originals"
WEB = ROOT / "media" / "web"
DIST = ROOT / "dist"
TEMPLATE = Template((ROOT / "src" / "templates" / "base.html").read_text())
# Empty for a custom-domain root. "/slowverb-website" for the github.io project site.
BASE = ""


def prefix(path):
    """Prefix an in-site path. External and already-prefixed URLs are left alone."""
    if not path or not str(path).startswith("/") or str(path).startswith("//"):
        return path
    base = BASE.rstrip("/")
    if not base:
        return path
    if path == base or path.startswith(base + "/"):
        return path
    return base + path

WEB_IMAGES = {
    "hero.jpg": ("hero.png", 2200, "JPEG"),
    "pkg-guitar.jpg": ("pkg-guitar.jpg", 800, "JPEG"),
    "pkg-tree.jpg": ("pkg-tree.jpg", 1600, "JPEG"),
    "pkg-indoor.jpg": ("pkg-indoor.jpg", 1800, "JPEG"),
    "pav-cafe.jpg": ("pav-cafe.jpg", 1600, "JPEG"),
    "pav-interior.jpg": ("pav-interior.jpg", 1800, "JPEG"),
    "pav-logo.png": ("pav-logo.png", 1920, "PNG"),
    "logo.png": ("logo-invoice.png", 205, "PNG"),
    "favicon.png": ("favicon-light.png", 200, "PNG"),
}


def load(name):
    return json.loads((CONTENT / name).read_text())


def e(value):
    return escape(value if value is not None else "", quote=True)


def optimise():
    WEB.mkdir(parents=True, exist_ok=True)
    for dest, (src, width, kind) in WEB_IMAGES.items():
        target = WEB / dest
        image = Image.open(ORIGINALS / src)
        if image.mode not in ("RGB", "RGBA"):
            image = image.convert("RGBA" if kind == "PNG" else "RGB")
        if image.width > width:
            height = round(image.height * (width / image.width))
            image = image.resize((width, height), Image.Resampling.LANCZOS)
        if kind == "JPEG":
            if image.mode != "RGB":
                image = image.convert("RGB")
            quality = 92 if dest == "hero.jpg" else 82
            image.save(target, "JPEG", quality=quality, optimize=True)
        else:
            image.save(target, "PNG", optimize=True)
    for video in ("landing-page.mp4", "services-djing.mp4"):
        shutil.copy2(ORIGINALS / video, WEB / video)


def copy_assets():
    assets = DIST / "assets"
    if assets.exists():
        shutil.rmtree(assets)
    shutil.copytree(WEB, assets / "img")
    for video in ("landing-page.mp4", "services-djing.mp4"):
        target = assets / "video"
        target.mkdir(parents=True, exist_ok=True)
        shutil.copy2(WEB / video, target / video)
    shutil.copytree(ROOT / "src" / "fonts", assets / "fonts")
    (assets / "css").mkdir(parents=True, exist_ok=True)
    shutil.copy2(ROOT / "src" / "css" / "site.css", assets / "css" / "site.css")
    (assets / "js").mkdir(parents=True, exist_ok=True)
    shutil.copy2(ROOT / "src" / "js" / "site.js", assets / "js" / "site.js")
    # Images were copied into assets/img including mp4s from WEB. Move videos out of img.
    for video in ("landing-page.mp4", "services-djing.mp4"):
        stray = assets / "img" / video
        if stray.exists():
            stray.unlink()


def header(site, current):
    pills = []
    for item in site["headerNav"]:
        current_attr = ' aria-current="page"' if item["href"] == current else ""
        pills.append(f'<li><a href="{e(prefix(item["href"]))}"{current_attr}>{e(item["label"])}</a></li>')
    return f'''<header class="site-header">
      <button class="menu-toggle" type="button" aria-expanded="false" aria-label="Open menu"><span></span><span></span></button>
      <ul class="nav-pills">{''.join(pills)}</ul>
      <div class="lang" aria-hidden="true"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.8 3.8 6 3.8 9s-1.3 6.2-3.8 9c-2.5-2.8-3.8-6-3.8-9s1.3-6.2 3.8-9z"/></svg> English</div>
    </header>'''


def footer(site):
    links = "".join(
        f'<a href="{e(prefix(item["href"]))}">{e(item["label"])}</a>' for item in site["footerNav"]
    )
    slogan = site["footerSlogan"]
    return f'''<footer class="site-footer">
      <a class="wordmark" href="{e(prefix("/home"))}">Slowverb</a>
      <nav class="footer-nav" aria-label="Footer">{links}</nav>
      <div class="footer-slogan">
        <div class="f1">{e(slogan["line1"])}</div>
        <div class="f2">{e(slogan["line2"])}</div>
      </div>
    </footer>'''


def social_icons(site):
    paths = {
        "Instagram": '<svg viewBox="0 0 24 24"><path d="M7 3h10a4 4 0 0 1 4 4v10a4 4 0 0 1-4 4H7a4 4 0 0 1-4-4V7a4 4 0 0 1 4-4zm5 4.5A4.5 4.5 0 1 0 16.5 12 4.5 4.5 0 0 0 12 7.5zm6.2-.9a1.1 1.1 0 1 0 1.1 1.1 1.1 1.1 0 0 0-1.1-1.1zM12 9.2A2.8 2.8 0 1 1 9.2 12 2.8 2.8 0 0 1 12 9.2z"/></svg>',
        "Facebook": '<svg viewBox="0 0 24 24"><path d="M14 9h3V6h-3c-2.2 0-4 1.8-4 4v2H8v3h2v7h3v-7h2.6l.4-3H13v-2c0-.6.4-1 1-1z"/></svg>',
        "TikTok": '<svg viewBox="0 0 24 24"><path d="M14 3h2.2a5.2 5.2 0 0 0 3.8 3.6v2.3a7.4 7.4 0 0 1-3.8-1.1v6.7A6.5 6.5 0 1 1 11 8.1v2.5a4 4 0 1 0 2.8 3.8V3z"/></svg>',
        "YouTube": '<svg viewBox="0 0 24 24"><path d="M23 12.2s0-3.2-.4-4.6a3 3 0 0 0-2.1-2.1C18.9 5 12 5 12 5s-6.9 0-8.5.5a3 3 0 0 0-2.1 2.1C1 9 1 12.2 1 12.2s0 3.2.4 4.6a3 3 0 0 0 2.1 2.1C5.1 19.4 12 19.4 12 19.4s6.9 0 8.5-.5a3 3 0 0 0 2.1-2.1c.4-1.4.4-4.6.4-4.6zM9.8 15.5v-6.6l6.2 3.3z"/></svg>',
    }
    links = []
    for item in site["social"]:
        links.append(f'<a href="{e(item["href"])}" aria-label="{e(item["name"])}">{paths[item["name"]]}</a>')
    return f'<div class="socials">{"".join(links)}</div>'


def step_icon(name):
    if name == "people":
        return '<svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="#7eb0c8" stroke-width="1.6"><circle cx="9" cy="8" r="2.2"/><circle cx="15" cy="9" r="1.8"/><path d="M4.5 18c.6-2.4 2.4-3.6 4.5-3.6S13 15.6 13.6 18M13 18c.3-1.8 1.5-2.8 3.2-2.8 1.6 0 2.7.9 3.2 2.8"/></svg>'
    if name == "ring":
        return '<svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="#f3e6d8" stroke-width="1.6"><circle cx="12" cy="14" r="5"/><path d="M12 9V4.5M10.2 5.2l1.8-1.4 1.8 1.4"/></svg>'
    return '<svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="#e9ceb0" stroke-width="1.6"><path d="M8 10c0-3 2-5 4-5s4 2 4 5c2 0 3 2 2 4H6c-1-2 0-4 2-4z"/><path d="M9 14c.3 2 1.4 4 3 4s2.7-2 3-4"/></svg>'


def enquiry_form(contact):
    return f'''<div class="form-wrap"><form id="sv-form" class="sv-form" action="{e(contact["action"])}" method="POST" data-redirect="{e(prefix(contact["redirect"]))}">
      <div class="sv-hp" aria-hidden="true"><label for="sv_website">Website</label><input id="sv_website" name="website" type="text" data-honeypot autocomplete="off" tabindex="-1"></div>
      <input type="hidden" data-started name="sv_started" value="">
      <div class="sv-grid sv-two">
        <div class="sv-field"><label for="firstName">First Name <span>*</span></label><input id="firstName" name="First Name" type="text" placeholder="Enter your first name" required></div>
        <div class="sv-field"><label for="lastName">Last Name <span>*</span></label><input id="lastName" name="Last Name" type="text" placeholder="Enter your last name e.g Smith" required></div>
      </div>
      <div class="sv-field"><label for="partnerName">Partner name</label><input id="partnerName" name="Partner Name" type="text" placeholder="If applicable"></div>
      <div class="sv-field"><label for="email">Email <span>*</span></label><input id="email" name="Email" type="email" data-email placeholder="Enter your email" required></div>
      <div class="sv-field"><label for="emailConfirm">Confirm Email <span>*</span></label><input id="emailConfirm" name="emailConfirm" type="email" data-email-confirm placeholder="Re-enter your email" required><small class="sv-error" data-email-error aria-live="polite"></small></div>
      <div class="sv-grid sv-two">
        <div class="sv-field"><label for="phone">Phone</label><input id="phone" name="Phone" type="tel" placeholder="Enter your phone"></div>
        <div class="sv-field"><label for="town">Where are you from?</label><input id="town" name="Town" type="text" placeholder="Enter your town"></div>
      </div>
      <div class="sv-field"><label for="eventType">Event Type <span>*</span></label><select id="eventType" name="Event Type" required><option value="" disabled selected>Select Event Type</option><option>Wedding</option><option>Engagement</option><option>Corporate</option><option>Birthday</option><option>Other</option></select></div>
      <div class="sv-field"><label for="eventDate">Event Date</label><input id="eventDate" name="Event Date" type="date"></div>
      <div class="sv-field"><label for="location">Event Location <span>*</span></label><input id="location" name="Event Location" type="text" placeholder="Enter venue/event location" required></div>
      <div class="sv-field"><label for="referredByName">Did someone send you our way?</label><input id="referredByName" name="Referred By Name" type="text" placeholder="Referrer's name"></div>
      <div class="sv-field"><label for="referredByEmail">Referrer's Email</label><input id="referredByEmail" name="Referred By Email" data-referred-email type="email" placeholder="If known"></div>
      <div class="sv-field"><label for="details">Tell me a little about your event and what you want from us. <span>*</span></label><textarea id="details" name="Event Details" placeholder="Let’s boogie." required></textarea></div>
      <div class="sv-field"><label for="song">What’s your fav song right this minute <span>*</span></label><input id="song" name="Fav Song" type="text" placeholder="Enter your message" required></div>
      <input type="hidden" name="_subject" value="{e(contact["subject"])}">
      <input type="hidden" name="Form Type" value="{e(contact["formType"])}">
      <input class="gotcha" type="text" name="_gotcha" tabindex="-1" autocomplete="off">
      <input type="hidden" name="_redirect" value="{e(prefix(contact["redirect"]))}">
      <button class="sv-btn" type="submit">{e(contact["submit"])}</button>
    </form></div>'''


def referral_form(page):
    return f'''<form id="sv-referral-form" class="sv-form" action="{e(page["action"])}" method="POST" data-redirect="{e(prefix(page["redirect"]))}">
      <div class="sv-hp" aria-hidden="true"><label for="sv_ref_website">Website</label><input id="sv_ref_website" name="website" type="text" data-honeypot autocomplete="off" tabindex="-1"></div>
      <input type="hidden" data-started name="sv_started" value="">
      <div class="sv-grid sv-two">
        <div class="sv-field"><label for="referrerName">Your Name <span>*</span></label><input id="referrerName" name="Referrer Name" type="text" placeholder="Enter your full name" required></div>
        <div class="sv-field"><label for="referrerEmail">Your Email <span>*</span></label><input id="referrerEmail" name="Referrer Email" type="email" placeholder="Enter your email" required></div>
      </div>
      <div class="sv-field"><label for="coupleNames">Couple's Names <span>*</span></label><input id="coupleNames" name="Couple Names" type="text" placeholder="Enter the couple's names" required></div>
      <div class="sv-field"><label for="coupleEmail">Couple's Email</label><input id="coupleEmail" name="Couple Email" type="email" placeholder="If known"></div>
      <div class="sv-grid sv-two">
        <div class="sv-field"><label for="weddingDate">Wedding Date</label><input id="weddingDate" name="Wedding Date" type="date"></div>
        <div class="sv-field"><label for="venue">Wedding Venue</label><input id="venue" name="Wedding Venue" type="text" placeholder="If known"></div>
      </div>
      <div class="sv-field"><label for="relationship">How do you know them?</label><select id="relationship" name="Relationship to Couple"><option value="" disabled selected>Select an option</option><option>Friend</option><option>Family</option><option>Work</option><option>Wedding guest</option><option>Other</option></select></div>
      <div class="sv-field"><label for="notes">Anything else you'd like us to know?</label><textarea id="notes" name="Referral Notes" placeholder="Optional"></textarea></div>
      <input type="hidden" name="_subject" value="{e(page["subject"])}">
      <input type="hidden" name="Form Type" value="{e(page["formType"])}">
      <input class="gotcha" type="text" name="_gotcha" tabindex="-1" autocomplete="off">
      <input type="hidden" name="_redirect" value="{e(prefix(page["redirect"]))}">
      <button class="sv-btn" type="submit">{e(page["submit"])}</button>
    </form>'''


def package_card(block):
    offer = []
    for item in block["offer"]:
        joiner = ": " if block["title"].startswith("The Golden") or item["label"] != "Slowverb Duo" else " - "
        if item["label"] == "Dancefloor DJ":
            joiner = " – "
        if item["label"] == "Slowverb Duo" and not block["title"].startswith("The Golden"):
            joiner = " - "
        offer.append(f'<p><strong>{e(item["label"])}{joiner}</strong>{e(item["text"])}</p>')
    includes = "".join(f"<p>{e(line)}</p>" for line in block["includes"])
    side = "img-right" if block["imageSide"] == "right" else "img-left"
    return f'''<section class="package {side}">
      <div class="package-copy">
        <h3>{e(block["title"])}</h3>
        <div class="card card-{e(block["card"])}">
          <p class="lead">{e(block["lead"])}</p>
          <p class="label">{e(block["offerLabel"])}</p>
          {''.join(offer)}
          <p class="label">{e(block["includesLabel"])}</p>
          {includes}
        </div>
      </div>
      <div class="split-media"><img src="{e(prefix("/assets/img/" + block["image"]))}" alt="{e(block["alt"])}"></div>
    </section>'''


def home_page(home, testimonials):
    paragraphs = "".join(f"<p>{e(p)}</p>" for p in home["intro"]["paragraphs"])
    slides = []
    for item in testimonials["items"]:
        slides.append(
            f'<blockquote class="quote-slide"><p>{e(item["quote"])}</p><cite>{e(item["name"])}</cite></blockquote>'
        )
    button = home["intro"]["button"]
    video = home["video"]
    return f'''<section class="hero">
      <img src="{e(prefix("/assets/img/" + home["hero"]["image"]))}" alt="{e(home["hero"]["alt"])}">
      <h2>{e(home["hero"]["heading"])}</h2>
    </section>
    <section class="intro">
      <p class="slogan-serif">{e(home["intro"]["line1"])}</p>
      <p class="slogan-sans">{e(home["intro"]["line2"])}</p>
      {paragraphs}
      <a class="btn" href="{e(prefix(button["href"]))}">{e(button["label"])}</a>
    </section>
    <section class="video-band">
      <video autoplay muted loop playsinline poster="{e(prefix("/assets/img/landing-poster.jpg"))}">
        <source src="{e(prefix("/assets/video/" + video["file"]))}" type="video/mp4">
      </video>
      <h3>{e(video["heading"])}</h3>
      <a class="btn" href="{e(prefix(video["button"]["href"]))}">{e(video["button"]["label"])}</a>
    </section>
    <section class="quotes" data-quotes>
      <button class="quote-btn" type="button" data-prev aria-label="Previous">‹</button>
      <div>{''.join(slides)}</div>
      <button class="quote-btn" type="button" data-next aria-label="Next">›</button>
    </section>'''


def packages_page(page):
    intro = "".join(f"<p>{e(p)}</p>" for p in page["intro"])
    style_ps = "".join(f"<p>{e(p)}</p>" for p in page["style"]["paragraphs"])
    faq = []
    for item in page["faq"]:
        faq.append(
            f'<div class="acc"><button type="button" aria-expanded="false">{e(item["q"])}</button><div class="panel"><p>{e(item["a"])}</p></div></div>'
        )
    video = page["video"]
    return f'''<h4 class="page-kicker">{e(page["kicker"])}</h4>
    <div class="lede">{intro}</div>
    <section class="split split-music">
      <div class="split-media"><img src="{e(prefix("/assets/img/" + page["style"]["image"]))}" alt="{e(page["style"]["alt"])}"></div>
      <div class="split-copy"><h3>{e(page["style"]["title"])}</h3>{style_ps}</div>
    </section>
    {package_card(page["golden"])}
    {package_card(page["full"])}
    <section class="video-band dj">
      <video autoplay muted loop playsinline poster="{e(prefix("/assets/img/dj-poster.jpg"))}">
        <source src="{e(prefix("/assets/video/" + video["file"]))}" type="video/mp4">
      </video>
      <a class="btn" href="{e(prefix(video["button"]["href"]))}">{e(video["button"]["label"])}</a>
    </section>
    <section class="faq"><h2>{e(page["faqTitle"])}</h2>{''.join(faq)}</section>'''


def listen_page(page):
    frames = []
    for video in page["videos"]:
        src = f"https://www.youtube-nocookie.com/embed/{video['id']}"
        frames.append(
            f'<div class="video-frame"><iframe src="{src}" title="{e(video["title"])}" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen loading="lazy"></iframe></div>'
        )
    return f'''<div class="listen-head"><h3>{e(page["kicker"])}</h3><h2>{e(page["heading"])}</h2></div>
    <div class="videos">{''.join(frames)}</div>'''


def contact_page(page):
    return f'''<h3 class="contact-kicker">{e(page["kicker"])}</h3>
    <h3 class="music-line">{page["headingHtml"]}</h3>
    {enquiry_form(page)}'''


def referral_page(page):
    steps = "".join(
        f'<div class="step">{step_icon(step["icon"])}<strong>{e(step["title"])}</strong><span>{e(step["text"])}</span></div>'
        for step in page["how"]["steps"]
    )
    subs = "".join(f"<p>{e(line)}</p>" for line in page["subhead"])
    partner = page["partner"]
    return f'''<section class="refer-hero"><h3>{e(page["heading"])}</h3>{subs}</section>
    <section class="how">
      <div class="how-copy"><h2>{e(page["how"]["title"])}</h2>{steps}</div>
      <div class="split-media"><img src="{e(prefix("/assets/img/" + page["how"]["image"]))}" alt="{e(page["how"]["alt"])}"></div>
    </section>
    <section class="partner">
      <div>{referral_form(page)}</div>
      <div class="partner-copy">
        <p>{e(partner["text"])}</p>
        <p><a href="{e(partner["link"])}">{e(partner["linkLabel"])}</a></p>
        <img src="{e(prefix("/assets/img/" + partner["logo"]))}" alt="{e(partner["logoAlt"])}">
      </div>
    </section>
    <div class="wide-photo"><img src="{e(prefix("/assets/img/" + partner["photo"]))}" alt="{e(partner["photoAlt"])}"></div>'''


def thanks_page(page, playlist, site):
    note = f'<p>{e(page["note"])}</p>' if page.get("note") else ""
    social = social_icons(site) if page.get("showSocial") else ""
    return f'''<section class="thanks">
      <div class="thanks-copy"><p>{e(page["message"])}</p>{note}{social}</div>
      <div class="spotify"><iframe title="{e(playlist["title"])}" src="https://open.spotify.com/embed/playlist/{e(playlist["id"])}?utm_source=generator" loading="lazy" allow="autoplay; clipboard-write; encrypted-media; fullscreen; picture-in-picture"></iframe></div>
    </section>'''


def image_host(page):
    imgs = "".join(
        f'<img src="{e(prefix("/assets/img/" + img["file"]))}" alt="{e(img["alt"])}" width="205" height="205">'
        for img in page["images"]
    )
    return f'<div class="logos">{imgs}</div>'


def render(site, page, content, current_path):
    description = page.get("description") or ""
    meta = f'<meta name="description" content="{e(description)}">' if description else ""
    og_desc = f'<meta property="og:description" content="{e(description)}">' if description else ""
    tw_desc = f'<meta name="twitter:description" content="{e(description)}">' if description else ""
    robots = '<meta name="robots" content="noindex, nofollow">' if BASE else ""
    html = TEMPLATE.safe_substitute(
        title=e(page["title"]),
        robots=robots,
        meta_description=meta,
        og_description=og_desc,
        twitter_description=tw_desc,
        canonical=e(page["canonical"]),
        og_image=e(prefix("/assets/img/hero.jpg")),
        favicon=e(prefix("/assets/img/favicon.png")),
        stylesheet=e(prefix("/assets/css/site.css")),
        script=e(prefix("/assets/js/site.js")),
        header=header(site, current_path if current_path != "/home" else "/"),
        footer=footer(site),
        content=content,
    )
    return html


def write_page(rel, html):
    if rel in ("", "/"):
        path = DIST / "index.html"
    else:
        path = DIST / rel.strip("/") / "index.html"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(html)


def sitemap(urls):
    body = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for loc in urls:
        body.append(f"  <url><loc>{loc}</loc></url>")
    body.append("</urlset>")
    (DIST / "sitemap.xml").write_text("\n".join(body) + "\n")
    (DIST / "robots.txt").write_text(
        "User-agent: *\nAllow: /\n\nSitemap: https://www.slowverb.com.au/sitemap.xml\n"
    )


def main():
    global BASE
    parser = argparse.ArgumentParser(description="Build the Slowverb static site into dist/.")
    parser.add_argument(
        "--base",
        default="",
        help="URL prefix for links and assets. Example: /slowverb-website. "
        "Omit this for a root-relative build used on the custom domain.",
    )
    args = parser.parse_args()
    BASE = (args.base or "").strip().rstrip("/")
    if BASE and not BASE.startswith("/"):
        BASE = "/" + BASE
    optimise()
    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir()
    copy_assets()
    site = load("site.json")
    home = load("home.json")
    testimonials = load("testimonials.json")
    packages = load("packages.json")
    listen = load("listen.json")
    contact = load("contact.json")
    referral = load("referral.json")
    thanks = load("thanks.json")
    utility = load("utility.json")

    pages = {
        "/": (home, home_page(home, testimonials)),
        "/home": (home, home_page(home, testimonials)),
        "/packages": (packages, packages_page(packages)),
        "/listen": (listen, listen_page(listen)),
        "/contact": (contact, contact_page(contact)),
        "/refer-a-couple": (referral, referral_page(referral)),
        "/thanks": (thanks["enquiry"], thanks_page(thanks["enquiry"], thanks["playlist"], site)),
        "/referral-thanks": (thanks["referral"], thanks_page(thanks["referral"], thanks["playlist"], site)),
        "/image-host": (utility["imageHost"], image_host(utility["imageHost"])),
        "/new-page": (utility["newPage"], '<div class="empty-page"></div>'),
    }
    for path, (meta, content) in pages.items():
        write_page(path, render(site, meta, content, path))
    sitemap(["https://www.slowverb.com.au" + ("" if path == "/" else path) for path in pages])
    print(f"Built {len(pages)} URLs into {DIST}")


if __name__ == "__main__":
    main()
