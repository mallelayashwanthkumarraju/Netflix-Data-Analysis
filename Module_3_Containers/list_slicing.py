# --- LIST SLICING (SUBSETS OF DATA) ---

# 1. THE DATASET
# Here is a list of 10 movies/shows.
# Indices: 0, 1, 2, 3, 4, 5, 6, 7, 8, 9
netflix_top_10 = [
    "Stranger Things",  # 0
    "The Crown",        # 1
    "Ozark",            # 2
    "Squid Game",       # 3
    "Bridgerton",       # 4
    "The Witcher",      # 5
    "Narcos",           # 6
    "Black Mirror",     # 7
    "Dark",             # 8
    "Mindhunter"        # 9
]

# 2. SLICING THE "TOP 5"
# Syntax: list[start : stop]
# IMPORTANT: The 'stop' number is EXCLUSIVE.
# To get items 0, 1, 2, 3, 4... we must stop at 5.
top_5 = netflix_top_10[0:5] 
print("--- TOP 5 TRENDING ---")
print(top_5)

# 3. SLICING THE MIDDLE (Items 5, 6, 7)
# We want to start at Index 5 and stop BEFORE Index 8.
middle_batch = netflix_top_10[5:8]
print("\n--- MIDDLE OF THE PACK ---")
print(middle_batch)

# 4. SLICING TO THE END
# If you leave the 'stop' number empty, Python goes all the way to the end.
# This gets everything from Index 7 to the end.
bottom_tier = netflix_top_10[7:]
print("\n--- THE LAST FEW ---")
print(bottom_tier)

#top 3 trending movies
top_3 = netflix_top_10[0:3]
print("\n ---- Top 3 Trending Movies ----")
print(top_3)