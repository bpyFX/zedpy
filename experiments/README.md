# Experiments Directory

This directory contains isolated, self-contained experiments. Each experiment is its own mini-project with its own virtual environment, dependencies, and documentation.

## Why Isolated Experiments?

When learning Python, you often need to try different libraries, versions, or approaches. Isolating each experiment prevents dependency conflicts and keeps your workspace clean.

- **No conflicts**: Experiment A can use pandas 1.x while Experiment B uses pandas 2.x.
- **Reproducible**: Each experiment records its own dependencies.
- **Self-documenting**: Every experiment includes a README explaining what it does and what you learned.

## How to Start a New Experiment

### 1. Copy the Template

Duplicate the `_template/` folder and rename it using the `YYYY-MM-DD_topic` convention:

```bash
cp -r experiments/_template experiments/2026-04-26_my_first_experiment
```

<details>
<summary>PowerShell alternative</summary>

```powershell
Copy-Item -Recurse experiments\_template experiments\2026-04-26_my_first_experiment
```

</details>

### 2. Set Up the Virtual Environment

Navigate into your new experiment folder and create a dedicated virtual environment:

```bash
cd experiments/2026-04-26_my_first_experiment
python -m venv .venv
```

Activate it:

```bash
# bash (Linux / macOS / Git Bash)
source .venv/bin/activate

# PowerShell (Windows)
.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

Edit `requirements.txt` to list any packages your experiment needs, then install them:

```bash
pip install -r requirements.txt
```

### 4. Run the Experiment

```bash
python main.py
```

### 5. Document What You Learned

Update the `README.md` in your experiment folder. The "Notes" section is where you record:

- What you tried
- What broke and how you fixed it
- Key takeaways
- Links to resources you consulted

## Naming Convention

Use `YYYY-MM-DD_topic` for experiment folder names. This provides:

- **Chronological sorting**: Folders naturally sort by date.
- **Clarity**: The date tells you when the experiment was created; the topic tells you what it covers.
- **Uniqueness**: Two experiments on the same topic on different days don't collide.

Examples:

- `2026-04-26_example_pandas`
- `2026-04-27_web_scraping`
- `2026-04-28_flask_api`

## Moving Code to lib/

If you write something in an experiment that you want to reuse across multiple experiments, move it into the shared `lib/` directory at the project root. Code in `lib/` is available to all experiments via the root virtual environment.

## Cleanup

To deactivate a virtual environment, simply run:

```bash
deactivate
```

To remove an experiment you no longer need, delete its folder (including the `.venv/` subdirectory).