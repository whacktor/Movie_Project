import html
import os


def _movie_card_html(title, year, rating, poster_url):
    """Return HTML for a single movie card."""
    safe_title = html.escape(str(title))
    safe_year = html.escape(str(year))
    safe_rating = html.escape(str(rating))

    poster = poster_url or ""
    poster_attr = html.escape(poster)

    # Fallback: if no poster, use an empty img (CSS can handle it) or a placeholder
    img_tag = f'<img class="poster" src="{poster_attr}" alt="{safe_title} poster">' if poster else \
              f'<div class="poster poster--empty">No poster</div>'

    return f"""
    <div class="movie">
      {img_tag}
      <h2 class="movie-title">{safe_title}</h2>
      <p class="movie-year">Year: {safe_year}</p>
      <p class="movie-rating">Rating: {safe_rating}</p>
    </div>
    """.strip()


def generate_website(movies, template_path="_static/index_template.html", output_path="index.html",
                     site_title="My Movie Database"):
    """
    Generate an index.html website from a template.

    movies: dict like {title: {"year": ..., "rating": ..., "poster_url": ...}, ...}
    Replaces:
      __TEMPLATE_TITLE__
      __TEMPLATE_MOVIE_GRID__
    """
    if not os.path.exists(template_path):
        raise FileNotFoundError(f"Template not found: {template_path}")

    with open(template_path, "r", encoding="utf-8") as f:
        template = f.read()

    cards = []
    for title, info in movies.items():
        cards.append(
            _movie_card_html(
                title=title,
                year=info.get("year"),
                rating=info.get("rating"),
                poster_url=info.get("poster_url"),
            )
        )

    movie_grid_html = "\n".join(cards)

    html_out = template.replace("__TEMPLATE_TITLE__", site_title)
    html_out = html_out.replace("__TEMPLATE_MOVIE_GRID__", movie_grid_html)

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(html_out)