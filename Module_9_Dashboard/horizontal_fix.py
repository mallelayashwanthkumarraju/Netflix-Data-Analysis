# --- THE HORIZONTAL FIX (plt.barh) ---
import pandas as pd
import matplotlib.pyplot as plt

# 1. PREPARE DATA
df = pd.read_csv("netflix_cleaned.csv")
top_10 = df['listed_in'].value_counts().head(10)

print("Data ready. Switching to Horizontal Mode...")

# 2. THE HORIZONTAL PLOT
plt.figure(figsize=(10, 6))

# plt.barh(y, width)
# y = The Categories (top_10.index) -> Goes on the Vertical Axis
# width = The Counts (top_10.values) -> Goes on the Horizontal Axis
# color='green' just to show it's different
plt.barh(top_10.index, top_10.values, color='green')

# 3. LABELS (Note: We swapped X and Y titles!)
plt.title("Top 10 Netflix Genres (Horizontal Fix)")
plt.xlabel("Number of Titles")  # X-Axis is now the numbers
plt.ylabel("Genre Name")        # Y-Axis is now the names

print("✅ Chart generated. Text should be readable now.")
plt.show()