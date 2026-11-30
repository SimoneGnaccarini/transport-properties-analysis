# Solubility Analysis

Python project for fitting experimental gas-solubility data, printing fitted parameters in the terminal, and generating scientific plots.

This repository uses the separate [`transport-models`](https://github.com/SimoneGnaccarini/transport-models) package for the mathematical models and fitting functions.

---

## Repository structure

```text
solubility-analysis/
├── README.md
├── requirements.txt
├── .gitignore
├── EXP_DATA/
│   ├── __init__.py
│   └── PIM_DMPB_QTB_CO2.py
├── SOLUBILITY/
│   ├── __init__.py
│   └── 01_solubility_PIM_CO2.py
└── OUTPUT/
```

The folders have the following purposes:

- `EXP_DATA/` contains the experimental datasets used by the analysis scripts.
- `SOLUBILITY/` contains the executable Python scripts for fitting the data and generating plots.
- `OUTPUT/` contains generated figures and numerical results. This folder may be created automatically when the analysis is run.
- `requirements.txt` lists all required Python packages and the validated version of `transport-models`.

---

## Requirements

The project requires:

- Python 3.10 or later;
- Python 3.12 recommended;
- Git;
- pip;
- an Internet connection during the initial installation.

The required Python packages are installed automatically from `requirements.txt`.

---

# Installation

## 1. Install Git, Python, and Visual Studio Code

### Windows PowerShell

Open PowerShell and run:

```powershell
winget install --id Git.Git -e
winget install --id Python.Python.3.12 -e
winget install --id Microsoft.VisualStudioCode -e
```

Close and reopen PowerShell, then verify the installation:

```powershell
git --version
py --version
code --version
```

### macOS

Check whether Git and Python are already available:

```bash
git --version
python3 --version
```

If macOS asks to install the Command Line Tools, accept the installation. Git can also be installed with:

```bash
xcode-select --install
```

Install Visual Studio Code from its official website if it is not already installed.

---

## 2. Clone the repository

Open a terminal and run:

```bash
git clone https://github.com/SimoneGnaccarini/solubility-analysis.git
cd solubility-analysis
```

To open the project in Visual Studio Code:

```bash
code .
```

Alternatively, in Visual Studio Code:

1. press `Ctrl+Shift+P` on Windows or `Cmd+Shift+P` on macOS;
2. select `Git: Clone`;
3. paste:

```text
https://github.com/SimoneGnaccarini/solubility-analysis.git
```

4. choose a local folder;
5. open the cloned repository.

---

## 3. Create a virtual environment

The virtual environment keeps the packages required by this project separate from other Python installations.

Run the following commands from the root of the repository, where `requirements.txt` is located.

### Windows PowerShell

```powershell
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
```

If PowerShell reports that script execution is disabled, run:

```powershell
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
```

Close and reopen PowerShell, then activate the environment again:

```powershell
.venv\Scripts\Activate.ps1
```

### macOS or Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
```

After activation, the terminal prompt should begin with:

```text
(.venv)
```

---

## 4. Install the dependencies

With the virtual environment active, run:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

The `requirements.txt` file should contain the packages required by the executable scripts, for example:

```text
numpy>=1.26,<3
scipy>=1.11,<2
matplotlib>=3.8,<4
rich>=13,<15
transport-models @ git+https://github.com/SimoneGnaccarini/transport-models.git@v0.1.0
```

The last line installs the validated `v0.1.0` version of `transport-models` directly from GitHub. It is not necessary to clone `transport-models` separately.

---

## 5. Verify the installation

Run:

```bash
python -c "import numpy; import scipy; import matplotlib; import rich; import transport_models; print('Installation successful')"
```

Expected output:

```text
Installation successful
```

Check the installed model-package version:

```bash
python -c "import transport_models; print(transport_models.__version__)"
```

Expected output for the initial validated release:

```text
0.1.0
```

---

## 6. Select the Python interpreter in Visual Studio Code

1. press `Ctrl+Shift+P` on Windows or `Cmd+Shift+P` on macOS;
2. search for `Python: Select Interpreter`;
3. select the interpreter located inside `.venv`.

Typical paths are:

```text
Windows: .venv\Scripts\python.exe
macOS:   .venv/bin/python
```

---

# Running the analysis

Always run the analysis from the root of the repository, not from inside the `SOLUBILITY` folder.

The terminal should show `(.venv)` before the command prompt.

Run:

```bash
python SOLUBILITY/01_solubility_PIM_CO2.py
```

If the executable file has a different name, replace `01_solubility_PIM_CO2.py` with the actual filename.

For example:

```bash
python SOLUBILITY/main.py
```

The script performs the following operations:

1. imports the experimental data from `EXP_DATA`;
2. imports the mathematical functions from `transport_models`;
3. fits the selected solubility model using SciPy;
4. prints the fitted parameters and error metrics in the terminal;
5. generates the solubility plot;
6. saves figures and numerical results.

Generated files should be saved in:

```text
OUTPUT/
```

Possible output files include:

```text
OUTPUT/
├── 01_solubility_PIM_CO2_image.png
├── 01_solubility_PIM_CO2_image.pdf
└── 01_solubility_PIM_CO2_results.npz
```

---

# Experimental data

The experimental data are stored in Python modules inside `EXP_DATA`.

Example:

```text
EXP_DATA/PIM_DMPB_QTB_CO2.py
```

The executable imports the dataset with:

```python
import EXP_DATA.PIM_DMPB_QTB_CO2 as PIM_CO2
```

The data module contains arrays such as:

```python
P_first_run = np.array([...])
C_first_run = np.array([...])
err_C_first_run = np.array([...])
```

Before running a new analysis, verify that:

- pressure and concentration units are correct;
- `P`, `C`, and `err_C` have the same number of elements;
- diffusivity arrays and their uncertainties have compatible lengths;
- the executable imports the correct file from `EXP_DATA`.

---

# Using the transport models

The analysis scripts import the model package with:

```python
import transport_models.solubility_model as sol_models
```

Example model evaluation:

```python
C_fit = sol_models.Park_model(
    k_h,
    C_prime,
    b,
    K_agg,
    n,
    pressure,
)
```

Example error calculation:

```python
nrmse = sol_models.NRMSE(
    experimental_concentration,
    predicted_concentration,
    number_of_points,
)
```

The model functions should not be copied manually into this repository. They are installed from the version specified in `requirements.txt`.

---

# Daily workflow

Before starting work, open a terminal in the repository folder.

## 1. Download the latest changes

```bash
git pull
```

## 2. Activate the virtual environment

### Windows PowerShell

```powershell
.venv\Scripts\Activate.ps1
```

### macOS or Linux

```bash
source .venv/bin/activate
```

## 3. Update the installed packages if `requirements.txt` changed

```bash
python -m pip install --upgrade -r requirements.txt
```

## 4. Run the analysis

```bash
python SOLUBILITY/01_solubility_PIM_CO2.py
```

## 5. Deactivate the environment when finished

```bash
deactivate
```

---

# Updating `transport-models`

The version used by this project is fixed in `requirements.txt`.

For example:

```text
transport-models @ git+https://github.com/SimoneGnaccarini/transport-models.git@v0.1.0
```

If the validated version is updated to `v0.1.1`, replace the line with:

```text
transport-models @ git+https://github.com/SimoneGnaccarini/transport-models.git@v0.1.1
```

Then reinstall the project dependencies:

```bash
python -m pip install --upgrade -r requirements.txt
```

Verify the installed version:

```bash
python -c "import transport_models; print(transport_models.__version__)"
```

---

# Saving changes to GitHub

Changes made locally are not uploaded automatically.

Before modifying the project:

```bash
git pull
```

After completing a coherent modification:

```bash
git status
git add .
git commit -m "Describe the change clearly"
git push
```

Examples of useful commit messages:

```text
Add PIM CO2 experimental dataset
Update Park-model initial parameters
Fix diffusivity uncertainty array
Improve solubility plot labels
Add new solubility analysis script
```

Do not commit:

- `.venv/`;
- `__pycache__/`;
- passwords, tokens, or API keys;
- confidential data without authorization;
- temporary files generated by Python or Visual Studio Code.

---

# Troubleshooting

## `ModuleNotFoundError: No module named 'transport_models'`

Make sure the virtual environment is active, then run:

```bash
python -m pip install -r requirements.txt
```

Check the package:

```bash
python -m pip show transport-models
```

---

## `ModuleNotFoundError: No module named 'EXP_DATA'`

Run the script from the repository root:

```bash
cd path/to/solubility-analysis
python SOLUBILITY/01_solubility_PIM_CO2.py
```

Do not run the script after changing directory to `SOLUBILITY`.

---

## `git: command not found` or Git is not recognized

### Windows

```powershell
winget install --id Git.Git -e
```

Close and reopen the terminal, then verify:

```powershell
git --version
```

### macOS

```bash
xcode-select --install
```

---

## `Could not resolve host: github.com`

This indicates a network or DNS problem rather than an error in the repository.

Check the connection:

```bash
ping github.com
```

Try opening GitHub in a browser, reconnecting to Wi-Fi, or temporarily disabling a VPN before repeating `git pull`, `git push`, or the package installation.

---

## The plot is not displayed

First check whether the figure was saved in:

```text
OUTPUT/
```

The script may save the graph even if no interactive window is displayed.

The plotting section should include commands similar to:

```python
plt.savefig(
    OUTPUT_DIR / "01_solubility_PIM_CO2_image.png",
    dpi=600,
    bbox_inches="tight",
)
plt.show()
```

---

## Recreate the virtual environment

If the environment is damaged, it can be deleted and recreated without deleting the source code or experimental data.

### Windows PowerShell

```powershell
deactivate
Remove-Item -Recurse -Force .venv
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### macOS or Linux

```bash
deactivate
rm -rf .venv
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

---

# Quick start

## Windows PowerShell

```powershell
git clone https://github.com/SimoneGnaccarini/solubility-analysis.git
cd solubility-analysis
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python SOLUBILITY/01_solubility_PIM_CO2.py
```

## macOS or Linux

```bash
git clone https://github.com/SimoneGnaccarini/solubility-analysis.git
cd solubility-analysis
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python SOLUBILITY/01_solubility_PIM_CO2.py
```

---

# Author

Simone Gnaccarini

PhD research code for experimental gas-solubility analysis, model fitting, and scientific data visualization.
