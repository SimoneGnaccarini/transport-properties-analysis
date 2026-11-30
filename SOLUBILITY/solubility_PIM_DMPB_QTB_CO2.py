# ---------------------------------------------------- IMPORTS ---------------------------------------------------- #

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from rich.console import Console
from rich.table import Table
from scipy.optimize import minimize

import sys

# ... altri import standard ...

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import EXP_DATA.PIM_DMPB_QTB_CO2 as PIM_CO2
import transport_models.solubility_models as sol_models

#import EXP_DATA.PIM_DMPB_QTB_CO2 as PIM_CO2
#import transport_models.solubility_model as sol_models


# ---------------------------------------------------- PATHS ------------------------------------------------------ #

PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUTPUT_DIR = PROJECT_ROOT / "OUTPUT"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


# ---------------------------------------------------- SETTINGS --------------------------------------------------- #


console = Console()

plot = "PIM DMPB QTB"


# ------------------------------------------------------ FIT FUMASEP ------------------------------------------------------------------ #


P_fit = np.linspace(0, 0.05, 100)
k_h_guess = 1.0
C_prime_guess = 1
b_guess = 1
K_agg_guess = 1.0
n_guess = 1.0
params = np.array([k_h_guess, C_prime_guess, b_guess, K_agg_guess, n_guess])

# Minimization method
result_PIM = minimize(sol_models.weighted_residual_Park, params, args=(PIM_CO2.P, PIM_CO2.C, PIM_CO2.err_C), method='Nelder-Mead')
k_h_PIM_CO2 = result_PIM.x[0]
C_prime_PIM_CO2 = result_PIM.x[1]
b_PIM_CO2 = result_PIM.x[2]
K_agg_PIM_CO2 = result_PIM.x[3]
n_PIM_CO2 = result_PIM.x[4]

# Concentration calculation
C_fit_PIM_CO2 = sol_models.Park_model(k_h_PIM_CO2, C_prime_PIM_CO2, b_PIM_CO2, K_agg_PIM_CO2, n_PIM_CO2, P_fit)

# Normal root mean square error calculation
N_points_PIM_CO2 = len(PIM_CO2.C)
NRMSE_PIM_CO2 = sol_models.NRMSE(PIM_CO2.C, (sol_models.Park_model(k_h_PIM_CO2, C_prime_PIM_CO2, b_PIM_CO2, K_agg_PIM_CO2, n_PIM_CO2, PIM_CO2.P)), N_points_PIM_CO2)


# ------------------------------------------------------ FIT SUSTAINION --------------------------------------------------------------- #


# Minimization method.
#result_Sus = minimize(sol_models.weighted_residual_henry, k_h_guess, args=(sus_N2.P, sus_N2.C, sus_N2.err_C), method='Nelder-Mead')
#k_h_Sus_N2 = result_Sus.x[0]

# Concentration calculation
#C_fit_Sus_N2 = sol_models.henry(k_h_Sus_N2, P_fit)

# Normal root mean square error calculation
#N_points_Sus_N2 = len(sus_N2.C)
#NRMSE_Sus_N2 = sol_models.NRMSE(sus_N2.C, (sol_models.henry(k_h_Sus_N2, sus_N2.P)), N_points_Sus_N2)


# ------------------------------------------------ PRINT TABLE IN TERMINAL ------------------------------------------------------------- #


# Print first result table in Rich:
table = Table(title="\nFitting Park model", header_style="bold magenta", border_style="dim",)
table.add_column("Polymer", style="bold blue", justify="left")
table.add_column("k_h [cm³ STP / cm³ pol · bar]", style="green", justify="right")
table.add_column("C prime", style="green", justify="right")
table.add_column("b", style="green", justify="right")
table.add_column("K_agg", style="green", justify="right")
table.add_column("n", style="green", justify="right")
table.add_column("NRMSE", style="yellow", justify="right")

table.add_row("PIM DMPB QTB", f"{k_h_PIM_CO2:.8f}", f"{C_prime_PIM_CO2:.8f}", f"{b_PIM_CO2:.8f}", f"{n_PIM_CO2:.8f}", f"{k_h_PIM_CO2:.8f}", f"{NRMSE_PIM_CO2:.8f}")
#table.add_row("Sustainion", f"{k_h_Sus_N2:.8f}", f"{NRMSE_Sus_N2:.8f}")

console.print(table)






# Print experimental data table in rich:
table_exp = Table(title="\nExperimental Data Points",header_style="bold cyan",border_style="dim",)
table_exp.add_column("Polymer", style="bold blue", justify="left")
table_exp.add_column("Run", style="magenta", justify="center")
table_exp.add_column("Pressure [bar]", style="green", justify="right")
table_exp.add_column("Concentration [cm³ STP / cm³]", style="yellow", justify="right")
table_exp.add_column("Error", style="red", justify="right")

for p, c, err in zip(PIM_CO2.P_first_run, PIM_CO2.C_first_run, PIM_CO2.err_C_first_run):
    table_exp.add_row("PIM", "1st", f"{p:.3f}", f"{c:.5f}", f"{err:.5f}")
table_exp.add_section()
for p, c, err in zip(PIM_CO2.P_second_run, PIM_CO2.C_second_run, PIM_CO2.err_C_second_run):
    table_exp.add_row("PIM", "2nd", f"{p:.3f}", f"{c:.5f}", f"{err:.5f}")
table_exp.add_section()
#for p, c, err in zip(sus_N2.P_first_run, sus_N2.C_first_run, sus_N2.err_C_first_run):
#    table_exp.add_row("Sustainion", "1st", f"{p:.3f}", f"{c:.5f}", f"{err:.5f}")
#table_exp.add_section()
#for p, c, err in zip(sus_N2.P_second_run, sus_N2.C_second_run, sus_N2.err_C_second_run):
#    table_exp.add_row("Sustainion", "2nd", f"{p:.3f}", f"{c:.5f}", f"{err:.5f}")

console.print(table_exp)


# ---------------------------------------------- SAVING DATA TO A .npz FILE ------------------------------------------------------------ #


# Saving data to a .npz file
results_file = OUTPUT_DIR / "01_solubility_PIM_CO2_store.npz"

np.savez(results_file,
        k_h_PIM_CO2 = k_h_PIM_CO2, 
        C_prime_PIM_CO2 = C_prime_PIM_CO2, 
        b_PIM_CO2 = b_PIM_CO2, 
        K_agg_PIM_CO2 = K_agg_PIM_CO2, 
        n_PIM_CO2 = n_PIM_CO2, 
)


# ----------------------------------------------------- PLOT FUMASEP ------------------------------------------------------------------- #


plt.figure(figsize=(8,6))

if plot in ("PIM DMPB QTB", "both"):

    plt.errorbar(
        PIM_CO2.P_first_run, PIM_CO2.C_first_run, #yerr = PIM_CO2.err_C_first_run, 
        fmt = 's', markersize = 8, markerfacecolor = 'white', markerfacecoloralt = 'darkblue',
        fillstyle = 'right', markeredgecolor = 'black',
        label = 'Fumasep$^{\\circledR}$ - 1$^{st}$ run',
        ecolor = 'black', capsize = 3, elinewidth = 1.2, markeredgewidth = 1.5
    )

    plt.errorbar(
        PIM_CO2.P_second_run, PIM_CO2.C_second_run, #yerr =  PIM_CO2.err_C_second_run, 
        fmt = 's', markersize = 8, markerfacecolor = 'white', markerfacecoloralt = 'darkblue',
        fillstyle = 'left', markeredgecolor = 'black',
        label = 'Fumasep$^{\\circledR}$ - 2$^{nd}$ run',
        ecolor = 'black', capsize = 3, elinewidth = 1.2, markeredgewidth = 1.5
    )

    plt.plot(P_fit, C_fit_PIM_CO2, '-', color = 'darkblue')


# ------------------------------------------------------- PLOT SUSTAINION ------------------------------------------------------------- #


#if plot in ("Sustainion", "both"):

#    plt.errorbar(
#        sus_N2.P_first_run, sus_N2.C_first_run, yerr = sus_N2.err_C_first_run, fmt = 's', markersize = 8,
#        markerfacecolor = 'white', markerfacecoloralt = 'green',
#        fillstyle = 'right', markeredgecolor = 'black',
#        label = 'Sustainion$^{\\circledR}$ - 1$^{st}$ run',
#        ecolor = 'black', capsize = 3, elinewidth = 1.2, markeredgewidth = 1.5
#    )

#    plt.errorbar(
#        sus_N2.P_second_run, sus_N2.C_second_run, yerr =  sus_N2.err_C_second_run, fmt = 's', markersize = 8,
#        markerfacecolor = 'white', markerfacecoloralt = 'green',
#        fillstyle = 'left', markeredgecolor = 'black',
#        label = 'Sustainion$^{\\circledR}$ - 2$^{nd}$ run',
#        ecolor = 'black', capsize = 3, elinewidth = 1.2, markeredgewidth = 1.5
#    )

#    plt.plot(P_fit, C_fit_Sus_N2, '-', color = 'darkgreen')


# -------------------------------------------------------- AXIS INFORMATION ------------------------------------------------------------- #


plt.ylabel(r'Equilibrium Concentration [$\frac{\mathrm{cm^3_{STP}}}{\mathrm{cm^3}}$]')
plt.xlabel('Pressure [bar]')
plt.xlim(0, 0.025)
plt.ylim(0, 0.8)
plt.legend()
plt.grid(True)
plt.title(f'CO$_2$ Solubility, {plot.capitalize()}')
#plt.title('N$_2$ Solubility, Fumasep & Sustainion')
plt.tight_layout()

figure_file = OUTPUT_DIR / "01_solubility_PIM_CO2_image.png"
plt.savefig(figure_file, dpi = 1200, bbox_inches='tight')

plt.show()