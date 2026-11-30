# Solubility Analysis

Analysis of experimental gas-solubility data using the reusable models provided by [`transport-models`](https://github.com/SimoneGnaccarini/transport-models).

This repository contains **experimental data and executable analysis scripts**. The reusable scientific functions are maintained separately in `transport-models` so that they can also be used by other research projects.

## Repository structure

```text
solubility-analysis/
├── EXP_DATA/           # experimental input data, generally CSV files
├── SOLUBILITY/         # executable analysis scripts
├── OUTPUT/             # generated figures and results; created locally
├── requirements.txt    # Python dependencies
├── .gitignore          # files that Git must not track
└── README.md           # installation and usage instructions
```

## Requirements

Install the following programs before continuing:

- **Python 3.10 or later**: <https://www.python.org/downloads/>
- **Git**: <https://git-scm.com/downloads>
- An internet connection for the first installation

Check the installation:

```bash
python --version
git --version
```

On macOS/Linux, if `python` is not recognized, try:

```bash
python3 --version
```

## First installation

### 1. Download the repository

Open Terminal on macOS/Linux or PowerShell on Windows and run:

```bash
git clone https://github.com/SimoneGnaccarini/solubility-analysis.git
cd solubility-analysis
```

All the following commands must be run from the `solubility-analysis` folder.

### 2. Create a virtual environment

A virtual environment keeps this project's packages separate from the rest of the computer.

#### macOS/Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
```

#### Windows PowerShell

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

After activation, `(.venv)` should appear at the beginning of the command line.

If PowerShell blocks activation, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

This changes the policy only for the current PowerShell session.

### 3. Install the dependencies

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

The `requirements.txt` file must include all external packages used by the analysis and the correct GitHub dependency for `transport-models`.

For example, the `transport-models` line should have this form:

```text
transport-models @ git+https://github.com/SimoneGnaccarini/transport-models.git@master
```

For reproducible research, replace `master` with a validated release tag or exact commit hash when one is available.

### 4. Verify the installation

Check the installed packages:

```bash
python -m pip check
python -m pip show transport-models
```

`python -m pip check` should print:

```text
No broken requirements found.
```

Then verify that the analysis script can at least be loaded by Python:

```bash
python -m py_compile SOLUBILITY/main.py
```

If the command finishes without printing an error, Python can parse the file and find no syntax errors. This does not yet prove that the complete analysis works.

## Run the analysis

From the repository root, with the virtual environment active, run:

```bash
python SOLUBILITY/main.py
```

Do not run the command from inside the `SOLUBILITY` folder unless the code is explicitly designed for that working directory. Running from the repository root helps relative paths resolve consistently.

## How to recognize a successful run

A complete run is successful only if:

1. the command ends without a Python traceback;
2. the expected files are written to `OUTPUT/`;
3. generated tables contain plausible numerical values rather than empty columns, `NaN`, or infinities;
4. generated figures open correctly;
5. the terminal returns to the command prompt with exit code zero.

On macOS/Linux, inspect the exit code immediately after the run with:

```bash
echo $?
```

On Windows PowerShell:

```powershell
$LASTEXITCODE
```

A value of `0` indicates that the program ended normally.

## Input data

Place input files in `EXP_DATA/` without changing the expected filenames or column headers.

Before running the analysis, verify:

- the file format is the one expected by the script, normally CSV;
- decimal numbers use the expected decimal separator;
- column names match those used by the Python code;
- units match those expected by the model;
- files are not open exclusively in another program.

Document the required filenames, columns, and units here once they are fixed. A recommended table is:

| File | Required columns | Units | Description |
|---|---|---|---|
| `example.csv` | `column_1`, `column_2` | specify units | replace with the real input specification |

## Generated results

The analysis should save generated files in `OUTPUT/`. This folder can normally be excluded from Git if every result can be reproduced from the tracked code and input data.

Do not edit generated output files manually. Change the input data or the analysis code and run the script again.

## Running the project again

After closing Terminal or restarting the computer, the environment must be reactivated.

### macOS/Linux

```bash
cd path/to/solubility-analysis
source .venv/bin/activate
python SOLUBILITY/main.py
```

### Windows PowerShell

```powershell
cd path\to\solubility-analysis
.venv\Scripts\Activate.ps1
python SOLUBILITY/main.py
```

## Updating the project

Save or commit your own modifications before updating. Then, from the repository root:

```bash
git pull
python -m pip install -r requirements.txt
```

Reinstalling the requirements is important when dependencies or the validated `transport-models` version have changed.

## Clean installation test

To check the project as if it were installed on a new computer, use a temporary folder outside your normal project copy:

```bash
mkdir clean-install-test
cd clean-install-test
git clone https://github.com/SimoneGnaccarini/solubility-analysis.git
cd solubility-analysis
```

Create a new virtual environment, install `requirements.txt`, and run the analysis using the instructions above. Do not copy your existing `.venv`, `OUTPUT`, or untracked local files into this test folder.

A proper clean-install test should be performed on:

- the operating system used by the intended user;
- a supported Python version;
- a fresh virtual environment;
- only files obtained from GitHub.

## Troubleshooting

### `git` is not recognized

Install Git from <https://git-scm.com/downloads>, close and reopen Terminal/PowerShell, then run:

```bash
git --version
```

### `python` is not recognized on Windows

Try:

```powershell
py --version
```

When installing Python from python.org, enable **Add Python to PATH**.

### `No module named ...`

Make sure the virtual environment is active, then reinstall the dependencies:

```bash
python -m pip install -r requirements.txt
python -m pip check
```

### Transport Models cannot be installed

Confirm that `requirements.txt` uses the real repository address and not `USERNAME`:

```text
transport-models @ git+https://github.com/SimoneGnaccarini/transport-models.git@master
```

Also confirm that Git is installed:

```bash
git --version
```

### Input file not found

Run the script from the repository root and check the exact filename, capitalization, and extension in `EXP_DATA/`. File names are case-sensitive on many systems.

### Output folder not found

The script should create it when necessary. In Python, this is commonly done with:

```python
from pathlib import Path

OUTPUT_DIR = Path(__file__).resolve().parents[1] / "OUTPUT"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
```

## Reproducibility recommendations

- Pin the validated `transport-models` version to a release tag or exact commit.
- Keep raw input data unchanged.
- Record Python and package versions used for published results.
- Add at least one automated end-to-end test that runs on a small example dataset.
- Consider a GitHub Actions workflow that performs installation and tests on every push.
