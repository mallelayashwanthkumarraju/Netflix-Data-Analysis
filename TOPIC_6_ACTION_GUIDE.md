# Topic 6: The Source Control Tab - Action Item Guide

## 📋 Mission: The Visual Inspection

### Setup Complete ✅
- ✅ `experiment.txt` created with content:
  ```
  This is a test
  Added second line for the diff view
  ```
- ✅ `start_project.py` created with:
  ```python
  print("Update!")
  ```

---

## 🎯 Step-by-Step Instructions

### Step 1️⃣: Open VS Code
- Open VS Code if not already open
- Ensure you're in the repository folder: `agents-website-task-automation`

### Step 2️⃣: Locate the Source Control Tab
- Look at the **left sidebar** (Activity Bar)
- Find the **Branch icon** (should have a blue number badge)
- It looks like: `⎇` or a split line with circles
- **Click it** to open the Source Control pane

### Step 3️⃣: View the Changes
You should see files listed under "Changes":
- `experiment.txt` → **U (Untracked)** or **M (Modified)**
- `start_project.py` → **M (Modified)**

### Step 4️⃣: Open the Diff View
- **Single-click** on `experiment.txt` in the Source Control list
- A **split-screen window** will open:
  - **Left side (Red)**: Old version (Before)
  - **Right side (Green)**: New version (After)
- You'll see the green highlighted line: `Added second line for the diff view`

### Step 5️⃣: Take a Screenshot
- Take a screenshot of the **split-screen diff view**
- Make sure the **green highlighted line** is visible
- Save it as `my_first_diff.png` in your project root

---

## ✨ What You're Observing

The **Diff View** shows:
- What changed in the file
- Green = additions
- Red = deletions
- Gray = unchanged context

This is Git's way of helping you review changes before saving them permanently!

---

## 📝 Status Tracking

- [ ] Step 1: Open VS Code
- [ ] Step 2: Open Source Control Tab
- [ ] Step 3: View the Changes list
- [ ] Step 4: Click experiment.txt and view Diff
- [ ] Step 5: Take screenshot of split-screen
- [ ] Step 6: Save as `my_first_diff.png`

---

## 🚀 Next Topic
Once complete, proceed to **Topic 7: Staging Changes (git add)**
