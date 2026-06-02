# --- CHECKING & REMOVING DUPLICATES ---
import pandas as pd

# 1. LOAD THE DATA
df = pd.read_csv("netflix_titles.csv")

print("--- DUPLICATE DETECTION STARTED ---")
initial_count = df.duplicated().sum()
print(f"Duplicates in raw file: {initial_count}")
# (Likely 0, because this is a high-quality dataset)

# 2. LET'S MAKE A MESS (For Learning Purposes)
# We will verify if the file is clean. If it is, let's ADD a duplicate
# so we can see the tool working.
if initial_count == 0:
    print("\n...Data is too clean! Creating a fake duplicate for practice...")
    # We take the first row (head(1)) and append it to the end of the dataframe
    duplicate_row = df.head(1)
    df = pd.concat([df, duplicate_row], ignore_index=True)

# 3. DETECT DUPLICATES
# .duplicated() checks every row. If it's identical to a previous one, it returns True.
# .sum() counts the True values.
dup_count = df.duplicated().sum()
print(f"⚠️ Current Duplicates Found: {dup_count}")

# 4. REMOVE DUPLICATES
# This command keeps the FIRST occurrence and deletes the clones.
# We must assign it back to 'df' to save the change.
df = df.drop_duplicates()

# 5. VERIFY
final_count = df.duplicated().sum()
print(f"✅ Duplicates After Cleaning: {final_count}")

# Check the shape to ensure we are back to normal
print(f"Final Row Count: {df.shape[0]}")
