# Transport Properties Analysis

Analysis of experimental gas-transport properties, including solubility, diffusivity, and permeability, using the reusable models provided by [`transport-models`](https://github.com/SimoneGnaccarini/transport-models).

This repository contains **experimental data and executable analysis scripts**. Reusable scientific functions and models are maintained separately in `transport-models` so that they can also be used in other research projects.

## Repository structure

```text
transport-properties-analysis/
├── EXP_DATA/           # Experimental input data, generally CSV files
├── SOLUBILITY/         # Executable solubility-analysis scripts
├── OUTPUT/             # Generated figures and results, created locally
├── requirements.txt    # Python dependencies
├── .gitignore          # Files and folders that Git must not track
└── README.md           # Installation and usage instructions
```

## Requirements

Install the following programs before continuing:

- **Python 3.10 or later**: <https://www.python.org/downloads/>
- **Git**: <https://git-scm.com/downloads>
- An internet connection for the first installation

Check that Python and Git are installed by running:

```bash
python --version
git --version
```

On macOS or Linux, if `python` is not recognized, try:

```bash
python3 --version
```

On Windows, if `python` is not recognized, try:

```powershell
py --version
```

## First installation

The following procedure is required only the first time the project is installed.

### 1. Download the repository

Create a folder in which to store the Python projects.

To keep the installation simple, the following commands create a folder named `python_code` on the Desktop.

#### macOS/Linux

Open Terminal and run:

```bash
cd ~/Desktop
mkdir -p python_code
cd python_code
```

#### Windows PowerShell

Open PowerShell and run:

```powershell
cd $HOME\Desktop
mkdir python_code
cd python_code
```

Clone the repository:

```bash
git clone https://github.com/SimoneGnaccarini/transport-properties-analysis.git
cd transport-properties-analysis
```

All the following installation and execution commands must be run from the root of the `transport-properties-analysis` repository.

### 2. Create a virtual environment

A virtual environment keeps the packages required by this project separate from the other Python packages installed on the computer.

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

For example:

```text
(.venv) user@computer transport-properties-analysis %
```

If PowerShell blocks activation, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

This changes the execution policy only for the current PowerShell session.

### 3. Install the dependencies

With the virtual environment active, install all the packages required by the project:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

The installation may take a few minutes. Do not close Terminal or PowerShell until the command has finished.

If the installation completes without an error message, continue with the verification steps below.

### 4. Verify the installation

Check that the installed packages have compatible dependencies:

```bash
python -m pip check
```

The expected result is:

```text
No broken requirements found.
```

Check that `transport-models` was installed:

```bash
python -m pip show transport-models
```

The command should display information about the installed package, including its name, version, and installation location.

Check the syntax of the analysis script:

```bash
python -m py_compile SOLUBILITY/solubility_PIM_DMPB_QTB_CO2.py
```

If this command finishes without printing an error, Python has not found syntax errors in the script.

This syntax check does not prove that the complete analysis works. The complete analysis must also be executed.

## Run the analysis

From the repository root, with the virtual environment active, run:

```bash
python SOLUBILITY/solubility_PIM_DMPB_QTB_CO2.py
```

Run the command from the root of `transport-properties-analysis`, not from inside the `SOLUBILITY` folder. This ensures that relative paths to input data and output folders are interpreted consistently.

## How to recognize a successful run

A complete run is successful if:

1. the command ends without a Python traceback;
2. the expected files are written to `OUTPUT/`;
3. generated tables contain plausible numerical values rather than empty columns, `NaN`, or infinite values;
4. generated figures open correctly;
5. the terminal returns to the command prompt with exit code zero.

On macOS/Linux, check the exit code immediately after running the analysis:

```bash
echo $?
```

On Windows PowerShell:

```powershell
$LASTEXITCODE
```

A value of `0` indicates that the program ended normally.

An exit code of zero only confirms that Python completed the script without reporting an unhandled error. The scientific validity of the generated results must still be checked.

## Input data

Input data are stored in:

```text
EXP_DATA/
```

Do not change the expected filenames or column headers unless the corresponding analysis script is also updated.

Before running an analysis, verify that:

- the required input file is present in `EXP_DATA/`;
- the filename and extension are correct;
- the column names match those expected by the Python script;
- the numerical decimal separator is correct;
- pressure, temperature, solubility, diffusivity, and permeability use the units expected by the script;
- missing values are handled correctly;
- the raw experimental data have not been modified accidentally.

File and folder names can be case-sensitive, particularly on Linux systems.

## Generated results

The analysis should save generated files in:

```text
OUTPUT/
```

The `OUTPUT` folder can be excluded from Git if all its contents can be reproduced from the tracked code and input data.

Do not edit generated output files manually. To change the results, modify the input data or the analysis settings and run the script again.

## Running the project again

After the first installation, it is not necessary to recreate the virtual environment or reinstall all dependencies every time the analysis is run.

After closing Terminal or restarting the computer, follow these steps:

1. open Terminal or PowerShell;
2. move into the repository folder;
3. reactivate the existing virtual environment;
4. run the desired analysis script.

### macOS/Linux

```bash
cd ~/Desktop/python_code/transport-properties-analysis
source .venv/bin/activate
python SOLUBILITY/solubility_PIM_DMPB_QTB_CO2.py
```

### Windows PowerShell

```powershell
cd $HOME\Desktop\python_code\transport-properties-analysis
.venv\Scripts\Activate.ps1
python SOLUBILITY/solubility_PIM_DMPB_QTB_CO2.py
```

When the work is finished, the virtual environment can optionally be deactivated:

```bash
deactivate
```

The dependencies do not need to be reinstalled unless:

- `requirements.txt` has changed;
- the required version of `transport-models` has changed;
- the `.venv` folder has been deleted;
- a new virtual environment has been created.

## Updating an existing local copy

This section is only needed when a newer version of the project has been published on GitHub.

It is not necessary to update the repository every time the analysis is run.

First, move into the repository folder.

### macOS/Linux

```bash
cd ~/Desktop/python_code/transport-properties-analysis
```

### Windows PowerShell

```powershell
cd $HOME\Desktop\python_code\transport-properties-analysis
```

Check whether the local repository contains modifications:

```bash
git status
```

If Git reports:

```text
nothing to commit, working tree clean
```

download the latest changes from GitHub:

```bash
git pull --rebase
```

If `requirements.txt` has changed, activate the virtual environment and update the installed dependencies.

### macOS/Linux

```bash
source .venv/bin/activate
python -m pip install --upgrade -r requirements.txt
python -m pip check
```

### Windows PowerShell

```powershell
.venv\Scripts\Activate.ps1
python -m pip install --upgrade -r requirements.txt
python -m pip check
```

The dependencies do not need to be reinstalled when only analysis scripts, input data, or documentation have changed.

If `git status` reports local modifications, commit or save them before running:

```bash
git pull --rebase
```

If Git reports a conflict, do not delete files and do not use `git push --force`.

## Clean installation test

This section is intended primarily for the repository owner and contributors.

A clean-installation test verifies whether the project can be installed using only the files available on GitHub, without relying on packages, data, or configuration files already present on the developer's computer.

Start from a temporary folder outside the normal project copy.

### macOS/Linux

```bash
cd ~/Desktop
mkdir -p clean-install-test
cd clean-install-test
git clone https://github.com/SimoneGnaccarini/transport-properties-analysis.git
cd transport-properties-analysis
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pip check
python SOLUBILITY/solubility_PIM_DMPB_QTB_CO2.py
```

### Windows PowerShell

```powershell
cd $HOME\Desktop
mkdir clean-install-test
cd clean-install-test
git clone https://github.com/SimoneGnaccarini/transport-properties-analysis.git
cd transport-properties-analysis
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pip check
python SOLUBILITY/solubility_PIM_DMPB_QTB_CO2.py
```

Do not copy the existing `.venv`, `OUTPUT`, or untracked local files into the clean-test folder.

A proper clean-installation test should use:

- the operating system used by the intended user;
- a supported Python version;
- a newly created virtual environment;
- only files obtained from GitHub.

## Troubleshooting

### `git` is not recognized

Install Git from:

<https://git-scm.com/downloads>

Close and reopen Terminal or PowerShell, then run:

```bash
git --version
```

### `python` is not recognized on Windows

Try:

```powershell
py --version
```

When installing Python from <https://www.python.org/downloads/>, enable the option **Add Python to PATH** if it is displayed by the installer.

### PowerShell does not activate the virtual environment

Run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

The policy change applies only to the current PowerShell session.

### `No module named ...`

Verify that the virtual environment is active.

The command line should begin with:

```text
(.venv)
```

Then reinstall and check the dependencies:

```bash
python -m pip install --upgrade -r requirements.txt
python -m pip check
```

### `transport-models` cannot be installed

First, verify that Git is installed:

```bash
git --version
```

Then try installing the project dependencies again:

```bash
python -m pip install --upgrade -r requirements.txt
```

If the error persists, inspect the complete error message shown in Terminal or PowerShell.

### Input file not found

Make sure that:

- the command is being run from the root of `transport-properties-analysis`;
- the required file is present in `EXP_DATA/`;
- the filename is spelled correctly;
- uppercase and lowercase letters match;
- the file extension is correct.

Run the analysis from the repository root:

```bash
python SOLUBILITY/solubility_PIM_DMPB_QTB_CO2.py
```

### Output folder not found

The analysis script should automatically create the `OUTPUT` folder if it does not exist.

If the folder is not created, verify that the Python script contains equivalent instructions:

```python
from pathlib import Path

OUTPUT_DIR = Path(__file__).resolve().parents[1] / "OUTPUT"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
```

Adding this example to the README does not modify the Python script. The output-folder creation must be implemented in the analysis code itself.

### Divergent Git branches

If `git pull` reports:

```text
You have divergent branches and need to specify how to reconcile them.
```

first check the repository status:

```bash
git status
```

If all local changes have been committed or saved, run:

```bash
git pull --rebase
```

If Git reports a conflict, resolve the conflicting files before continuing. Do not use `git push --force` unless you fully understand the consequences.

## Notes for maintainers

This section is intended for the repository owner and contributors. It is not required for users who only want to run the analysis.

### Managing dependencies

The `requirements.txt` file must include all external packages imported by the analysis scripts.

The current installation of `transport-models` can be defined in `requirements.txt` using its GitHub repository:

```text
transport-models @ git+https://github.com/SimoneGnaccarini/transport-models.git@master
```

The `master` branch can change over time. For reproducible analyses, replace `master` with a validated release tag or exact commit hash.

Example using a release tag:

```text
transport-models @ git+https://github.com/SimoneGnaccarini/transport-models.git@v0.1.0
```

Use this line only after the `v0.1.0` tag has actually been created in the `transport-models` repository.

Example using an exact commit:

```text
transport-models @ git+https://github.com/SimoneGnaccarini/transport-models.git@COMMIT_HASH
```

Replace `COMMIT_HASH` with the complete Git commit hash of the validated version.

Do not copy the example containing `COMMIT_HASH` directly into `requirements.txt` without replacing the placeholder.

### Reproducibility

To improve reproducibility:

- keep the original experimental data unchanged;
- document all required input filenames, column names, and units;
- record the Python version used for validated analyses;
- pin `transport-models` to a release tag or exact commit;
- run the project in a clean virtual environment before publishing results;
- add an automated end-to-end test using a small example dataset;
- consider using GitHub Actions to test installation and execution after each push.

### Testing supported Python versions

Do not claim compatibility with every version later than Python 3.10 unless those versions have been tested.

After testing, document the verified versions explicitly. For example:

```text
Tested with Python 3.10, 3.11, and 3.12.
```

### Expected maintenance checks

Before publishing a new validated version:

1. create a fresh virtual environment;
2. install the dependencies from `requirements.txt`;
3. run `python -m pip check`;
4. run all analysis scripts on representative datasets;
5. inspect the generated numerical results and figures;
6. create a release tag in `transport-models`;
7. update the required `transport-models` version in `requirements.txt`;
8. repeat the clean-installation test.

## License

This project is distributed under the MIT License. See the LICENSE file for the complete license text.

The software is provided without warranty. Users are responsible for verifying that the models, assumptions, units, and numerical results are appropriate for their application.