# --- FINAL PROJECT: THE CLEANING PIPELINE ---
import pandas as pd
import os

print("--- PIPELINE STARTED ---")

# 1. LOAD (Extract)
# We read the raw data
input_file = "netflix_titles.csv"
output_file = "netflix_cleaned.csv"

if not os.path.exists(input_file):
    print(f"❌ Error: {input_file} not found.")
    exit()

df = pd.read_csv(input_file)
print(f"✅ Loaded Raw Data: {df.shape[0]} rows")

# 2. CLEAN (Transform)

# Step A: Remove Duplicates
initial_rows = df.shape[0]
df = df.drop_duplicates()
print(f"   - Removed {initial_rows - df.shape[0]} duplicates.")

# Step B: Handle Missing Data (Strategy: Fill)
# We fill missing directors and countries with placeholders
df['director'] = df['director'].fillna("Unknown")
df['country'] = df['country'].fillna("World")
print(f"   - Filled missing values in 'director' and 'country'.")

# Step C: Handle Missing Data (Strategy: Drop)
# We drop rows where critical data (Date Added or Rating) is missing
# We cannot guess these, so we purge them.
df = df.dropna(subset=['date_added', 'rating'])
print(f"   - Dropped rows with missing 'date_added' or 'rating'.")

# Step D: Standardize Text
# Clean the 'country' column (strip spaces and Title Case)
df['country'] = df['country'].str.strip().str.title()
print(f"   - Standardized text in 'country' column.")

# Step E: Fix Data Types
# Ensure release_year is an Integer (it usually is, but we force it to be safe)
df['release_year'] = df['release_year'].astype(int)
print(f"   - Enforced integer type on 'release_year'.")

# 3. SAVE (Load)
# We save the clean dataframe to a NEW file.
# index=False prevents Pandas from adding that annoying 0,1,2 column to the CSV.
df.to_csv(output_file, index=False)

print("\n--- PIPELINE FINISHED ---")
print(f"✅ Clean Data Saved to: {output_file}")
print(f"📊 Final Shape: {df.shape}")
