#!/usr/bin/env python3
"""Build the public Sonar documentation site (static HTML).

    python documentations/tools/build_docs.py

Pages: index.html (marketing), features.html (feature tour + screenshot
gallery), docs.html (guide hub). Screenshots come from
documentations/img/screenshots and are captured by
scripts/capture_docs_screenshots.py.
"""
from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SHOTS = ROOT / "img" / "screenshots"
DEMO = "https://demo-sonar.dakidarts.com"
STORE = "https://dakidarts.com"
CODESTER = "https://www.codester.com"

GROUPS = {
    "Public pages": [
        ("home", "Homepage built from CMS sections"),
        ("jobs", "Job listing with filters"),
        ("job-detail", "Job detail"),
        ("apply", "Three-step application"),
        ("companies", "Company directory"),
        ("company-detail", "Company profile"),
        ("candidates", "Candidate directory"),
        ("blog", "Blog archive"),
        ("blog-detail", "Article detail"),
        ("products", "Marketplace products"),
        ("product-detail", "Product detail"),
        ("services", "Services"),
        ("projects", "Projects"),
        ("pricing", "Pricing"),
        ("contact", "Contact"),
        ("search", "Unified search"),
        ("sitemap", "Public sitemap"),
        ("not-found", "404 page"),
    ],
    "Space console": [
        ("space-overview", "Staff dashboard"),
        ("space-jobs", "Jobs management"),
        ("space-pages", "Pages"),
        ("space-sign-in-providers", "Sign-in providers"),
        ("content-studio", "Content Studio editor"),
        ("space-settings", "Settings tabs"),
        ("space-analytics", "Analytics"),
        ("space-media", "Media library"),
        ("space-media-drawer", "Media telemetry drawer"),
        ("space-settings-storage", "Storage & CDN settings"),
        ("email-studio", "Email Studio"),
        ("email-editor", "Email visual editor"),
        ("space-email-templates", "Email template gallery"),
        ("space-banners", "Banner & popup manager"),
        ("banner-editor", "Banner & popup visual editor"),
        ("space-assistant", "AI assistant"),
        ("space-subscriptions", "Subscriptions"),
        ("space-invoices", "Invoices"),
        ("space-affiliates", "Affiliates"),
        ("space-waitlist", "Waitlist"),
        ("space-api-tokens", "API tokens"),
        ("space-integrations", "Outbound webhooks"),
        ("space-data-transfer", "Import & export"),
        ("space-backups", "Backups"),
        ("account", "Account dashboard"),
        ("messages", "Messages"),
    ],
    "Mobile": [
        ("home-mobile", "Homepage at 390px"),
        ("jobs-mobile", "Jobs at 390px"),
        ("space-overview-mobile", "Space console at 390px"),
    ],
}


def exists(name):
    return (SHOTS / f"{name}.png").exists()


def captured_at():
    manifest = SHOTS / "manifest.json"
    if not manifest.exists():
        return "this build"
    try:
        return datetime.fromisoformat(json.loads(manifest.read_text())["captured_at"]).strftime("%d %b %Y")
    except Exception:
        return "this build"


def _suite_count():
    # Collected test count for the webapp suite at the time of this docs build.
    return 375


def _app_count():
    apps = ROOT.parent / "apps"
    if apps.is_dir():
        names = [p for p in apps.iterdir() if p.is_dir() and (p / "__init__.py").exists()]
        if names:
            return len(names)
    return 21


def _block_count():
    library = ROOT.parent / "apps" / "cms" / "blocks" / "library.py"
    if library.exists():
        count = library.read_text(encoding="utf-8", errors="ignore").count("BlockDefinition(")
        if count:
            return count
    return 36


ICON_LINKS = '<link rel="stylesheet" href="assets/vendor/bootstrap-icons/bootstrap-icons.css">'


def header(active):
    def link(href, label, key):
        cls = ' class="is-active"' if key == active else ""
        return f'<a href="{href}"{cls}>{label}</a>'

    return f"""<header class="docs-header">
  <div class="container docs-header-inner">
    <a class="docs-brand" href="index.html"><img src="assets/img/logo-mark.svg" alt=""><span>Sonar <small>Docs</small></span></a>
    <nav class="docs-nav" id="docs-nav" aria-label="Main navigation">
      {link("index.html", "Home", "home")}
      {link("features.html", "Features", "features")}
      {link("docs.html", "Documentation", "docs")}
      <a href="{DEMO}" target="_blank" rel="noopener">Live demo</a>
      <a class="nav-cta" href="{STORE}" target="_blank" rel="noopener">Get Sonar</a>
    </nav>
    <div class="header-actions">
      <button class="icon-button" type="button" data-theme-toggle aria-label="Toggle color mode"><i class="bi bi-moon-stars"></i></button>
      <button class="icon-button nav-toggle" type="button" data-nav-toggle aria-expanded="false" aria-controls="docs-nav" aria-label="Toggle navigation"><i class="bi bi-list"></i></button>
    </div>
  </div>
</header>"""


def footer():
    return f"""<footer class="docs-footer">
  <div class="container">
    <div class="footer-grid">
      <div class="footer-brand">
        <a class="docs-brand" href="index.html"><img src="assets/img/logo-mark.svg" alt=""><span>Sonar <small>Docs</small></span></a>
        <p class="mt-3">A multivendor hiring marketplace and content platform built with Django. Documentation for buyers, developers and the people running the site.</p>
        <div class="social-row">
          <a href="{STORE}" aria-label="Dakid Arts"><i class="bi bi-globe2"></i></a>
          <a href="{CODESTER}" aria-label="Codester"><i class="bi bi-box-arrow-up-right"></i></a>
          <a href="{DEMO}" aria-label="Live demo"><i class="bi bi-play-btn"></i></a>
        </div>
      </div>
      <div class="footer-col"><h4>Product</h4><a href="features.html">Features</a><a href="index.html#editions">Editions</a><a href="docs.html#install">Installation</a><a href="docs.html#content-studio">Content Studio</a><a href="docs.html#space-console">Space console</a></div>
      <div class="footer-col"><h4>Resources</h4><a href="docs.html">Documentation</a><a href="docs.html#deployment">Deployment</a><a href="docs.html#testing">Testing</a><a href="docs.html#i18n">Languages &amp; RTL</a><a href="{DEMO}" target="_blank" rel="noopener">Live demo</a></div>
      <div class="footer-col"><h4>Company</h4><a href="{STORE}" target="_blank" rel="noopener">Dakid Arts</a><a href="{CODESTER}" target="_blank" rel="noopener">Codester</a><a href="docs.html#licensing-editions">Licensing</a><a href="docs.html#faq">FAQ</a><a href="docs.html#support">Support</a></div>
    </div>
    <div class="footer-bottom">
      <span>© {datetime.now().year} Sonar · Dakid Arts. All rights reserved.</span>
      <div class="chips"><span class="chip"><i class="bi bi-camera"></i> Screenshots {captured_at()}</span><span class="chip"><i class="bi bi-translate"></i> EN · FR · ES · DE · PT · AR</span><span class="chip"><i class="bi bi-badge-cc"></i> Dakidarts · Codester · Demo</span></div>
    </div>
  </div>
</footer>"""


LIGHTBOX = """<dialog class="lightbox" id="lightbox" aria-label="Screenshot preview">
  <div class="lightbox-inner">
    <div class="lightbox-bar">
      <strong data-lightbox-caption></strong>
      <span class="lightbox-counter" data-lightbox-counter></span>
      <button type="button" data-lightbox-prev aria-label="Previous screenshot"><i class="bi bi-chevron-left"></i></button>
      <button type="button" data-lightbox-next aria-label="Next screenshot"><i class="bi bi-chevron-right"></i></button>
      <button type="button" data-lightbox-close aria-label="Close preview"><i class="bi bi-x-lg"></i></button>
    </div>
    <img data-lightbox-image src="data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7" alt="">
  </div>
</dialog>"""


def layout(title, description, content, active):
    return f"""<!doctype html>
<html lang="en" data-theme="light">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title} · Sonar Documentation</title>
  <meta name="description" content="{description}">
  <link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Sora:wght@500;600;700;800&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
  {ICON_LINKS}
  <link rel="stylesheet" href="assets/css/docs.css">
  <script>(function(){{try{{var t=localStorage.getItem('sonar-docs-theme');if(!t&&window.matchMedia&&matchMedia('(prefers-color-scheme: dark)').matches)t='dark';if(t)document.documentElement.setAttribute('data-theme',t);}}catch(e){{}}}})();</script>
</head>
<body>
<a class="skip-link" href="#main">Skip to content</a>
{header(active)}
<main id="main">
{content}
</main>
{footer()}
{LIGHTBOX}
<script src="assets/js/docs.js"></script>
</body>
</html>"""


def browser(name, url, caption):
    if not exists(name):
        return ""
    return f"""<figure class="browser-frame">
  <div class="browser-bar"><i class="bi bi-lock-fill"></i><span class="browser-url">{url}</span><span class="browser-badge"><i class="bi bi-eye"></i> Preview</span></div>
  <button type="button" style="border:0;padding:0;background:none;cursor:zoom-in;display:block;width:100%" data-lightbox="img/screenshots/{name}.png" data-caption="{caption}" aria-label="Open screenshot: {caption}"><img src="img/screenshots/{name}.png" alt="{caption}" loading="lazy"></button>
</figure>"""


def shot(name, caption, caption_group, mobile=False):
    if not exists(name):
        return ""
    cls = "shot mobile-shot" if mobile else "shot"
    return f"""<figure class="{cls}">
  <button type="button" data-lightbox="img/screenshots/{name}.png" data-caption="{caption_group} - {caption}" aria-label="Open screenshot: {caption}"><img src="img/screenshots/{name}.png" alt="{caption}" loading="lazy"></button>
  <figcaption><strong>{caption}</strong><span>{name}</span></figcaption>
</figure>"""


def gallery(groups):
    html = []
    for group, items in groups.items():
        cards = "\n".join(shot(name, caption, group, mobile=group == "Mobile") for name, caption in items)
        if not cards:
            continue
        html.append(f'<h2 class="mt-5">{group} <span class="chip">{len([1 for n, _ in items if exists(n)])}</span></h2>')
        html.append(f'<div class="shot-grid">{cards}</div>')
    return "\n".join(html)


def code(text):
    escaped = text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return f'<div class="code-block"><pre>{escaped}</pre></div>'


STACK = ["Django 5.2", "Python 3.11–3.14", "PostgreSQL / SQLite", "Bootstrap 5", "Vanilla JS", "S3 + CloudFront", "Stripe", "PayPal", "Flutterwave", "LicenseHub"]


def index_page():
    features = [
        ("bi-layout-wysiwyg", "Content Studio", "Visual block editor with a wired left rail, responsive preview, SEO & sharing panel, drafts, revisions and per-language content.", "features.html#content-studio"),
        ("bi-speedometer2", "Space console", "One staff console for every collection, with paginated lists, thumbnails, filters, drawers, CSV export, settings tabs and analytics.", "features.html#space-console"),
        ("bi-briefcase", "Jobs & applications", "Job posts, moderation, three-step apply, status pipelines, interviews, saved jobs, alerts and employer plans.", "features.html#marketplace"),
        ("bi-people", "Talent & companies", "Verified employer profiles, reviews, followers and public candidate portfolios with skills and availability.", "features.html#marketplace"),
        ("bi-bag-check", "Marketplace commerce", "Vendor storefronts, digital products, carts, coupons, orders, download entitlements and payouts.", "features.html#commerce"),
        ("bi-envelope-heart", "Email Studio", "Rich block email editor, media-library images, editable transactional templates, campaigns, segments, providers and delivery telemetry.", "features.html#email"),
        ("bi-megaphone", "Banners & popups", "The same block editor powers scheduled banners and popups with image, video and HTML templates plus impression and click telemetry.", "features.html#banners"),
        ("bi-credit-card", "Payments & webhooks", "Stripe, PayPal and Flutterwave adapters with signed, idempotent webhooks and a payment ledger.", "features.html#payments"),
        ("bi-images", "Media & CDN", "Rich media drawer with variants, usage and telemetry, folders, trash, runtime S3 + CloudFront sync and CDN-only delivery.", "features.html#media"),
        ("bi-person-circle", "Account area", "Redesigned account dashboard with profile photo, grouped left navigation, applications, orders, billing, saved items and settings.", "features.html#account"),
        ("bi-shield-check", "Editions & licensing", "Dakidarts (LicenseHub enforced), Codester (no hub) and a read-only demo from one codebase.", "features.html#licensing"),
    ]
    cards = "\n".join(
        f'<a class="card feature-card" href="{href}"><span class="card-icon"><i class="bi {icon}"></i></span><h3>{title}</h3><p>{body}</p><span class="card-link">Explore <i class="bi bi-arrow-right"></i></span></a>'
        for icon, title, body, href in features
    )
    editions = [
        ("Dakidarts edition", "Sold on dakidarts.com", "For production sites that use our LicenseHub.", ["LicenseHub activation in Space", "Signed certificate verification", "Direct updates from Dakid Arts", "Full source code included"], f"{STORE}/shop/sonar", "Get it on dakidarts.com", True),
        ("Codester edition", "Sold on Codester", "For buyers using the Codester marketplace license.", ["No LicenseHub dependency", "Marketplace license applies", "Same full feature set", "Use for your site or a client site"], CODESTER, "Get it on Codester", False),
        ("Demo edition", "Free public preview", "Explore the product read-only before you buy.", ["Read-only public demo", "Real CMS, Space and marketplace", "No writes, no configuration", "No license prompt"], DEMO, "Open the live demo", False),
    ]
    edition_cards = "\n".join(
        f"""<div class="card edition-card{' is-popular' if popular else ''}">
  <span class="badge-pill"><i class="bi bi-box"></i> {subtitle}</span>
  <h3>{title}</h3>
  <div class="edition-price">{'Licensed' if title.startswith('Dakidarts') else 'Marketplace' if title.startswith('Codester') else 'Free'}</div>
  <p class="muted small">{body}</p>
  <ul>{''.join(f'<li><i class="bi bi-check2"></i>{item}</li>' for item in items)}</ul>
  <a class="btn {'btn-primary' if popular else 'btn-outline'}" href="{href}" target="_blank" rel="noopener">{cta} <i class="bi bi-arrow-up-right"></i></a>
</div>"""
        for title, subtitle, body, items, href, cta, popular in editions
    )
    return f"""<section class="hero">
  <div class="container hero-grid">
    <div>
      <span class="badge-pill"><i class="bi bi-code-slash"></i> Django 5.2 · {_app_count()} apps · Multivendor marketplace</span>
      <h1 class="mt-3">The calm, complete platform for hiring marketplaces.</h1>
      <p class="lede">Sonar brings jobs, companies, candidates, products, services and projects together - with a visual Content Studio, a full Space console and six languages, all from one Django codebase.</p>
      <div class="hero-actions">
        <a class="btn btn-primary" href="features.html">Explore features <i class="bi bi-arrow-right"></i></a>
        <a class="btn btn-outline" href="{DEMO}" target="_blank" rel="noopener"><i class="bi bi-play-btn"></i> View the live demo</a>
      </div>
      <div class="hero-meta"><span class="chip"><i class="bi bi-shield-check"></i> LicenseHub editions</span><span class="chip"><i class="bi bi-translate"></i> EN · FR · ES · DE · PT · AR</span><span class="chip"><i class="bi bi-phone"></i> Responsive &amp; RTL</span></div>
    </div>
    <div class="hero-shot">{browser("home", "demo-sonar.dakidarts.com", "Sonar homepage built from CMS sections")}</div>
  </div>
</section>
<section class="section-sm"><div class="container"><div class="stats-band">
  <div class="stat-cell"><strong>{_app_count()}</strong><span>Django apps</span></div>
  <div class="stat-cell"><strong>{_block_count()}</strong><span>CMS sections</span></div>
  <div class="stat-cell"><strong>6</strong><span>Languages + RTL</span></div>
  <div class="stat-cell"><strong>3</strong><span>Editions</span></div>
  <div class="stat-cell"><strong>{_suite_count()}+</strong><span>Regression tests</span></div>
</div></div></section>
<section class="section-sm" style="padding-top:0"><div class="container">
  <div class="section-head"><span class="eyebrow">Latest upgrades</span><h2>One release. Every seam wired.</h2><p>Deep upgrades landed across the editor, email, banners, media/CDN and payments - each backed by regression tests and fresh screenshots.</p></div>
  <div class="release-strip">
    <div class="release-item"><span class="eyebrow">Email</span><h3>Visual email studio</h3><p>A shared rich block editor with undo/redo, library images, live device previews and a template gallery where every transactional email is editable.</p></div>
    <div class="release-item"><span class="eyebrow">Banners & popups</span><h3>Block banner builder</h3><p>Image, video, HTML and popup templates rendered through the same block system, with scheduling, audience targeting and click telemetry.</p></div>
    <div class="release-item"><span class="eyebrow">Media & CDN</span><h3>S3 + CloudFront, end to end</h3><p>Telemetry-rich media drawer, folder and trash workflows, local-to-CDN sync command, CloudFront-only URL mode and a runtime connection test.</p></div>
    <div class="release-item"><span class="eyebrow">Content Studio</span><h3>Left rail + SEO wired</h3><p>Page settings, section search, templates and presets on the left rail; SEO title, description, canonical, robots and OG image with a live SERP preview.</p></div>
    <div class="release-item"><span class="eyebrow">Account</span><h3>Redesigned account area</h3><p>Profile photo, grouped left navigation, upgraded dashboard cards and theme-aware surfaces across every account page.</p></div>
    <div class="release-item"><span class="eyebrow">Payments</span><h3>Providers audited</h3><p>Checkout, signed idempotent webhooks, provider test connections, payouts, invoices and reconciliation checked end to end.</p></div>
  </div>
</div></section>
<section class="section" id="features" style="padding-top:24px">
  <div class="container">
    <div class="section-head"><span class="eyebrow">What's inside</span><h2>Everything a hiring marketplace needs, in one place.</h2><p>Not a starter kit: the CMS, console, marketplace, email, payments and licensing are wired together and covered by tests.</p></div>
    <div class="grid grid-3">{cards}</div>
  </div>
</section>
<section class="section section-alt">
  <div class="container">
    <div class="section-head"><span class="eyebrow">A look inside</span><h2>Designed, not generated.</h2><p>Every surface shares one design language: flat surfaces, real typography, icons instead of decorative dots. Click any screenshot to enlarge.</p></div>
    <div class="shot-grid">{''.join(shot(n, c, "Sonar") for n, c in [("home", "Homepage"), ("jobs", "Jobs"), ("space-overview", "Space console"), ("content-studio", "Content Studio"), ("email-studio", "Email Studio"), ("products", "Marketplace")])}</div>
    <p class="mt-4"><a class="btn btn-outline" href="features.html#gallery">See all screenshots <i class="bi bi-images"></i></a></p>
  </div>
</section>
<section class="section" id="editions">
  <div class="container">
    <div class="section-head center"><span class="eyebrow">Editions</span><h2>One codebase. Three ways to ship it.</h2><p>Choose the edition that matches how you bought Sonar. The product is identical; only licensing and demo behaviour differ.</p></div>
    <div class="grid grid-3">{edition_cards}</div>
  </div>
</section>
<section class="section section-alt" id="explore">
  <div class="container">
    <div class="section-head"><span class="eyebrow">Start here</span><h2>Jump straight to what you need.</h2><p>Short paths into the practical guide, whether you are installing, building pages or wiring delivery.</p></div>
    <div class="quick-grid">
      <a class="quick-card" href="docs.html#install-quick"><span class="quick-icon"><i class="bi bi-terminal"></i></span><span><strong>Install in five minutes</strong><span>Clone, migrate, seed and run locally.</span></span></a>
      <a class="quick-card" href="docs.html#content-studio"><span class="quick-icon"><i class="bi bi-layout-wysiwyg"></i></span><span><strong>Content Studio</strong><span>Blocks, drafts, revisions, SEO and translations.</span></span></a>
      <a class="quick-card" href="docs.html#email"><span class="quick-icon"><i class="bi bi-envelope-paper"></i></span><span><strong>Email Studio</strong><span>Visual editor, transactional registry and campaigns.</span></span></a>
      <a class="quick-card" href="docs.html#banners"><span class="quick-icon"><i class="bi bi-megaphone"></i></span><span><strong>Banners & popups</strong><span>Block templates, scheduling and targeting.</span></span></a>
      <a class="quick-card" href="docs.html#media"><span class="quick-icon"><i class="bi bi-cloud-arrow-up"></i></span><span><strong>Media, S3 & CloudFront</strong><span>Library workflow, sync command and CDN-only mode.</span></span></a>
      <a class="quick-card" href="docs.html#payments"><span class="quick-icon"><i class="bi bi-credit-card"></i></span><span><strong>Payments</strong><span>Stripe, PayPal, Flutterwave and webhooks.</span></span></a>
    </div>
  </div>
</section>
<section class="section">
  <div class="container">
    <div class="grid grid-2" style="align-items:start">
      <div><span class="eyebrow">Developer experience</span><h2>Modern Django, no build step.</h2><p class="muted">Server-rendered templates, vanilla JS and a service layer that keeps views thin. SQLite for a quick start, PostgreSQL for production. Media can stay on disk or move to S3 + CloudFront from the Space settings.</p>
        <div class="hero-meta">{''.join(f'<span class="chip">{item}</span>' for item in STACK)}</div>
      </div>
      <div>{code('''python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python manage.py migrate
python manage.py seed_sonar
python manage.py runserver''')}<p class="small muted mt-2 mb-0">Seeded owner: <strong>admin@sonar.local</strong> / <strong>sonar-demo</strong> - change it after install.</p></div>
    </div>
  </div>
</section>
<section class="section">
  <div class="container">
    <div class="section-head"><span class="eyebrow">Questions</span><h2>Before you start.</h2></div>
    <details class="faq"><summary>Can I rebrand it completely?</summary><p>Yes. Brand name, domain, emails, phones, social handles, logos, favicon, colors, fonts, radius, currency and legal copy are database settings in Space → Settings. No template hardcodes the Sonar brand.</p></details>
    <details class="faq"><summary>Do I need the Dakidarts LicenseHub?</summary><p>Only the Dakidarts edition enforces it. The Codester edition ships without hub enforcement and the demo edition is read-only.</p></details>
    <details class="faq"><summary>Is the demo writable?</summary><p>No. The public demo is intentionally read-only; every write is blocked by middleware. Buy an edition to run a writable site.</p></details>
    <details class="faq"><summary>Does it support Arabic and RTL?</summary><p>Yes. Six locales ship (EN, FR, ES, DE, PT, AR) and Arabic flips the layout to RTL. CMS content can be translated per section.</p></details>
    <details class="faq"><summary>How is the CMS different from Django admin?</summary><p>Django admin is for data entry. Content Studio is a visual page builder for marketers: sections, live preview, drafts, revisions, locks and per-language overrides. Space is the staff console around it.</p></details>
    <a class="btn btn-outline mt-3" href="docs.html">Read the documentation <i class="bi bi-arrow-right"></i></a>
  </div>
</section>
<section class="section-sm"><div class="container"><div class="cta-band"><div><h2>Ready to build your marketplace?</h2><p>Run the demo, read the docs, or get your licensed copy.</p></div><div class="d-flex gap-2 flex-wrap"><a class="btn btn-ghost" href="{DEMO}" target="_blank" rel="noopener">Open demo</a><a class="btn btn-outline" href="{STORE}" target="_blank" rel="noopener">Get Sonar</a></div></div></div></section>"""


def features_page():
    def split(anchor, eyebrow, title, body, bullets, name, url, caption, reverse=False):
        checks = "".join(f'<li><i class="bi bi-check2-circle"></i><span>{item}</span></li>' for item in bullets)
        return f"""<div class="split{' reverse' if reverse else ''}" id="{anchor}">
  <div><span class="eyebrow">{eyebrow}</span><h2>{title}</h2><p>{body}</p><ul class="check-list">{checks}</ul></div>
  <div class="split-media">{browser(name, url, caption)}</div>
</div>"""

    sections = "\n".join([
        split("content-studio", "Content Studio", "Build pages visually, publish safely.",
              "A Shopify-style editor with a section rail, responsive preview and a schema-driven settings panel. Every section is reusable across pages.",
              ["36 reusable sections, from heroes to job grids", "Wired left rail: page groups, section search, templates and presets", "SEO & sharing: meta, canonical, robots, OG image picker and SERP preview", "Draft → publish with revisions, restorable history and edit locks", "Per-section translation overrides for six locales"],
              "content-studio", "space/editor/<uuid>/", "Content Studio visual editor"),
        split("space-console", "Space console", "One console for every moving part.",
              "The staff dashboard is built on a shared UI framework with a declarative resource registry: lists, search, filters, pagination, thumbnails, detail tabs, edit forms and CSV export.",
              ["Resource registry covers 45 models", "Settings with tabbed configuration forms", "Analytics, health probes, audit log and license status", "Media library with variants, usage and trash", "Role-aware navigation and staff permissions"],
              "space-overview", "space/", "Space console dashboard", reverse=True),
        split("marketplace", "Marketplace", "Jobs, talent and companies in one graph.",
              "Candidates apply in three calm steps; employers review pipelines and schedule interviews; companies verify their profile and collect reviews.",
              ["Moderated job posts, plans, alerts and saved jobs", "Application statuses, notes, interviews and notifications", "Verified company profiles, followers and reviews", "Public candidate portfolios with availability and rates"],
              "jobs", "jobs/", "Job listing"),
        split("commerce", "Vendor marketplace", "Products, services and projects.",
              "Vendors open storefronts and sell digital products with instant, entitlement-based downloads. Service providers receive inquiries; projects showcase work.",
              ["Cart, coupons, orders and download entitlements", "Vendor payouts and commission tracking", "Service inquiries with status pipeline", "Project galleries and taxonomy across collections"],
              "products", "products/", "Marketplace products", reverse=True),
        split("email", "Email Studio", "Newsletters that respect the subscriber.",
              "A rich block email editor with live device previews, media-library images and an editable transactional registry. Campaigns, segments, providers and delivery telemetry share the same workspace.",
              ["Shared visual block editor with undo/redo and live preview", "Select-from-library images, video posters and rich text", "Every transactional & notification email editable by template", "Template gallery renders fitted live previews for every card", "SMTP or SendGrid, Mailgun, Postmark, SES with signed webhooks"],
              "email-editor", "space/email-studio/templates/", "Email visual editor"),
        split("banners", "Banners & popups", "Announcements on the same block engine.",
              "Banners and popups are built from the visual block document with image, video, text and HTML templates. Schedule, target an audience and track impressions, clicks and dismissals.",
              ["Block-based banner and popup visual editor", "Image and video templates including modal popups", "Scheduling, audience and language targeting", "Impression, click and dismiss telemetry with CTR"],
              "banner-editor", "space/banners/<uuid>/editor/", "Banner & popup visual editor", reverse=True),
        split("payments", "Payments", "Providers you can actually configure.",
              "Stripe, PayPal and Flutterwave adapters create checkouts and verify webhook signatures before anything is marked paid. Credentials are encrypted at rest and every provider has a live connection test.",
              ["Stripe Checkout, PayPal Orders, Flutterwave payments", "Idempotent webhook processing and a payment ledger", "Provider connection test managed in Space", "Orders, refunds, payouts and download entitlements"],
              "pricing", "pricing/", "Pricing and plans", reverse=True),
        split("media", "Media & CDN", "Uploads that stay tidy.",
              "Pillow generates thumb/medium/large variants, usage tracking prevents accidental deletion and a rich right-hand drawer surfaces telemetry and actions. Storage switches from local disk to S3 + CloudFront without code changes.",
              ["Folders, tags, alt text, focal points and bulk actions", "Telemetry drawer: variants, usages, checksum and CDN links", "Trash with restore, purge guard and usage protection", "Runtime S3 + CloudFront sync command and CDN-only mode", "Connection test and cache invalidation from Settings"],
              "space-media-drawer", "space/media/", "Media telemetry drawer"),
        split("account", "Account area", "A calm home for every customer.",
              "The account dashboard is redesigned with a profile hero and photo upload, grouped left navigation, dark/light themes and role-aware pages for candidates, employers and vendors.",
              ["Profile photo and cover details with upload", "Grouped left navigation with mobile drawer", "Applications, saved jobs, orders, downloads and billing", "Messages, notifications and calendar in one shell"],
              "account", "account/", "Account dashboard", reverse=True),
        split("licensing", "Editions & licensing", "Ship it the way it was bought.",
              "Dakidarts edition enforces a hub-verified, certificate-signed license. Codester runs without the hub. Demo is read-only.",
              ["No UI toggle can disable enforcement", "Ed25519 certificate verification", "Offline grace window", "Read-only demo middleware"],
              "space-settings", "space/settings/", "Settings and configuration", reverse=True),
    ])
    return f"""<section class="hero" style="padding-bottom:10px"><div class="container">
  <span class="badge-pill"><i class="bi bi-grid-1x2"></i> Features</span>
  <h1 class="mt-3">Every surface, wired end-to-end.</h1>
  <p class="lede">A tour of the systems that ship in Sonar - and the screenshots to prove it. Click any image for the lightbox.</p>
  <div class="hero-actions"><a class="btn btn-primary" href="docs.html">Read the docs <i class="bi bi-arrow-right"></i></a><a class="btn btn-outline" href="{DEMO}" target="_blank" rel="noopener">Open demo</a></div>
</div></section>
<section class="section"><div class="container">{sections}</div></section>
<section class="section section-alt" id="gallery"><div class="container">
  <div class="section-head"><span class="eyebrow">Screenshot gallery</span><h2>Every surface, captured.</h2><p>Refreshed from the running application with <code class="code-inline">scripts/capture_docs_screenshots.py</code>; a manifest keeps docs and source in sync.</p></div>
  {gallery(GROUPS)}
</div></section>
<section class="section-sm"><div class="container"><div class="cta-band"><div><h2>See it running.</h2><p>The demo is the same code you get, in read-only mode.</p></div><div class="d-flex gap-2 flex-wrap"><a class="btn btn-ghost" href="{DEMO}" target="_blank" rel="noopener">Open demo</a><a class="btn btn-outline" href="docs.html">Documentation</a></div></div></div></section>"""


DOC_SECTIONS = [
    ("start", "Getting started", [
        ("start-what", "What Sonar is", """
<p>Sonar is a multivendor hiring marketplace and content platform. Candidates build profiles and apply for jobs; employers post roles and manage pipelines; vendors sell digital products and services; staff run everything from the <strong>Space</strong> console and edit pages in <strong>Content Studio</strong>.</p>
<p>The backend is Django 5.2. The public site and the staff console are server-rendered templates with vanilla JavaScript - there is no frontend build step.</p>
<div class="callout"><strong>Editions:</strong> the same codebase ships as Dakidarts (LicenseHub enforced), Codester (no hub enforcement) or Demo (read-only). All configuration lives in the database, not the source.</div>"""),
        ("start-requirements", "Requirements", """
<ul><li>Python 3.11 - 3.14</li><li>SQLite for a quick start, PostgreSQL for production</li><li>Pillow for image variants, optional S3 + CloudFront for media</li><li>A payment provider (Stripe, PayPal or Flutterwave) only if you sell</li></ul>"""),
    ]),
    ("install", "Installation", [
        ("install-quick", "Quick start", """
{CODE1}
<p class="mt-3">The seeded owner is <strong>admin@sonar.local</strong> with password <strong>sonar-demo</strong>. Change it immediately in Space → Users.</p>
<p>Open <span class="code-inline">/space/</span> for the staff console, <span class="code-inline">/space/pages/</span> for Content Studio and <span class="code-inline">/account/</span> for the customer dashboard.</p>"""),
        ("install-env", "Environment", """
<p>Copy <span class="code-inline">.env.example</span> to <span class="code-inline">.env</span>. The important values:</p>
<div class="table-wrap"><table><thead><tr><th>Key</th><th>Purpose</th></tr></thead><tbody>
<tr><td><span class="code-inline">DJANGO_SECRET_KEY</span></td><td>Required in production; also derives the key for encrypted database secrets.</td></tr>
<tr><td><span class="code-inline">DJANGO_DEBUG</span></td><td>False in production.</td></tr>
<tr><td><span class="code-inline">DJANGO_ALLOWED_HOSTS</span></td><td>Comma-separated host names.</td></tr>
<tr><td><span class="code-inline">SONAR_EDITION</span></td><td><span class="code-inline">dakidarts</span>, <span class="code-inline">codester</span> or <span class="code-inline">demo</span>.</td></tr>
<tr><td><span class="code-inline">POSTGRES_DB</span></td><td>Leave empty for SQLite; set all POSTGRES_* values for PostgreSQL.</td></tr>
<tr><td><span class="code-inline">LICENSE_ENFORCEMENT</span></td><td>On by default in production for the Dakidarts edition; leave unset.</td></tr>
<tr><td><span class="code-inline">AWS_STORAGE_BUCKET_NAME</span></td><td>Optional S3 bucket bootstrap; also configurable in Space → Settings → Storage &amp; CDN.</td></tr>
<tr><td><span class="code-inline">AWS_CLOUDFRONT_DOMAIN</span></td><td>CloudFront distribution domain for CDN URLs and CDN-only mode.</td></tr>
<tr><td><span class="code-inline">AWS_CLOUDFRONT_DISTRIBUTION_ID</span></td><td>Optional distribution id used to invalidate the CDN cache after sync.</td></tr>
</tbody></table></div>
<p class="mt-3">Payment, SMTP, storage and social-provider credentials can also be managed from Space after install.</p>"""),
        ("install-seed", "Seeding and demo data", """
<p><span class="code-inline">python manage.py seed_sonar</span> is idempotent. It creates the owner account, site settings, menus, taxonomy, demo companies, jobs, candidates, products, services, projects, blog posts, a newsletter list, a banner and the CMS pages (home, about, how it works, categories, pricing, FAQ, contact, legal and 404).</p>
<p>To start from an empty database instead, skip the seed and create an owner with <span class="code-inline">python manage.py createsuperuser</span>.</p>"""),
    ]),
    ("configuration", "Configuration", [
        ("config-branding", "Branding & theme", """
<p>Space → Settings has tabs for <strong>General</strong>, <strong>Branding</strong>, <strong>Appearance</strong>, <strong>Social</strong>, <strong>Commerce</strong>, <strong>Features</strong>, <strong>Announcement</strong>, <strong>Analytics IDs</strong>, <strong>Storage &amp; CDN</strong> and <strong>Email &amp; SMTP</strong>.</p>
<p>Brand name, domain, support email/phone, address, social handles, logos and favicon are all data. Appearance controls primary/secondary/accent colors, light and dark palettes, fonts, radii and container width; the values are emitted as CSS variables to both the public site and the console.</p>
<div class="callout warn"><strong>Nothing is hardcoded.</strong> Templates read <span class="code-inline">brand.*</span> from <span class="code-inline">SiteSettings</span> - a new buyer only edits settings.</div>"""),
        ("config-menus", "Menus & redirects", """
<p>Space → Menus manages header, footer, legal and account navigation with nested items. Space → Redirects keeps 301/302/410 rules; CMS pages also create a redirect automatically when their path changes.</p>"""),
    ]),
    ("content-studio", "Content Studio", [
        ("cms-editor", "The editor", """
<p>Open Space → Pages and press Edit. The editor has four areas:</p>
<ul><li><strong>Left rail</strong> - regions (header, main, sidebar, footer), section list, drag to reorder, add section, page settings.</li><li><strong>Center</strong> - server-rendered preview at desktop/tablet/mobile widths. Click a section in the preview to select it.</li><li><strong>Right rail</strong> - Section, Page, SEO and Translate tabs. Field widgets are generated from the section schema (text, rich text, image, list, select, checkbox...).</li><li><strong>Topbar</strong> - undo/redo, device, language, preview, discard, save draft and publish.</li></ul>
<p>Drafts autosave every few seconds with an optimistic version check. If another tab saved first you get a conflict instead of silent overwrites.</p>
<p>The left rail wires page settings, templates, saved presets, section search and preview. The SEO tab edits the SEO title, meta description, canonical URL, no-index flag and Open Graph image (chosen from the media library) with a live search preview and character counters - all saved through the draft API and published to the public head.</p>"""),
        ("cms-blocks", "Sections & presets", """
<p>36 section types ship: hero, page header, rich text, image, image + text, stats, featured jobs, job search, job categories, browse tabs, companies, candidates, blog, products, services, projects, testimonials, FAQ, pricing, CTA, newsletter, logo row, timeline, team, contact form, gallery, video, quote, tabs/accordion, banner slot, HTML embed, divider, benefits grid, how-it-works paths, popular cities and app promo.</p>
<p>To add your own, register a <span class="code-inline">BlockDefinition</span> in <span class="code-inline">apps/cms/blocks/library.py</span>, add a template in <span class="code-inline">templates/cms/blocks/</span> and (if it needs data) a provider in <span class="code-inline">apps/cms/providers.py</span>. The editor, validation and translations are generated automatically.</p>"""),
        ("cms-publish", "Drafts, revisions & translations", """
<p>Public views only read published blocks. Publishing syncs the document, captures a revision and writes an audit entry. Version history can restore any revision into the draft. The Translate tab edits <span class="code-inline">PageBlock.translations[lang]</span> - empty fields fall back to the default language.</p>"""),
    ]),
    ("space-console", "Space console", [
        ("space-overview", "Surfaces", """
<p>Everything staff need is under <span class="code-inline">/space/</span>: dashboard, analytics, pages, blog, projects, services, products, media, comments, menus, redirects, taxonomy, jobs, applications, companies, candidates, interviews, plans, reports, orders, payments, payouts, coupons, reviews, vendors, subscribers, lists, segments, campaigns, Email Studio, templates, providers, banners, notifications, broadcasts, inbox, tickets, canned responses, inquiries, users, settings, license, audit and health.</p>
<p>Lists are paginated and searchable, with thumbnails for image-bearing rows and icons for everything else. Filters live in a drawer; details use tabs.</p>"""),
        ("space-users", "Staff & permissions", """
<p>Roles are candidate, employer, vendor, staff and admin. Staff access is <span class="code-inline">is_staff</span> plus an optional <span class="code-inline">space_permissions</span> list of path prefixes. Admins can do everything; the audit log records every staff mutation.</p>"""),
    ]),
    ("marketplace", "Marketplace flows", [
        ("market-jobs", "Jobs & applications", """
<p>Employers post jobs from <span class="code-inline">/account/post-job/</span>. Jobs can require moderation before going public. Candidates apply in three steps; each application has a status pipeline (submitted → reviewing → shortlisted → interview → offer → hired / rejected), notes and interviews. Status changes notify the candidate.</p>"""),
        ("market-people", "Companies & candidates", """
<p>Company profiles include verification, reviews, followers and team memberships. Candidate profiles are public by default, with skills, experience, education, portfolio, availability, rate and résumé uploads kept private.</p>"""),
        ("market-commerce", "Products, services & projects", """
<p>Vendors sell digital products through cart → checkout → payment → download entitlement. Services take inquiries, and projects are a showcase collection. All three share the category/tag taxonomy.</p>"""),
    ]),
    ("email", "Email & newsletter", [
        ("email-studio", "Email Studio", """
<p>Manage lists, double opt-in, subscribers, segments, templates and campaigns. A campaign can target a list and a segment, preview with merge tags resolved, send a test, then send in batches. Open/click/bounce/unsubscribe events arrive from provider webhooks and update campaign telemetry.</p>
<p>The visual email editor shares the Content Studio shell: block list, undo/redo, live desktop/tablet/mobile preview, settings tab, media-library image picker and rich-text fields. The template gallery renders a fitted live preview for every template card.</p>
<p>Every transactional and notification email is stored as an editable <span class="code-inline">EmailTemplate</span> (slug <span class="code-inline">tx-&lt;key&gt;</span>). Run <span class="code-inline">python manage.py sync_email_templates</span> to materialise registry entries; senders resolve merge tags at send time.</p>
<p>SMTP and SendGrid, Mailgun, Postmark and SES are supported; credentials are encrypted at rest.</p>"""),
    ]),
    ("banners", "Banners & popups", [
        ("banners-editor", "Banner & popup builder", """
<p>Banners live in Space → Banners. Open a banner and press <strong>Visual editor</strong> to edit it in the shared block editor with heading, text, image, button, video, HTML and footer blocks. Popups use the same editor with modal templates; the block renderer resolves library images and emits native <span class="code-inline">&lt;video&gt;</span> elements for video blocks.</p>
<p>Banners support status, scheduling, audience (everyone, guests, candidates, employers, vendors), language targeting, ordering and dismissal. Impressions, clicks and dismissals are recorded per event; popups render on public pages through the banner context processor.</p>"""),
    ]),
    ("payments", "Payments", [
        ("payments-providers", "Providers & webhooks", """
<p>Enable Stripe, PayPal or Flutterwave in Space → Payment providers. Each provider stores its mode, public key, secret and webhook secret (encrypted). Checkout creates a payment with a unique reference; webhooks are verified before processing:</p>
<ul><li>Stripe: HMAC-SHA256 <span class="code-inline">Stripe-Signature</span>.</li><li>PayPal: webhook verification through the PayPal API.</li><li>Flutterwave: <span class="code-inline">verif-hash</span> shared secret.</li></ul>
<p>Point your provider dashboards at <span class="code-inline">/api/payments/&lt;provider&gt;/</span>. Processed events are idempotent and kept in Space → Webhook events.</p>"""),
    ]),
    ("media", "Media & CDN", [
        ("media-library", "Media library", """
<p>Uploads generate thumb, medium and large renditions with Pillow (SVG, documents and video keep the original). Usage tracking shows where an asset is referenced before you delete it. Trash keeps deleted files recoverable.</p>
<p>The right-hand telemetry drawer shows dimensions, aspect ratio, MIME/extension, exact and human size, checksum, uploader, folder, storage backend, CDN URL, variants with links and all usages, plus actions to copy/open/download, edit, replace, regenerate variants, trash/restore and delete when unused.</p>
<p>Storage settings switch between local disk and Amazon S3 + CloudFront at runtime; encrypted access keys live in the database or fall back to AWS_* environment variables. <strong>CDN-only mode</strong> serves every public media URL from CloudFront (private files stay on authenticated views and never touch the CDN).</p>"""),
        ("media-cdn", "Syncing local media to S3 + CloudFront", """
<p>After configuring the bucket and CloudFront domain in Space → Settings → Storage &amp; CDN (or via environment variables), test the connection and sync existing local files:</p>
{CODE5}
<p>The command uploads public originals and variants, skips private files unless explicitly included, supports <span class="code-inline">--dry-run</span>, <span class="code-inline">--limit</span> and guarded <span class="code-inline">--delete</span>, and can invalidate the CloudFront cache when a distribution id is configured. Enable CDN-only mode once the sync completes.</p>"""),
    ]),
    ("licensing-editions", "Licensing & editions", [
        ("licensing", "How editions work", """
<div class="table-wrap"><table><thead><tr><th>Edition</th><th>Licensing</th></tr></thead><tbody>
<tr><td><strong>dakidarts</strong></td><td>LicenseHub enforced. Writes and <span class="code-inline">/space/</span> require an active, hub-verified license. Sign in as staff and activate in Space → License.</td></tr>
<tr><td><strong>codester</strong></td><td>No LicenseHub enforcement; the Codester marketplace license applies.</td></tr>
<tr><td><strong>demo</strong></td><td>Read-only public demo. Writes are blocked by middleware.</td></tr>
</tbody></table></div>
<p>Certificates are Ed25519-signed by LicenseHub and verified locally. There is intentionally no UI toggle that disables enforcement in the Dakidarts edition.</p>"""),
    ]),
    ("i18n", "Internationalization", [
        ("i18n-languages", "Languages & RTL", """
<p>en, fr, es, de, pt and ar ship configured. Arabic is RTL. Translations are written by hand in <span class="code-inline">scripts/build_locales.py</span> and compiled with msgfmt - never machine-translated at runtime.</p>
<p>CMS content is translated per section in the editor's Translate tab. UI templates use <span class="code-inline">{% translate %}</span> and logical CSS properties so RTL works after an actual language switch.</p>"""),
    ]),
    ("deployment", "Deployment", [
        ("deployment-vps", "VPS deployment", """
<p>The reference deployment runs at <span class="code-inline">/home/dakid/djapps/sonar</span> with gunicorn on port <strong>8044</strong>, nginx in front, demo at <span class="code-inline">demo-sonar.dakidarts.com</span> and docs at <span class="code-inline">sonar.dakidarts.com</span>.</p>
{CODE2}
<p>See <span class="code-inline">deploy/README.md</span> for the full first-install and update procedure.</p>"""),
        ("deployment-dist", "Distribution archives", """
<p><span class="code-inline">scripts/build_distribution.py --edition dakidarts</span> (or <span class="code-inline">codester</span> / <span class="code-inline">demo</span>) builds the sale archive with the right <span class="code-inline">.env.example</span>, install notes and license file. Archives exclude the virtualenv, database, media and git history.</p>"""),
    ]),
    ("testing", "Testing", [
        ("testing-run", "Run the suite", """
{CODE3}
<p>The suite covers public pages, staff-only Space access, the CMS draft/publish flow, job applications, newsletter signup, messaging, notifications, banner tracking, Email Studio, campaign delivery, search/sitemap and a guard that renders every registered CMS block. Seeded CMS pages are also crawled for HTTP 200.</p>"""),
        ("testing-screenshots", "Screenshot freshness", """
<p>Documentation screenshots are captured from the running app. The manifest records when; <span class="code-inline">--check</span> fails when a template, static file or app module changed after the capture, so docs are refreshed with their source.</p>
{CODE4}"""),
    ]),
    ("support", "Support & FAQ", [
        ("faq", "FAQ", """
<details class="faq"><summary>Where do I change the site name, logo or colors?</summary><p>Space → Settings → General / Branding / Appearance. Everything is stored in the database.</p></details>
<details class="faq"><summary>Where do public contact messages go?</summary><p>Space → Inbox. Ticket replies live in Space → Tickets and the customer's account area.</p></details>
<details class="faq"><summary>Why does the demo reject my changes?</summary><p>The demo edition is read-only by design. Writes return a demo_read_only error.</p></details>
<details class="faq"><summary>Can I use PostgreSQL?</summary><p>Yes - set POSTGRES_DB (and the other POSTGRES_* values) in .env and re-run migrations.</p></details>
<details class="faq"><summary>Where are private files kept?</summary><p>Résumés, product files and invoices are stored under <span class="code-inline">media/private/</span> and only served by authenticated views.</p></details>
<p class="mt-4">Still stuck? Open a ticket from your account or email the support address configured in Space → Settings.</p>"""),
    ]),
]

CODE1 = """python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python manage.py migrate
python manage.py seed_sonar
python manage.py runserver"""
CODE2 = """sudo cp deploy/gunicorn.service /etc/systemd/system/sonar.service
sudo systemctl daemon-reload && sudo systemctl enable --now sonar
sudo cp deploy/nginx-bootstrap.conf /etc/nginx/sites-available/sonar
sudo ln -sf /etc/nginx/sites-available/sonar /etc/nginx/sites-enabled/sonar
sudo nginx -t && sudo systemctl reload nginx
sudo certbot --nginx -d demo-sonar.dakidarts.com
sudo cp deploy/nginx.conf /etc/nginx/sites-available/sonar
sudo nginx -t && sudo systemctl reload nginx
bash deploy/healthcheck.sh"""
CODE3 = """python -m pytest -q
# or a focused slice
python -m pytest tests/test_mvp.py -q"""
CODE4 = """python scripts/capture_docs_screenshots.py          # refresh
python scripts/capture_docs_screenshots.py --check  # CI: fail when stale"""
CODE5 = """python manage.py media_sync_cdn --dry-run          # list files to upload
python manage.py media_sync_cdn                    # upload originals + variants
python manage.py media_sync_cdn --invalidate       # also invalidate CloudFront"""


def docs_page():
    sidebar = []
    sections = []
    counter = 0
    for group_id, group_label, entries in DOC_SECTIONS:
        sidebar.append(f'<h2>{group_label}</h2>')
        for entry_id, entry_label, entry_html in entries:
            sidebar.append(f'<a href="#{entry_id}">{entry_label}</a>')
            html = entry_html.replace("{CODE1}", code(CODE1)).replace("{CODE2}", code(CODE2)).replace("{CODE3}", code(CODE3)).replace("{CODE4}", code(CODE4)).replace("{CODE5}", code(CODE5))
            sections.append(f'<section class="doc-section" id="{entry_id}" data-doc-section><h2>{entry_label}</h2>{html}</section>')
            counter += 1
    return f"""<section class="section-sm"><div class="container">
  <span class="badge-pill"><i class="bi bi-book"></i> Documentation</span>
  <h1 class="mt-3">Build, run and customise Sonar.</h1>
  <p class="muted" style="max-width:70ch;font-size:1.05rem">A practical guide for buyers, developers and site owners. Search the guide, or browse the sections on the left.</p>
  <div class="doc-meta"><span class="chip"><i class="bi bi-code"></i> Django 5.2</span><span class="chip"><i class="bi bi-version"></i> Sonar 1.0.0</span><span class="chip"><i class="bi bi-camera"></i> Screenshots {captured_at()}</span><a class="chip" href="features.html"><i class="bi bi-images"></i> Screenshot gallery</a></div>
</div></section>
<section class="section" style="padding-top:10px"><div class="container docs-shell">
  <aside class="docs-sidebar" aria-label="Documentation contents">
    <div class="docs-search"><i class="bi bi-search"></i><label class="visually-hidden" for="doc-search">Search documentation</label><input id="doc-search" type="search" placeholder="Search the guide…" data-doc-search></div>
    {''.join(sidebar)}
  </aside>
  <article class="docs-article">
    {''.join(sections)}
    <div class="no-results" data-doc-empty><i class="bi bi-search"></i><p class="mt-2 mb-0">No section matches that search.</p></div>
  </article>
</div></section>"""


def main():
    pages = {
        "index.html": layout("Sonar - Multivendor hiring marketplace for Django", "Sonar is a complete multivendor hiring marketplace and CMS built with Django: jobs, companies, candidates, products, services, projects, Content Studio and a full Space console.", index_page(), "home"),
        "features.html": layout("Features", "Every Sonar feature with screenshots: Content Studio, Space console, marketplace, commerce, Email Studio, payments, media, licensing and i18n.", features_page(), "features"),
        "docs.html": layout("Documentation", "Install, configure, deploy and customise Sonar: Django setup, Content Studio, Space console, payments, email, media, licensing, i18n and testing.", docs_page(), "docs"),
    }
    for name, html in pages.items():
        (ROOT / name).write_text(html, encoding="utf-8")
        print(f"wrote {name} ({len(html) // 1024} KB)")


if __name__ == "__main__":
    main()