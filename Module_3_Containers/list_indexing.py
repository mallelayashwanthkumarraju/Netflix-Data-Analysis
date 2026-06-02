# --- LIST INDEXING (FETCHING DATA) ---

# 1. THE SETUP
# Let's create our list of movies again.
# Remember:
# "The Matrix" is at Index 0
# "Inception" is at Index 1
# "Stranger Things" is at Index 2
# "The Crown" is at Index 3
netflix_queue = ["The Matrix", "Inception", "Stranger Things", "The Crown"]

# 2. FETCHING THE FIRST ITEM (Index 0)
# We use Square Brackets [ ] right after the variable name to ask for a specific spot.
first_movie = netflix_queue[0]
print(f"The first movie in the list is: {first_movie}")

# 3. FETCHING THE THIRD ITEM (Index 2)
# Common Beginner Mistake: Thinking the 3rd movie is at [3]. It is actually [2].
third_movie = netflix_queue[2]
print(f"The third movie in the list is: {third_movie}")

# 4. THE MAGIC TRICK (Negative Indexing)
# Python allows you to count BACKWARDS from the end.
# -1 is always the LAST item.
last_movie = netflix_queue[-1]
print(f"The very last movie is: {last_movie}")
