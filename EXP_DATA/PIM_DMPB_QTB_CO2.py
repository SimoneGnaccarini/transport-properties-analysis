import numpy as np

# ------------------------ TUTTI I DATI SPERIMENTALI DI PIM DMPB QTB PER CO2 -----------------------


temp_crit = 304.21  # Temperatura critica O2 (K)
MM = 44.010    # Massa molare O2 (g/mol)
P_crit = 7.383    # Pressione critica O2 (MPa)
gamma = 1.299 # P = 1 atm, T = 15 °C
d_kin = 3.3 # Angstrom

# Specific heat at constant pressure in the Ideal gas state 
A = 0.2937e5
B = 0.3454e5
C = 1.428e3
D = 0.264e5
E = 588
# Function: Cp_0 = C1 + C2 * (((C3/T) / senh(C3/T)) ** 2) + C4 * (((C5/T) / cosh(C5/T)) ** 2) Unit: J/kmol*k

# PC-SAFT parameters:
m = 2.0729
sigma = 2.7852
eps = 169.21


# ------------------------ DATI SOLUBILITA PIM DMPB QTB FIRST RUN -----------------------


# FIRST RUN
C_first_run = np.array([0.0113, 0.0237, 0.0525, 0.0844, 0.1415, 0.1857, 0.2200, 0.2745])     # Concentrazione (cm3 STP / cm3 pol)
P_first_run = np.array([0.001428342, 0.003800872, 0.006105059, 0.00781349, 0.009561227, 0.011453417, 0.013507276, 0.01515028])     # Pressione (bar)
err_C_first_run = np.array([0.060331323, 0.085331863, 0.104528307, 0.120722283, 0.135001832, 0.147926217, 0.159829228, 0.170922592])    # Errore sperimentale (dev. std., cm3 STP / cm3 pol)


# ------------------------ DATI DIFFUSIVITA PIM DMPB QTB FIRST RUN -----------------------


D_first_run = np.array([4.00E-08, 3.50E-08, 4.00E-08, 3.00E-08, 3.50E-08, 3.00E-08, 3.50E-08, 3.00E-08])  # Concentrazione (cm3 STP / cm3 pol)
err_D_first_run = D_first_run * 0.05

C_av_first_run = np.array([0.005651005, 0.017509486, 0.038111884, 0.068463449, 0.112957863, 0.1636217, 0.202866024, 0.247229754])     # Pressione (mbar)



























# ------------------------ DATI SOLUBILITA PIM DMPB QTB SECOND RUN -----------------------


# SECOND RUN
C_second_run = np.array([0.0592, 0.1456, 0.2630, 0.3969, 0.5013])     # Concentrazione (cm3 STP / cm3 pol)
P_second_run = np.array([0.002137673, 0.005396149, 0.009014919, 0.013002653, 0.017404767])     # Pressione (bar)
err_C_second_run = np.array([0.623930294, 0.882386859, 1.080721298, 1.247938945, 1.395275583])    # Errore sperimentale (dev. std., cm3 STP / cm3 pol)


# ------------------------ DATI DIFFUSIVITA PIM DMPB QTB SECOND RUN -----------------------


D_second_run = np.array([2.00E-08])  # Concentrazione (cm3 STP / cm3 pol)
err_D_second_run = D_first_run * 0.05

C_av_second_run = np.array([0.02961538])     # Pressione (mbar)
err_D_second_run = D_first_run * 0.05











# ------------------------ CONCATENAZIONE -----------------------


C = np.concatenate([C_first_run, C_second_run])
P = np.concatenate([P_first_run, P_second_run])
err_C = np.concatenate([err_C_first_run, err_C_second_run])

D = np.concatenate([D_first_run, D_second_run])
err_D = np.concatenate([err_D_first_run, err_D_second_run])
C_av = np.concatenate([C_av_first_run, C_av_second_run])