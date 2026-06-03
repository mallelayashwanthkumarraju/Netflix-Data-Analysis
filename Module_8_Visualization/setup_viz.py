# --- THE ARTIST'S STUDIO SETUP ---
import pandas as pd
import matplotlib.pyplot as plt # The standard alias for Matplotlib
import seaborn as sns           # The standard alias for Seaborn

print("--- VISUALIZATION TOOLBOX CHECK ---")

# 1. CHECK LIBRARIES
print(f"✅ Pandas Version: {pd.__version__}")
print(f"✅ Matplotlib Version: {plt.matplotlib.__version__}")
print(f"✅ Seaborn Version: {sns.__version__}")

# 2. CHECK CANVAS
# We will verify that Python can actually open a window to draw in.
# We create a dummy "Figure" (Blank Page) but won't show it yet.
fig = plt.figure()
print(f"✅ Canvas Created: {fig}")

# 3. CHECK DATA
try:
    df = pd.read_csv("netflix_cleaned.csv")
    print(f"✅ Data Loaded: {df.shape[0]} rows ready for plotting.")
except FileNotFoundError:
    print("❌ Error: netflix_cleaned.csv not found. Please copy it from Module 7.")

print("\n--- STUDIO READY ---")
print("You are ready to paint.")