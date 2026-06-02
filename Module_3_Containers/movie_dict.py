# --- INTRODUCTION TO DICTIONARIES ---

# 1. THE OLD WAY (Lists)
# It's hard to know what '2010' means here. Is it the year? The number of actors?
movie_list = ["Inception", 2010, 8.8, "Sci-Fi"]

# 2. THE NEW WAY (Dictionaries)
# A Dictionary uses Key-Value Pairs.
# Syntax: { key: value, key: value }
movie_metadata = {
    "title": "Inception",        # Key is "title", Value is "Inception"
    "release_year": 2010,        # Key is "release_year", Value is Integer 2010
    "imdb_rating": 8.8,          # Key is "imdb_rating", Value is Float 8.8
    "genre": "Sci-Fi",           # Key is "genre", Value is String "Sci-Fi"
    "director": "Christopher Nolan"
}

# 3. VERIFYING THE DATA
# Let's print the whole dictionary to see how Python stores it.
print("--- MOVIE METADATA ---")
print(movie_metadata)

# 4. CHECKING THE TYPE
# This proves it is a 'dict' (short for dictionary).
print("\n--- TYPE CHECK ---")
print(type(movie_metadata))
