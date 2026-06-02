# --- MODIFYING LISTS (APPEND & POP) ---

# 1. THE SETUP
# Let's start with a user's watchlist containing 2 movies.
watchlist = ["The Matrix", "Inception"]
print(f"Current Watchlist: {watchlist}")

# 2. ADDING DATA (The .append() method)
# Imagine the user clicks the "Add to My List" button for a new movie.
# .append() ALWAYS adds the item to the END of the list.
new_movie = input("What movie do you want to add? ") # Ask user for a movie
watchlist.append(new_movie) # Adds the user's input to the list
print(f"Updated Watchlist: {watchlist}")

# 3. ADDING ANOTHER
# Let's add one more just to show the order.
watchlist.append("The Dark Knight")
print(f"Watchlist after auto-add: {watchlist}")

# 4. REMOVING DATA (The .pop() method)
# Imagine the user just finished watching the LAST movie in the list.
# .pop() removes the last item AND lets you save it to a variable (optional).
watched_movie = watchlist.pop() 
print(f"You just watched and removed: {watched_movie}")

# 5. FINAL STATE
# The list should now be smaller.
print(f"Final Watchlist: {watchlist}")
