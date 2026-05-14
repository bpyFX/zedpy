#!/usr/bin/env python3
"""
hello.py - Starter script for the ZedPy learning environment.

This script demonstrates basic Python concepts and shows you how to run
code in this project. Feel free to modify it, break it, and experiment!

Run this script from the terminal:
    python scripts/hello.py
"""

from pathlib import Path

# ------------------------------------------------------------------
# 1. Project Configuration
# ------------------------------------------------------------------
# Find the project root regardless of where the script is run from
PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"
LIB_DIR = PROJECT_ROOT / "lib"

print("=" * 60)
print("  🐍 Welcome to ZedPy Learning Environment!")
print("=" * 60)
print(f"  Project root: {PROJECT_ROOT}")
print(f"  Data directory: {DATA_DIR}")
print(f"  Library directory: {LIB_DIR}")
print()

# ------------------------------------------------------------------
# 2. Basic Python Concepts
# ------------------------------------------------------------------
print("--- Variables & Data Types ---")
name = "Learner"
level = "Beginner"
progress = 0.75
skills = ["Python", "Data Analysis", "Visualization"]

print(f"  Name: {name}")
print(f"  Level: {level}")
print(f"  Progress: {progress:.0%}")
print(f"  Skills: {', '.join(skills)}")
print()

# ------------------------------------------------------------------
# 3. Control Flow & Functions
# ------------------------------------------------------------------
print("--- Functions & Logic ---")


def calculate_learning_score(current_level: str, hours_practiced: int) -> float:
    """
    Calculate a mock learning score based on level and practice hours.
    """
    base_scores = {"Beginner": 10, "Intermediate": 50, "Advanced": 80}
    base = base_scores.get(current_level, 0)
    return min(base + (hours_practiced * 2), 100)


hours = 15
score = calculate_learning_score(level, hours)
print(f"  Practice hours: {hours}")
print(f"  Learning score: {score}/100")
print()

# ------------------------------------------------------------------
# 4. Working with Files & Directories
# ------------------------------------------------------------------
print("--- File System Interaction ---")
if DATA_DIR.exists():
    print(f"  ✅ Data directory exists: {DATA_DIR}")
    # List files in data directory
    files = list(DATA_DIR.iterdir())
    if files:
        print(f"  Files in data/: {', '.join(f.name for f in files)}")
    else:
        print("  (Data directory is empty. Add CSVs, JSONs, or images here!)")
else:
    print("  ⚠️  Data directory not found.")
print()

# ------------------------------------------------------------------
# 5. Next Steps
# ------------------------------------------------------------------
print("--- What to do next? ---")
print("  1. Modify this script and run it again!")
print("  2. Open a Jupyter notebook in the 'notebooks/' folder.")
print("  3. Download a dataset and save it in 'data/'.")
print("  4. Create a reusable module in 'lib/'.")
print("=" * 60)
