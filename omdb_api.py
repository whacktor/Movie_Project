import requests
from config import API_KEY

BASE_URL = "http://www.omdbapi.com/"


def fetch_movie_by_title(title):
    params = {"apikey": API_KEY, "t": title}
    response = requests.get(BASE_URL, params=params, timeout=10)
    response.raise_for_status()

    data = response.json()

    if data.get("Response") != "True":
        return None

    omdb_title = data.get("Title")
    omdb_year = data.get("Year")
    imdb_rating = data.get("imdbRating")
    poster_url = data.get("Poster")

    try:
        year_int = int(str(omdb_year)[:4])
    except Exception as e:
        raise ValueError(f"Invalid year from OMDb: {omdb_year}") from e

    # imdbRating can be "N/A"
    if imdb_rating in (None, "N/A"):
        rating_float = 0.0
    else:
        try:
            rating_float = float(imdb_rating)
        except Exception as e:
            raise ValueError(f"Invalid rating from OMDb: {imdb_rating}") from e

    if poster_url == "N/A":
        poster_url = None

    return {
        "title": omdb_title,
        "year": year_int,
        "rating": rating_float,
        "poster_url": poster_url,
    }