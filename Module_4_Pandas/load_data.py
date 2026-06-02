# --- LOADING DATA INTO A DATAFRAME ---

# 1. IMPORT PANDAS
import pandas as pd # The standard alias

print("--- NETFLIX DATA LOADER ---")

# 2. THE LOADING COMMAND
# We use pd.read_csv() to open the file and convert it into a DataFrame.
# We store this smart table in a variable commonly named 'df' (short for DataFrame).
import os
script_dir = os.path.dirname(__file__)
csv_path = os.path.join(script_dir, "netflix_titles.csv")
df = pd.read_csv(csv_path)

# 3. VERIFY THE TRANSFORMATION
# Let's prove that this is no longer just text.
print("\n--- DATA TYPE CHECK ---")
print(f"The variable 'df' is a: {type(df)}")
# You should see: <class 'pandas.core.frame.DataFrame'>

# 4. VIEW THE DATA
# When we print a DataFrame, Pandas tries to format it nicely.
print("\n--- THE DATA ---")
print(df)
