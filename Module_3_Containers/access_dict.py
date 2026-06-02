# --- ACCESSING DICTIONARY DATA ---

# 1. THE DATASET
# A dictionary representing one specific movie.
movie = {
    "title": "Interstellar",
    "director": "Christopher Nolan",
    "year": 2014,
    "rating": 8.6
}

# 2. ACCESSING BY KEY
# Syntax: dictionary_variable["key_name"]
# We want just the title, not the whole dictionary.
print("--- MOVIE DETAILS ---")

movie_title = movie["title"]  # Grabs "Interstellar"
print(f"Title: {movie_title}")

movie_dir = movie["director"] # Grabs "Christopher Nolan"
print(f"Directed By: {movie_dir}")

# 3. DOING MATH WITH VALUES
# Since "rating" is a number (float), we can do math with it!
# Let's see if it's a "Top Rated" movie (Rating > 8.0).
current_rating = movie["rating"]
is_top_rated = current_rating > 8.0 # This creates a Boolean (True/False)

print(f"IMDB Rating: {current_rating}")
print(f"Is this a Top Rated movie? {is_top_rated}")
