# --- THE PROBLEM WITH VARIABLES ---

# Imagine we want to store a user's "My List" (Queue).
# WITHOUT Lists, we have to create a new variable for every single movie.

movie_1 = "The Matrix"       # Storing the first movie
movie_2 = "Inception"        # Storing the second movie
movie_3 = "Interstellar"     # Storing the third movie
movie_4 = "The Dark Knight"  # Storing the fourth movie

# Now, imagine trying to print all of them.
# We have to type every single variable name manually.
print("--- MY NETFLIX QUEUE ( The Hard Way) ---")
print(movie_1)
print(movie_2)
print(movie_3)
print(movie_4)

# THE ISSUE:
# If Netflix adds 5,000 new movies, we would need 5,000 new lines of code just to print them!
# This is not scalable.

print("\n") # Prints a blank line
print("--- THE SOLUTION (Preview) ---")
print("In the next lesson, we will replace all these lines with 1 List.")
