# --- MODULE 7 SETUP: THE DETECTIVE'S OFFICE ---
import pandas as pd
import os

print("--- ANALYSIS WORKSPACE INITIALIZED ---")

# 1. DEFINE THE EVIDENCE FILE
csv_path = "netflix_cleaned.csv"

# 2. CHECK IF EVIDENCE EXISTS
if os.path.exists(csv_path):
    print(f"✅ Evidence found: {csv_path}")
    
    # 3. LOAD THE EVIDENCE
    df = pd.read_csv(csv_path)
    
    # 4. PRINT A SUMMARY
    print(f"📊 Dataset Size: {df.shape[0]} Rows, {df.shape[1]} Columns")
    print("Preview of Clean Data:")
    print(df.head(3))
    
else:
    print(f"❌ ERROR: Could not find {csv_path}")
    print("   Please copy the cleaned CSV from Module 6 into this folder.")
