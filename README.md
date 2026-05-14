# ZedPy Learning Environment

A hybrid Python workspace designed for learning, experimenting, and building projects. This environment combines the interactivity of Jupyter notebooks with the structure of traditional Python scripts, giving you the best of both worlds.

## 📁 Project Structure

- `notebooks/` — Jupyter notebooks for interactive coding, data exploration, and quick experiments.
- `scripts/` — Standard Python scripts for building reusable modules, automation, and larger projects.
- `lib/` — Custom libraries, utilities, and helper functions you create as you learn.
- `data/` — Datasets, CSV files, images, and other resources for your experiments.
- `experiments/` — Isolated, self-contained experiments with their own virtual environments and dependencies.
- `tests/` — Unit tests for the shared `lib/` utilities.
- `requirements.txt` — Shared dev tooling dependencies (Jupyter, pytest, ruff, black).
- `pyproject.toml` — Configuration for ruff and pytest.
- `README.md` — This guide.

## 🛠️ Setup Instructions

### 1. Ensure Python is Installed

You need Python 3.10 or higher. Verify with `python --version`.

### 2. Create a Root Virtual Environment

The root environment holds shared dev tools (Jupyter, pytest, ruff, black):

```bash
python -m venv venv
```

### 3. Activate the Root Environment

```bash
# bash (Linux / macOS / Git Bash)
source venv/Scripts/activate

# PowerShell (Windows)
venv\Scripts\Activate.ps1
```

### 4. Install Shared Dependencies

```bash
pip install -r requirements.txt
```

## 🚀 Two-Mode Workflow

This workspace supports two complementary modes:

### Mode 1: Shared Scaffolding (Root venv)

Use the root virtual environment for:

- **Interactive learning** with Jupyter notebooks in `notebooks/`
- **Running tests** against shared utilities in `lib/`
- **Code quality checks** with ruff and black
- **General Python exploration** without heavy dependencies

This mode is lightweight and fast to set up.

### Mode 2: Isolated Experiments (Per-experiment venvs)

Each experiment in `experiments/` gets its own virtual environment. This prevents dependency conflicts and keeps your workspace clean.

#### Why Isolate Experiments?

- **No conflicts**: Experiment A can use pandas 1.x while Experiment B uses pandas 2.x.
- **Reproducible**: Each experiment records its own dependencies.
- **Self-documenting**: Every experiment includes a README explaining what it does and what you learned.

#### Starting a New Experiment

1. **Copy the template**:

   ```bash
   # bash
   cp -r experiments/_template experiments/2026-04-26_my_experiment
   
   # PowerShell
   Copy-Item -Recurse experiments\_template experiments\2026-04-26_my_experiment
   ```

2. **Navigate into the experiment folder**:

   ```bash
   cd experiments/2026-04-26_my_experiment
   ```

3. **Create and activate a local virtual environment**:

   ```bash
   # bash
   python -m venv .venv
   source .venv/bin/activate
   
   # PowerShell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

4. **Install experiment-specific dependencies**:

   Edit `requirements.txt` to list any packages your experiment needs, then:

   ```bash
   pip install -r requirements.txt
   ```

5. **Run the experiment**:

   ```bash
   python main.py
   ```

6. **Document what you learned**:

   Update the `README.md` in your experiment folder. The "Notes" section is where you record what you tried, what broke, and key takeaways.

#### Naming Convention

Use `YYYY-MM-DD_topic` for experiment folder names:

- **Chronological sorting**: Folders naturally sort by date.
- **Clarity**: The date tells you when the experiment was created; the topic tells you what it covers.
- **Uniqueness**: Two experiments on the same topic on different days don't collide.

Examples:
- `2026-04-26_example_pandas`
- `2026-04-27_web_scraping`
- `2026-04-28_flask_api`

## 💡 Learning Workflow

1. **Explore**: Use Jupyter notebooks in `notebooks/` to test out new libraries, algorithms, or data formats without committing to a full experiment.
2. **Experiment**: Copy `_template/` to start an isolated experiment when you need dedicated dependencies or want to document your learning process.
3. **Refactor**: Once a notebook cell or experiment contains working, reusable logic, move it into a Python script in `scripts/` or a module in `lib/`.
4. **Practice**: Download or generate datasets and save them in `data/` to practice data manipulation, visualization, and analysis.
5. **Iterate**: Break things, debug them, and learn from the errors. The isolated environments ensure your experiments won't mess with your system-wide Python installation.

## 📚 Recommended Next Steps

1. **Try the notebook for guided learning**:
   Open `notebooks/01-getting-started.ipynb` in JupyterLab to see a quick tour of Python basics.

   ```bash
   jupyter lab
   ```

2. **Start an experiment**:
   Copy `experiments/_template/` to create your first isolated experiment. See the [experiments README](experiments/README.md) for detailed instructions.

3. **Move reusable code into lib/**:
   If you write something in an experiment that you want to reuse across multiple experiments, move it into the shared `lib/` directory. Code in `lib/` is available to all experiments via the root virtual environment.

## 🧪 Example Experiment

Check out `experiments/2026-04-26_example_pandas/` for a filled-in example that demonstrates how to load the shared dataset, compute summary statistics, and document your findings.

## 🧪 Running Tests

From the project root, run tests against the shared `lib/` utilities:

```bash
pytest
```

## 🧹 Cleanup

To deactivate a virtual environment, simply run:

```bash
deactivate
```

To remove an experiment you no longer need, delete its folder (including the `.venv/` subdirectory).

Happy coding! 🐍