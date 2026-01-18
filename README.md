# PyQuickTutorial

A Python tutorial project demonstrating modular code architecture, basic algorithms, and visualizations. This project is designed to teach students how to organize code into packages (`src/` and `utils/`) and handle complex imports professionally.

## Project Structure

```text
.
├── my_code.py           # Main entry point for logic
├── plots.py             # Main entry point for visualizations
├── pyproject.toml         # Package configuration (The "Magic" file)
├── Requirements.txt       # External dependencies (Matplotlib, etc.)
├── src/                   # Core Logic Package
│   ├── formatters.py      # UI and Text styling
│   └── math_utils.py      # Math and Statistics
├── utils/                 # Utility Package
│   └── file_helper.py     # File IO operations
└── more_examples/         # Advanced demos
    └── call_my_modules.py # Demonstration of cross-directory imports
```

## Getting Started

### 1. Setup the Environment
```bash
# Create and activate virtual environment
python3 -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# Install external dependencies
pip install -r Requirements.txt
```

### 2. The Professional Setup (Editable Install)
To allow scripts in `more_examples/` to find modules in `src/` and `utils/` without messy path hacking, install the project in **editable mode**:

```bash
pip install -e .
```
*This "links" your folders to the virtual environment so they can be imported from anywhere.*

---

## Usage Examples

- **Run Logic**: `python my_code.py`
- **Run Plots**: `python plots.py`
- **Run Subdirectory Example**: `python more_examples/call_my_modules.py`

---

## Troubleshooting

### "ModuleNotFoundError: No module named 'src'"
If you see this error after running a script, check the following:

#### 1. Verify the "Source" (Virtual Environment)
Ensure you are actually using the Python interpreter inside your `.venv`.
- **Mac/Linux**: Run `which python`
- **Windows**: Run `where python`
- **Fix**: It should point to `.../pyQuickTutorial/.venv/bin/python`. If it points to a system path (like `/usr/bin/python`), run `source .venv/bin/activate` again.

#### 2. Check the Package Registration
Run `pip list`. You should see `pyquicktutorial` listed with a path pointing to your project folder. If it is missing, run:
```bash
pip install -e .
```

#### 3. Ensure `pyproject.toml` is correct
If `pip` doesn't "see" your folders, ensure your `pyproject.toml` explicitly identifies them:
```toml
[tool.setuptools]
packages = ["src", "utils"]
```

#### 4. The `__init__.py` files
Python requires a file named `__init__.py` (it can be empty) inside every folder you wish to import from. Ensure these exist:
- `src/__init__.py`
- `utils/__init__.py`

#### 5. Clean stale metadata
If you renamed folders recently, old "egg-info" might conflict. Run:
```bash
rm -rf src/*.egg-info *.egg-info
pip install -e .
```

---

## License
See LICENSE file.