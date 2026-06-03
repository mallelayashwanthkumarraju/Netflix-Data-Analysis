# --- DASHBOARD WORKSPACE SETUP ---
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

print("--- 1. DASHBOARD ENVIRONMENT CHECK ---")
# Check that our plotting libraries are ready
print(f"✅ Matplotlib Version: {plt.matplotlib.__version__}")
print(f"✅ Seaborn Version: {sns.__version__}")

# Check that the style engine works
try:
    sns.set_style("whitegrid")
    print("✅ Seaborn Style: 'whitegrid' applied successfully.")
except Exception as e:
    print(f"❌ Style Error: {e}")

print("\n--- 2. DATA INSPECTION (GENRES) ---")
filename = "netflix_cleaned.csv"

if os.path.exists(filename):
    df = pd.read_csv(filename)
    print(f"✅ Data Loaded: {df.shape[0]} rows.")
    
    # In this module, we focus on the 'listed_in' column (Genres).
    # Let's see what it looks like.
    print("\nPreview of Raw Genres (listed_in):")
    print(df['listed_in'].head(5))
    
    # Check for uniqueness
    unique_count = df['listed_in'].nunique()
    print(f"\nUnique Genre Combinations found: {unique_count}")
    print("Warning: Some rows have multiple genres (e.g., 'Action, Comedy').")
    print("We will handle this complexity in the next lesson!")
    
else:
    print(f"❌ Error: {filename} not found. Please copy it to this folder.")

print("\n--- WORKSPACE READY ---")
