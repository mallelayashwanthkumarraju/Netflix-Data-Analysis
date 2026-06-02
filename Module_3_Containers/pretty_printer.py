# --- PRETTY PRINTING (pprint) ---

# 1. THE IMPORT
# pprint is a standard Python library, but we must import it to use it.
import pprint

# 2. THE DATASET (Messy)
# A list of dictionaries. In real life, this could be 100 items long.
netflix_library = [
    {"title": "Stranger Things", "year": 2016, "seasons": 4, "rating": 8.7},
    {"title": "The Crown", "year": 2016, "seasons": 6, "rating": 8.6},
    {"title": "Squid Game", "year": 2021, "seasons": 1, "rating": 8.0},
    {"title": "Ozark", "year": 2017, "seasons": 4, "rating": 8.5}
]

# 3. THE UGLY WAY (Standard Print)
print("--- STANDARD PRINT (Hard to read) ---")
print(netflix_library) 
# Result: A long, wrapping line of text.

print("\n") # Blank line

# 4. THE PRETTY WAY (pprint)
print("--- PRETTY PRINT (Easy to read) ---")
# We use the module 'pprint' and the function 'pprint' inside it.
pprint.pprint(netflix_library)
# Result: Each dictionary gets its own line, and keys are sorted.
