# --- FILTERING AND EXPORTING (THE USA SUBSET) ---
import pandas as pd

# 1. LOAD THE GLOBAL EVIDENCE
df = pd.read_csv("netflix_cleaned.csv")
print(f"🌎 Global Dataset Size: {df.shape[0]} rows")

print("\n--- 2. APPLYING THE FILTER ---")
# We use .str.contains to find "United States" anywhere in the country column.
# na=False ensures we don't crash on missing values.
# case=False ensures we catch lowercase typos (though our clean data should be fine).
usa_mask = df['country'].str.contains("United States", na=False, case=False)

# Create the subset dataframe
usa_df = df[usa_mask]

print(f"🇺🇸 USA Content Found: {usa_df.shape[0]} rows")
print("Preview:")
print(usa_df[['title', 'country']].head(3))

print("\n--- 3. EXPORTING THE SUBSET ---")
# We save this focused data to a new CSV.
# index=False prevents that annoying extra column of numbers (0, 1, 2...).
output_filename = "netflix_usa.csv"
usa_df.to_csv(output_filename, index=False)

print(f"✅ Success! Saved filtered data to: {output_filename}")
print("   You can now send this file to the Marketing Team.")

