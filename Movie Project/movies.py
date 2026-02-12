import random
import statistics
import sys
import requests
import movie_storage_sql as storage
import omdb_api
import website_generator

def ask_rating():
    """Ask the user for a rating between 0 and 10 and return it as float."""
    try:
        value = float(input("Enter your rating (0-10): "))
    except ValueError:
        print("Invalid input. Please enter a number.")
        return None

    if value < 0 or value > 10:
        print("Rating must be between 0 and 10.")
        return None

    return value


def load_movies_or_none():
    """Load movies from the database; return None if an error occurs."""
    try:
        return storage.list_movies()
    except Exception as e:
        print(f"Database error: {e}")
        return None


def command_list_movies():
    """List all movies."""
    movies = load_movies_or_none()
    if movies is None:
        return

    print(f"--- {len(movies)} movies in total ---")
    for title, info in movies.items():
        poster = info.get("poster_url") or "-"
        print(f"{title} ({info['year']}) rating: {info['rating']} | poster: {poster}")


def command_add_movie():
    """Add a movie using OMDb (user enters only the title)."""
    title_input = input("Enter a movie title: ").strip()
    if not title_input:
        print("Title cannot be empty.")
        return

    try:
        movie = omdb_api.fetch_movie_by_title(title_input)
    except requests.RequestException:
        print("OMDb API is not reachable (connection error). Check your internet and try again.")
        return
    except ValueError as e:
        print(f"OMDb returned invalid data: {e}")
        return

    if movie is None:
        print("Movie not found on OMDb.")
        return

    storage.add_movie(
        movie["title"],
        movie["year"],
        movie["rating"],
        movie["poster_url"],
    )


def command_delete_movie():
    """Delete a movie by title."""
    title = input("Enter a movie you want to delete: ").strip()
    if not title:
        print("Title cannot be empty.")
        return
    storage.delete_movie(title)


def command_update_movie():
    """Update a movie's rating manually (kept as requested)."""
    title = input("Enter a movie you want to update: ").strip()
    if not title:
        print("Title cannot be empty.")
        return

    rating = ask_rating()
    if rating is None:
        return

    storage.update_movie(title, rating)


def command_statistics():
    """Show rating statistics."""
    movies = load_movies_or_none()
    if movies is None:
        return
    if not movies:
        print("There are no movies in your database.")
        return

    ratings = [info["rating"] for info in movies.values()]
    average = statistics.mean(ratings)
    median = statistics.median(ratings)
    max_rating = max(ratings)
    min_rating = min(ratings)

    best = [t for t, info in movies.items() if info["rating"] == max_rating]
    worst = [t for t, info in movies.items() if info["rating"] == min_rating]

    print("\nHere are your Statistics:")
    print(f"Median rating: {median:.2f}")
    print(f"Average rating: {average:.2f}")
    print("Best movie(s): " + ", ".join(best) + f" ({max_rating})")
    print("Worst movie(s): " + ", ".join(worst) + f" ({min_rating})")


def command_random_movie():
    """Pick and show a random movie."""
    movies = load_movies_or_none()
    if movies is None:
        return
    if not movies:
        print("There are no movies in your database.")
        return

    title, info = random.choice(list(movies.items()))
    print(f"Your Movie for tonight is: {title} ({info['year']}), {info['rating']} rating")


def command_search_movie():
    """Search movies by title substring, exact rating, or exact year."""
    query = input("Please enter the movie title, rating, or year you want to search: ").strip()
    movies = load_movies_or_none()
    if movies is None:
        return

    found = []
    for title, info in movies.items():
        if (
            query.lower() in title.lower()
            or query == str(info["rating"])
            or query == str(info["year"])
        ):
            found.append((title, info))

    if found:
        for title, info in found:
            print(f"The movie {title} ({info['year']}) with a rating {info['rating']} was found in your database.")
    else:
        print("The Movie / Rating / Year you entered is not on the list")


def command_sort_movies():
    """Sort movies by rating (high to low)."""
    movies = load_movies_or_none()
    if movies is None:
        return

    print("\nMovies sorted by rating (high to low):")
    for title, info in sorted(movies.items(), key=lambda x: x[1]["rating"], reverse=True):
        print(f"{title} ({info['year']}): {info['rating']}")


def command_generate_website():
    """Generate the website (index.html) from the template."""
    movies = load_movies_or_none()
    if movies is None:
        return

    try:
        website_generator.generate_website(
            movies,
            template_path="_static/index_template.html",
            output_path="index.html",
            site_title="My Movie Database",
        )
        print("Website was generated successfully.")
    except FileNotFoundError as e:
        print(e)
    except Exception as e:
        print(f"Website generation failed: {e}")


def main():
    while True:
        print("\n--- Your Movie Database ---")
        print("0. Exit")
        print("1. List movies")
        print("2. Add movie (OMDb)")
        print("3. Delete movie")
        print("4. Update movie rating")
        print("5. Statistics")
        print("6. Random movie")
        print("7. Search movie")
        print("8. Sort movies by rating")
        print("9. Generate Website")
        choice = input("Choose an option: ").strip()

        if choice == "0":
            print("Goodbye!")
            sys.exit(0)
        elif choice == "1":
            command_list_movies()
        elif choice == "2":
            command_add_movie()
        elif choice == "3":
            command_delete_movie()
        elif choice == "4":
            command_update_movie()
        elif choice == "5":
            command_statistics()
        elif choice == "6":
            command_random_movie()
        elif choice == "7":
            command_search_movie()
        elif choice == "8":
            command_sort_movies()
        elif choice == "9":
            command_generate_website()
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()