<div align="center">

<img src="assets/img/logo-mark.svg" alt="Sonar" width="88" height="88">

# Sonar Documentation

**The public manual for Sonar — a multivendor hiring marketplace, content platform and staff console built with Django.**

[![Docs site](https://img.shields.io/badge/docs-sonar.dakidarts.com-13547a?style=for-the-badge&logo=readthedocs&logoColor=white)](https://sonar.dakidarts.com)
[![Live demo](https://img.shields.io/badge/live%20demo-demo--sonar.dakidarts.com-0f766e?style=for-the-badge&logo=googlechrome&logoColor=white)](https://demo-sonar.dakidarts.com)
[![Dakid Arts](https://img.shields.io/badge/by-Dakid%20Arts-10232e?style=for-the-badge&logoColor=white)](https://dakidarts.com)

<br>

<img alt="Django" src="https://img.shields.io/badge/Django-5.2-0C4B33?logo=django&logoColor=white">
<img alt="Python" src="https://img.shields.io/badge/Python-3.11%E2%80%933.14-3776AB?logo=python&logoColor=white">
<img alt="Tests" src="https://img.shields.io/badge/tests-375%20passing-2ea44f">
<img alt="Languages" src="https://img.shields.io/badge/languages-EN%20%C2%B7%20FR%20%C2%B7%20ES%20%C2%B7%20DE%20%C2%B7%20PT%20%C2%B7%20AR-13547a">
<img alt="Editions" src="https://img.shields.io/badge/editions-Dakidarts%20%C2%B7%20Codester%20%C2%B7%20Demo-0f766e">
<img alt="License" src="https://img.shields.io/badge/license-Commercial-5d7381">

<br>

[Read the docs](https://sonar.dakidarts.com) · [Live demo](https://demo-sonar.dakidarts.com) · [Features](features.html) · [Guide](docs.html)

</div>

---

![Sonar documentation home](img/screenshots/space-overview.png)

## What is Sonar?

Sonar brings **jobs, companies, candidates, products, services and projects** together on one calm platform built for real production sites:

| Surface | What ships |
| --- | --- |
| **Content Studio** | Visual block editor with a wired left rail, responsive preview, drafts, revisions, edit locks, per-language content and a full SEO & sharing panel (meta, canonical, robots, OG image, SERP preview). |
| **Email Studio** | Shared rich block email editor with undo/redo, live device previews and media-library images; a template gallery with fitted previews; and an editable registry covering every transactional and notification email. |
| **Banners & popups** | The same visual block engine for scheduled banners and modal popups, including image and video templates with impression, click and dismiss telemetry. |
| **Media & CDN** | Image renditions, folders, tags, focal points, usage tracking, trash, a telemetry-rich right drawer, runtime S3 + CloudFront sync, CloudFront-only URL mode and cache invalidation. |
| **Space console** | One staff console for every collection: paginated lists, filters, drawers, exports, analytics, settings, licensing, backups and health — with a theme-aware Sonar sidebar. |
| **Marketplace & payments** | Job board, applications, company and candidate profiles, vendor storefronts, carts, coupons, orders, entitlements, payouts, subscriptions, invoices, affiliates, Stripe, PayPal and Flutterwave. |
| **Platform** | REST API with scoped tokens, outbound webhooks, search backends, PWA, calendar feeds, AI assistant, six hand-written locales including Arabic RTL and edition-aware licensing. |

## Screenshots

<table>
  <tr>
    <td width="50%"><a href="img/screenshots/content-studio.png"><img src="img/screenshots/content-studio.png" alt="Content Studio visual editor"></a><br><sub><strong>Content Studio</strong> — blocks, drafts, revisions, translations and SEO</sub></td>
    <td width="50%"><a href="img/screenshots/email-editor.png"><img src="img/screenshots/email-editor.png" alt="Email visual editor"></a><br><sub><strong>Email editor</strong> — the shared rich block editor with live preview</sub></td>
  </tr>
  <tr>
    <td width="50%"><a href="img/screenshots/space-email-templates.png"><img src="img/screenshots/space-email-templates.png" alt="Email template gallery"></a><br><sub><strong>Email templates</strong> — fitted previews for every template</sub></td>
    <td width="50%"><a href="img/screenshots/banner-editor.png"><img src="img/screenshots/banner-editor.png" alt="Banner and popup visual editor"></a><br><sub><strong>Banners &amp; popups</strong> — image, video and popup templates</sub></td>
  </tr>
  <tr>
    <td width="50%"><a href="img/screenshots/space-media-drawer.png"><img src="img/screenshots/space-media-drawer.png" alt="Media telemetry drawer"></a><br><sub><strong>Media library</strong> — telemetry drawer with variants, usages and actions</sub></td>
    <td width="50%"><a href="img/screenshots/account.png"><img src="img/screenshots/account.png" alt="Redesigned account dashboard"></a><br><sub><strong>Account area</strong> — profile photo, grouped navigation and role-aware pages</sub></td>
  </tr>
  <tr>
    <td width="50%"><a href="img/screenshots/space-overview.png"><img src="img/screenshots/space-overview.png" alt="Space console dashboard"></a><br><sub><strong>Space console</strong> — the staff dashboard</sub></td>
    <td width="50%"><a href="img/screenshots/jobs.png"><img src="img/screenshots/jobs.png" alt="Job listing"></a><br><sub><strong>Jobs</strong> — filters, salary transparency and verified employers</sub></td>
  </tr>
</table>

More than 45 screenshots live in [`img/screenshots/`](img/screenshots) and in the [features gallery](features.html#gallery).

## Documentation pages

| Page | Description |
| --- | --- |
| **[index.html](index.html)** | Product overview, latest upgrades, editions, developer experience and FAQ. |
| **[features.html](features.html)** | The full feature tour with lightbox screenshots and grouped gallery. |
| **[docs.html](docs.html)** | The practical guide: installation, configuration, Content Studio, Space console, marketplace, email, banners, payments, media/CDN, licensing, i18n, deployment and testing. |

Open any page directly in a browser, or serve the folder locally:

```bash
python3 -m http.server 8080
```

## Quick start (the product)

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python manage.py migrate
python manage.py seed_sonar
python manage.py runserver
```

| Surface | URL |
| --- | --- |
| Public site | `/` |
| Space console | `/space/` |
| Content Studio | `/space/pages/` |
| Email Studio | `/space/email-studio/` |
| Media library | `/space/media/` |
| Account area | `/account/` |
| REST API | `/api/v1/` |

The seeded owner is **admin@sonar.local** / **sonar-demo** — change it right after install.

## Editions

| Edition | Where | Licensing |
| --- | --- | --- |
| **Dakidarts** | [dakidarts.com](https://dakidarts.com) | LicenseHub enforced |
| **Codester** | [Codester](https://www.codester.com) | Codester marketplace license, no hub enforcement |
| **Demo** | [demo-sonar.dakidarts.com](https://demo-sonar.dakidarts.com) | Public read-only preview |

## Tech stack

Django 5.2 · Python 3.11–3.14 · PostgreSQL or SQLite · Bootstrap 5 · vanilla JS · Sora & Inter · WhiteNoise · optional S3 + CloudFront · Stripe, PayPal and Flutterwave.

## Repository layout

```text
.
├── index.html            # Landing page
├── features.html         # Feature tour + screenshot gallery
├── docs.html             # Complete documentation guide
├── assets/
│   ├── css/docs.css      # Design system for the docs site
│   ├── js/docs.js        # Theme, nav, lightbox, search, copy buttons
│   └── img/              # Logo and favicon
├── img/screenshots/      # Captured from the running app + manifest.json
└── tools/build_docs.py   # Static site generator for the three pages
```

## Refreshing docs and screenshots

Screenshots are captured from the running Sonar application by `scripts/capture_docs_screenshots.py` in the webapp repository and must be refreshed whenever a surface changes:

```bash
# in the Sonar webapp repository
python scripts/capture_docs_screenshots.py          # start server + capture everything
python scripts/capture_docs_screenshots.py --check  # CI guard: fails when stale
```

Then rebuild the static pages in this repository:

```bash
python3 tools/build_docs.py
```

The manifest in [`img/screenshots/manifest.json`](img/screenshots/manifest.json) records when each screenshot was captured and keeps docs and source in sync.

## License

Documentation and screenshots © Dakid Arts. The Sonar source code is commercial software — see the license file in your edition.
