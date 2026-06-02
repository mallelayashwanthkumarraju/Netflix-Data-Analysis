# --- CREATING A PYTHON LIST ---

# 1. DECLARING A LIST
# A List is defined by Square Brackets [ ]
# Items inside are separated by commas (,)
# Here, 'netflix_queue' is the Variable Name, and the list is the Value.
netflix_queue = [
    "The Matrix",       # Item 0: String
    "Inception",        # Item 1: String
    "Stranger Things",  # Item 2: String
    "The Crown"         # Item 3: String
]
# Note: You can put the list on one line or multiple lines.
# Multi-line (like above) is easier to read for humans.

# 2. VERIFYING THE DATA
# Let's print the entire list to the terminal to see what it looks like.
print("--- MY FULL LIST ---")
print(netflix_queue)

# 3. CHECKING THE TYPE
# We use type() to prove to ourselves that Python sees this as a 'list', not just text.
print("\n") # Prints a blank line
print("--- DATA TYPE CHECK ---")
print(type(netflix_queue))
