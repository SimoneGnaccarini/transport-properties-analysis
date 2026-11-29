Solubility Analysis
Analysis of experimental gas-solubility data using the transport-models Python package.

Repository structure
EXP_DATA/      Experimental data in CSV format
SOLUBILITY/    Executable analysis scripts
OUTPUT/        Generated figures and results, not tracked by Git
Requirements
Python 3.10 or later
Git
Access to the private transport-models repository
Installation
Clone the repository:

git clone https://github.com/USERNAME/solubility-analysis.git
cd solubility-analysis
Create a virtual environment:

macOS/Linux
python3 -m venv .venv
source .venv/bin/activate
Windows PowerShell
py -m venv .venv
.venv\Scripts\Activate.ps1
Install the dependencies:

python -m pip install --upgrade pip
python -m pip install -r requirements.txt
Run the analysis
From the repository root:

python SOLUBILITY/main.py
Update the project
Before starting work:

git pull
Model package version
The currently validated model version is defined in requirements.txt.