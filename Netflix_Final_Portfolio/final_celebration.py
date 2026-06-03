# --- THE FINAL CELEBRATION (COURSE CONCLUSION) ---
import time
import sys

def print_slow(text):
    """Makes text appear like a typewriter for dramatic effect."""
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(0.04)
    print()

print("--- 🎓 NETFLIX DATA ANALYST CERTIFICATION ---")

# 1. INPUT: Capture your achievement details
student_name = input("Enter your full name: ")
repo_url = input("Paste your GitHub Repository URL here: ")

print("\nVerifying submission...")
time.sleep(1)
print(" compiling assets...")
time.sleep(1)
print(" finalizing portfolio...")
time.sleep(1)

# 2. THE CERTIFICATE OUTPUT
print("\n" + "="*50)
print(f"      ✨ CERTIFICATE OF COMPLETION ✨")
print("="*50)
print(f"\nAwarded To:   {student_name.upper()}")
print(f"Track:        Python Data Analysis & Visualization")
print(f"Project:      The Netflix Duration Trend")
print(f"Status:       PUBLISHED")
print("-" * 50)
print(f"EVIDENCE LINK:")
print(f"{repo_url}")
print("-" * 50)

print_slow(f"\nCongratulations, {student_name}!")
print_slow("You have moved from 'Consumer' to 'Creator'.")
print_slow("Take this link. Put it on your LinkedIn. Own your skills.")
print_slow("Class dismissed.")
print("="*50)
