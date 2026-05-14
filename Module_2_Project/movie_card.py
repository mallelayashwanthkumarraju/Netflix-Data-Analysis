# --- NETFLIX MOVIE DATA CARD GENERATOR ---

# 1. INPUT SECTION
# We use the input() function to ask the user for data and store it in variables.
print("--- NETFLIX DATA INGESTION STARTED ---") # Prints a welcome message to the terminal

title = input("Enter Movie Title: ") # Prompts user for text and saves it to variable 'title'
year = input("Enter Release Year: ") # Prompts user for year and saves it to variable 'year'
director = input("Enter Director Name: ") # Prompts user for director and saves it to variable 'director'
rating = input("Enter IMDB Rating (0-10): ") # Prompts user for rating and saves it to variable 'rating'

# 2. PROCESSING SECTION
# We are converting the string "year" into an integer to ensure it's a number.
year_int = int(year) # Converts the text '2024' into the number 2024
# We calculate the age of the movie (assuming current year is 2026)
movie_age = 2026 - year_int # Subtracts release year from current year

# 3. OUTPUT SECTION (The Movie Card)
# We use f-strings (f"...") to mix text with our variables.
print("\n") # Prints a blank line for spacing
print("-----------------------------------") # Prints a decorative separator line
print(f"🎬 MOVIE CARD: {title.upper()}") # Prints the title in ALL CAPS using .upper()
print("-----------------------------------") # Prints a separator line
print(f"📅 Released: {year} ({movie_age} years ago)") # Prints year and calculated age
print(f"🎥 Director: {director}") # Prints the director's name
print(f"⭐ Rating:   {rating}/10") # Prints the rating
print("-----------------------------------") # Closing separator line
print("✅ Data stored successfully.") # Confirmation message
