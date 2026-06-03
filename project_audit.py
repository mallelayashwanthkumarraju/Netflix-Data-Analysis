# --- THE FINAL INVENTORY (PROJECT AUDIT) ---
import os

print("--- 1. STARTING PROJECT AUDIT ---")
print("Scanning current folder for key deliverables...")

# The list of files that MUST exist for your portfolio to be complete.
# (These are the files we created in Module 8 and 9)
required_files = [
    "netflix_cleaned.csv",       # The Data
    "plot_trend.py",             # The Line Chart Script
    "genre_dashboard.py",        # The Bar Chart Script
    "netflix_trend_final.png",   # The Line Chart Image
    "genre_dashboard.png"        # The Bar Chart Image
]

# We also check for "Junk" files that look unprofessional
junk_extensions = [".tmp", ".log", ".bak"]

missing_count = 0
found_count = 0

# Check for Required Files
print("\n--- CHECKING REQUIRED FILES ---")
for filename in required_files:
    # os.path.exists() returns True if the file is there
    if os.path.exists(filename):
        print(f"✅ FOUND: {filename}")
        found_count += 1
    else:
        print(f"❌ MISSING: {filename}")
        missing_count += 1

# Check for Junk (Optional)
print("\n--- CHECKING FOR JUNK ---")
files_in_folder = os.listdir() # Get a list of ALL files
for file in files_in_folder:
    for ext in junk_extensions:
        if file.endswith(ext):
            print(f"⚠️  RECOMMEND DELETE: {file}")

print("\n--- AUDIT RESULT ---")
if missing_count == 0:
    print("🚀 SUCCESS: All core files are present. Ready for GitHub!")
else:
    print(f"⚠️  WARNING: You are missing {missing_count} file(s).")
    print("   Please locate them or re-run your previous scripts to generate them.")
