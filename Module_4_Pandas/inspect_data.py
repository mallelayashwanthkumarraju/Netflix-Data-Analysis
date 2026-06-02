# --- INSPECTING DATA (HEAD & TAIL) ---
import pandas as pd
import os
script_dir = os.path.dirname(__file__)
csv_path = os.path.join(script_dir, "netflix_titles.csv")
df = pd.read_csv(csv_path)

print("--- DATA LOADED SUCCESSFULLY ---")

# 2. THE HEAD (First 5 Rows)
# .head() shows the first 5 rows by default.
# It helps you check: "Did the column names load correctly?"
print("\n--- THE HEAD (Top 5) ---")
print(df.head())

# 3. CUSTOM HEAD
# You can put a number inside the parentheses to see more.
print("\n--- THE TOP 3 ROWS ONLY ---")
print(df.head(3))

# 4. THE TAIL (Last 5 Rows)
# .tail() shows the bottom of the dataset.
# It helps you check: "Is the data complete? Do we have data from 2024?"
print("\n--- THE TAIL (Bottom 5) ---")
print(df.tail())
