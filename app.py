"""Talkaaj — Hindi news portal (Flask).

Run:
    pip install -r requirements.txt
    python app.py
Phir browser me kholein: http://localhost:5000
"""
from flask import Flask, render_template, abort

import content

app = Flask(__name__)


@app.context_processor
def inject_globals():
    """Saare templates me site info, nav categories aur topics available rahein."""
    return {
        "site": content.SITE,
        "nav_categories": content.CATEGORIES,
        "topics": content.TOPICS,
        "category_name": content.category_name,
        "article_blocks": content.article_blocks,
        "pages": content.PAGES,
    }


# Home page me ye category sections card-grid ke roop me dikhte hain.
HOME_SECTIONS = ["politics", "sports", "international", "entertainment"]


@app.route("/")
def index():
    sections = [
        {
            "slug": slug,
            "name": content.category_name(slug),
            "articles": content.articles_in(slug, limit=6),
        }
        for slug in HOME_SECTIONS
    ]
    return render_template(
        "index.html",
        featured=content.latest_articles(11),
        sections=sections,
        web_stories=content.ARTICLES[:10],
    )


@app.route("/category/<slug>/")
def category(slug):
    cat = content.category_by_slug(slug)
    if not cat:
        abort(404)
    return render_template(
        "category.html",
        category=cat,
        articles=content.articles_in(slug),
    )


@app.route("/article/<slug>/")
def article(slug):
    art = content.article_by_slug(slug)
    if not art:
        abort(404)
    related = [
        a for a in content.articles_in(art["category"]) if a["slug"] != slug
    ][:4]
    return render_template("article.html", article=art, related=related)


@app.route("/page/<slug>/")
def page(slug):
    pg = content.PAGES.get(slug)
    if not pg:
        abort(404)
    return render_template("page.html", page=pg)


@app.errorhandler(404)
def not_found(_e):
    return render_template("404.html"), 404


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
