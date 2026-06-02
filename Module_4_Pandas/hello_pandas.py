# --- HELLO PANDAS (IMPORT & ALIAS) ---

# 1. THE IMPORT
# We import the library 'pandas' and give it the standard nickname 'pd'.
import pandas as pd

# 2. CREATING DATA
# Let's make a simple Python Dictionary first.
data = {
    "Movie": ["Inception", "Titanic", "Avatar"],
    "Rating": [9.0, 7.9, 7.8]
}

# 3. THE MAGIC TRANSFORMATION
# We use 'pd' to access the DataFrame tool.
# A DataFrame is Pandas' fancy word for "Table" or "Spreadsheet".
df = pd.DataFrame(data)

# 4. VIEW THE RESULT
print("--- MY FIRST DATAFRAME ---")
print(df)

# 5. VERIFY THE ALIAS
# This proves that 'pd' is indeed working as a shortcut.
print("\nPandas Version used:", pd.__version__)


data = {
    "favorite_foods": ["Pizza", "Sushi", "Tacos"],
    "price": [10, 20, 5]
}

df = pd.DataFrame(data)
print(df)