# Class Assignment Help — Public Website Redesign

Fresh foundation implementing the two initial Public Website tasks:

1. **Create Folder Structure (Section 20)**
   - `web/config` — Django configuration (`settings.py`, `urls.py`, `asgi.py`, `wsgi.py`)
   - `web/apps/content` — Public website content app (`apps.py`, `data.py`, `views.py`, `urls.py`, `tests.py`)
   - `web/templates` — HTML templates (`base.html`, `home.html`)
   - `web/static` — Stylesheet and client interactions (`styles.css`, `main.js`)
   - `api/resources` — JSON resource endpoints (`homepage.py`, `urls.py`)
   - *Note: Common UI/login components are intentionally omitted per task instructions.*

2. **Homepage Redesign (Part 1)**
   - Clear sticky navigation & primary CTAs
   - Home / Hero section with quality benchmark summary
   - Service Highlights (6 academic categories)
   - Trust & Proof (metrics, quality pillars, student testimonials)
   - 4-Step Process walkthrough
   - Pricing CTA with live interactive estimate preview
   - Accessible FAQ accordion
   - Contact CTA with interactive public inquiry form backed by `/api/resources/inquiry/`

## Local Development

```powershell
python web/manage.py check
python web/manage.py test web.apps.content
python web/manage.py runserver
```

Then open `http://127.0.0.1:8000/`.
