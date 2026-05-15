# --- MODULE 3 FINAL PROJECT: DATA STRUCTURES ---
import pprint # Import the pretty print tool

# 1. SETUP: Create a List of Dictionaries (The Database)
netflix_library = [
    {"title": "Stranger Things", "year": 2016, "genre": "Sci-Fi", "rating": 8.7},
    {"title": "The Crown", "year": 2016, "genre": "Drama", "rating": 8.6},
    {"title": "Ozark", "year": 2017, "genre": "Thriller", "rating": 8.5},
    {"title": "Squid Game", "year": 2021, "genre": "Thriller", "rating": 8.0}
]

# 2. MODIFY: Add a new movie (Append)
new_movie = {"title": "Wednesday", "year": 2022, "genre": "Horror", "rating": 8.1}
netflix_library.append(new_movie)
print(f"Added 'Wednesday'. Total movies: {len(netflix_library)}")

# 3. MODIFY: Remove the last movie (Pop)
removed_movie = netflix_library.pop()
print(f"Removed '{removed_movie['title']}' from the library.")

# 4. ACCESS: Slicing the Top 2
top_picks = netflix_library[0:2] # Start at 0, stop BEFORE 2

# 5. OUTPUT: Display results clearly
print("\n--- TOP PICKS ---")
pprint.pprint(top_picks)

print("\n--- FULL LIBRARY (Clean) ---")
pprint.pprint(netflix_library)
