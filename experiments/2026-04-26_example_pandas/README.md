# Example Pandas Experiment

## Goal
Demonstrate how to load a CSV file using pandas, compute summary statistics, and group data by a categorical column. This experiment shows how to work with the shared dataset located in the project's `data/` directory.

## How to run

1. Create and activate a virtual environment in this directory:
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```
   > **Windows PowerShell**
   > <details>
   > <summary>Click to expand</summary>
   >
   > ```powershell
   > python -m venv .venv
   > .venv\Scripts\Activate.ps1
   > ```
   > </details>

2. Install the dependencies for this experiment:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the experiment:
   ```bash
   python main.py
   ```

## Notes
- I tried loading the CSV using an absolute path first, but relative paths (`../../data/sample_students.csv`) are better for portability across machines.
- What broke: Initially forgot to install pandas in the local venv, which threw a `ModuleNotFoundError`.
- What I learned: Using `groupby()` with `.mean()` is a clean way to compute averages per category in one pass.