"""
2026-04-26_example_pandas/main.py — Example pandas experiment.

This script demonstrates how to load a CSV file from the shared data/ directory
and compute summary statistics using pandas.

Run from this experiment directory after activating its venv:
    python main.py
"""

from pathlib import Path

import pandas as pd


def main():
    # Resolve the path to the shared sample data
    # This experiment lives in experiments/2026-04-26_example_pandas/
    # The CSV is at data/sample_students.csv (two levels up)
    data_path = Path(__file__).resolve().parent.parent.parent / "data" / "sample_students.csv"

    if not data_path.exists():
        print(f"Data file not found: {data_path}")
        print("Make sure the root data/sample_students.csv exists.")
        return

    # Load the CSV into a DataFrame
    df = pd.read_csv(data_path)

    # Print the full DataFrame for reference
    print("=" * 50)
    print("  Sample Students Dataset")
    print("=" * 50)
    print(df.to_string(index=False))
    print()

    # Compute summary statistics
    print("=" * 50)
    print("  Summary Statistics")
    print("=" * 50)

    # Mean age across all students
    mean_age = df["Age"].mean()
    print(f"  Mean Age: {mean_age:.1f}")

    # Mean score grouped by grade
    print()
    print("  Average Score by Grade:")
    score_by_grade = df.groupby("Grade")["Score"].mean()
    for grade, avg_score in score_by_grade.items():
        print(f"    Grade {grade}: {avg_score:.1f}")

    # Count of students per subject
    print()
    print("  Students per Subject:")
    subject_counts = df["Subject"].value_counts()
    for subject, count in subject_counts.items():
        print(f"    {subject}: {count}")

    print()
    print("=" * 50)
    print("  Experiment complete!")
    print("=" * 50)


if __name__ == "__main__":
    main()
