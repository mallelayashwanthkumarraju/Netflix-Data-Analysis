# --- CLEANING DATA FOR PLOTTING ---
import pandas as pd

# 1. LOAD DATA
df = pd.read_csv("netflix_cleaned.csv")

print("--- 1. FILTERING: MOVIES ONLY ---")
movies_df = df[df['type'] == 'Movie'].copy()

print(f"Movies selected: {movies_df.shape[0]}")

# Remove rows where duration is missing
movies_df = movies_df.dropna(subset=['duration'])

print("\n--- 2. SURGERY: REMOVING TEXT ---")
movies_df['duration_clean'] = movies_df['duration'].str.replace(' min', '', regex=False)

print("After removing text (It is still a String!):")
print(movies_df[['duration', 'duration_clean']].head(3))

print("\n--- 3. CASTING: STRING TO NUMBER ---")
try:
    movies_df['duration_int'] = movies_df['duration_clean'].astype(int)
    print("✅ Conversion Successful!")
except ValueError as e:
    print(f"❌ Error: {e}")

print("\n--- 4. FINAL VERIFICATION ---")
print(movies_df.info())

print("\n--- 5. INSPECT OUTLIERS (Sanity Check) ---")
print(movies_df['duration_int'].describe())

print("\n--- 6. CHECK FOR MISSING VALUES ---")
print(movies_df['duration_int'].isna().sum())