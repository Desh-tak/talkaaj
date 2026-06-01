# Talkaaj — Hindi News Portal

A Hindi news website built with **Flask** + Jinja2 templates and plain HTML/CSS.
The design is modeled after a classic Hindi news portal layout (red header,
category sections, web-stories rail, dark footer) and is fully responsive.

## Pages

- **Home** (`/`) — hero + latest headlines, category sections, web-stories rail
- **Category** (`/category/<slug>/`) — all articles in a category, same design
- **Article** (`/article/<slug>/`) — single post page with related stories
- **Static pages** (`/page/<slug>/`) — About Us, Contact Us, Disclaimer, Privacy Policy

## Run locally

```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Then open http://localhost:5000

## Apna content kaise daalein (How to add content)

Saara content ek hi file me hai: **`content.py`**.

- **Articles**: `ARTICLES` list me naye entries `_article(...)` se add karein.
  Har article ka `category` field kisi category ke `slug` se match hona chahiye.
- **Categories** (top red nav): `CATEGORIES` list edit karein.
- **Topics** (gray sub-nav): `TOPICS` list edit karein.
- **Site name / logo / about / social links**: `SITE` dict edit karein.
- **Static pages** (About/Contact/etc.): `PAGES` dict edit karein.
- **Images**: article ke `image` field me URL ya `/static/img/your.jpg` daalein.
  Agar image na ho to ek placeholder apne aap dikh jata hai.

## Project structure

```
app.py            # Flask routes
content.py        # SAARA CONTENT yahan (edit this)
requirements.txt
templates/
  base.html       # header + footer (shared)
  index.html      # home page
  category.html   # category listing
  article.html    # single article
  page.html       # static pages
  _macros.html    # reusable card/list components
  404.html
static/
  css/style.css   # poora design / styling
  img/            # apni images yahan rakhein
```
