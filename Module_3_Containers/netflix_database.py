# --- THE DATABASE STRUCTURE (LIST OF DICTIONARIES) ---

# 1. CREATING THE DATABASE
# We start with a List [] because we have multiple movies.
# Inside the List, we place Dictionaries {} to hold the details.
netflix_library = [
    {
        "title": "Stranger Things",
        "year": 2016,
        "rating": 8.7,
        "genre": "Sci-Fi"
    }, # Don't forget the comma between dictionaries!
    {
        "title": "The Crown",
        "year": 2016,
        "rating": 8.6,
        "genre": "Drama"
    },
    {
        "title": "Squid Game",
        "year": 2021,
        "rating": 8.0,
        "genre": "Thriller"
    }
]

# 2. ACCESSING DATA (CHAINING)
# We want the Title of the FIRST movie.
# Step A: Get the first item (Index 0) -> This gives us the whole Dictionary.
first_movie_data = netflix_library[0]
# Step B: Get the Title from that Dictionary.
first_title = first_movie_data["title"]

print(f"First Movie: {first_title}")

# 3. THE PRO SHORTCUT
# You don't need two steps. You can chain them: [index][key]
# Let's get the rating of the LAST movie (Squid Game).
sq_rating = netflix_library[-1]["rating"]

print(f"Squid Game Rating: {sq_rating}")

# 4. ADDING A NEW MOVIE
# Since the 'database' is just a list, we can use .append()!
new_entry = {
    "title": "Black Mirror",
    "year": 2011,
    "rating": 8.8,
    "genre": "Sci-Fi"
}
netflix_library.append(new_entry)

print(f"\nLibrary Size: {len(netflix_library)} movies")

second_movie_year= netflix_library[1]["year"]
print(f"The Crown was released in: {second_movie_year}")