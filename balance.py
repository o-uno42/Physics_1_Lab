import numpy as np
from color import Color, cprint

from decimal import Decimal, ROUND_HALF_UP

def round_std(val, decimals=2):
    return float(Decimal(str(val)).quantize(Decimal(f"1e-{decimals}"), rounding=ROUND_HALF_UP))

def max_deviation(values):
    return np.max(np.abs(values - np.mean(values)))

def error(error_1, error_2):
    return(max(error_1, error_2))

def error_balance(e_lin, e_rip, max_dev):
    return(e_lin + max(e_rip, max_dev))

def linearity_h2o(T):
    d20 = 0.99821
    d25 = 0.99705
    dTx = d25 + ((d20 - d25)/(25-20) * (25 - T))
    return(dTx)

def ft_fT(dH2OT):
    dH2O_398 = 0.99997
    return(dH2OT/dH2O_398)

def ft_fArch(solid_d, h2o_d_T):
    da = 0.0012
    return (1 + (da/solid_d) - (da/h2o_d_T))

def ft_fArch_solid(solid_d):
    da = 0.0012
    return (1 + (da/solid_d))

## Check calibration balance
# Linearity error (25 masses: nominal, reading)
data = np.loadtxt("data/balance/linearity.csv", delimiter=",", skiprows=1)
masses = np.loadtxt("data/balance/trials_per_mass.csv", delimiter=",", skiprows=1)
nominal = data[:, 0]
reading = data[:, 1]
diffs = np.abs(nominal - reading)
# Taratura bilancia (arrotondati al centesimo di grammo: 0.01 g)
e_lin = round_std(np.abs(nominal - reading).max(), 2)
# Reproducibility error (same mass measured 5 times)
e_rip = round_std(max_deviation(masses), 2)
# Total error
e_tot = round_std(e_lin + e_rip, 2)
cprint("Check calibration balance", Color.GREEN)
print(
    f"[*] Linearity error (e_lin):       {e_lin:.2f} g\n"
    f"[*] Reproducibility error (e_rip): {e_rip:.2f} g\n"
    f"[*] Total error (e_tot):           {e_tot:.2f} g"
)
cprint("---*---*---*---*---*---", Color.GREEN)

## Other instruments
caliber_err_sens = 0.005 #cm
palmer_err_sens = 0.001 #cm
palmer_offset = -0.003 #cm
cprint("Characteristics of the other instruments used", Color.MAGENTA)
print(
    f"[*] caliber_err_sens: {caliber_err_sens}\n"
    f"[*] palmer_err_sens:  {palmer_err_sens}\n"
    f"[*] palmer_offset:    {palmer_offset}"
)
cprint("---*---*---*---*---*---", Color.MAGENTA)

## FIRST SOLID
cprint("FIRST SOLID", Color.YELLOW)
solid_1_masses, solid_1_d, solid_1_a, solid_1_b, solid_1_c = np.loadtxt(
    "data/balance/first_solid.csv", delimiter=",", skiprows=1, unpack=True
)
solid_1_mean_mass = solid_1_masses.mean()
solid_1_max_dev_mass = max_deviation(solid_1_masses)
# Error
solid_1_mass_error = error_balance(e_lin, e_rip, solid_1_max_dev_mass)
#Mean value of each side
solid_1_mean_d = solid_1_d.mean()
solid_1_mean_a = solid_1_a.mean()
solid_1_mean_b = solid_1_b.mean()
solid_1_mean_c = solid_1_c.mean()
# Max deviation of each side
solid_1_max_dev_d = max_deviation(solid_1_d)
solid_1_max_dev_a = max_deviation(solid_1_a)
solid_1_max_dev_b = max_deviation(solid_1_b)
solid_1_max_dev_c = max_deviation(solid_1_c)
# Final values (Adding the offset to sides measured with Palmer)
solid_1_final_d = solid_1_mean_d
solid_1_final_a = solid_1_mean_a - palmer_offset
solid_1_final_b = solid_1_mean_b - palmer_offset
solid_1_final_c = solid_1_mean_c
# Error
dd = error(solid_1_max_dev_d, caliber_err_sens)
da = error(solid_1_max_dev_a, palmer_err_sens)
db = error(solid_1_max_dev_b, palmer_err_sens)
dc = error(solid_1_max_dev_c, caliber_err_sens)
#Prints
print(
    f"[*] Mean Values:    (*) Mass: {solid_1_mean_mass:.3f} g (*) d [Caliber]:  {solid_1_mean_d:.3f} cm (*) a [Palmer]:  {solid_1_mean_a:.3f} cm (*) b [Palmer]:  {solid_1_mean_b:.3f} cm (*) c [Caliber]:  {solid_1_mean_c:.3f}\n"
    f"[*] Max deviation:  (*) Mass: {solid_1_max_dev_mass:.3f} g (*) d [Caliber]:  {solid_1_max_dev_d:.3f} cm (*) a [Palmer]:  {solid_1_max_dev_a:.3f} cm (*) b [Palmer]:  {solid_1_max_dev_b:.3f} cm (*) c [Caliber]:  {solid_1_max_dev_c:.3f}\n"
    f"[*] Final Values:   (*) Mass: {solid_1_mean_mass:.3f} g (*) d [Caliber]:  {solid_1_final_d:.3f} cm (*) a [Palmer]:  {solid_1_final_a:.3f} cm (*) b [Palmer]:  {solid_1_final_b:.3f} cm (*) c [Caliber]:  {solid_1_final_c:.3f}\n"
    f"[*] Error Values:   (*) Mass: {solid_1_mass_error:.3f} g (*) d [Caliber]:  {dd:.3f} cm (*) a [Palmer]:  {da:.3f} cm (*) b [Palmer]:  {db:.3f} cm (*) c [Caliber]:  {dc:.3f}"
)
cprint("---*---*---*---*---*---", Color.YELLOW)

cprint("First solid results", Color.YELLOW)
# Volume
outside_vol = (solid_1_final_a * solid_1_final_b * solid_1_final_c)
cavity_vol = (np.pi * (solid_1_final_d**2) * solid_1_final_c) / 4
solid_1_vol = outside_vol - cavity_vol
dV_da = abs(solid_1_final_b *solid_1_final_c)
dV_db = abs(solid_1_final_a * solid_1_final_c)
dV_dc = abs((solid_1_final_a * solid_1_final_b) - (np.pi * (solid_1_final_d/2)**2) )
dV_dd = abs((np.pi/2) * solid_1_final_d * solid_1_final_c)
# Volume uncertainty (linear propagation)
solid_1_dV = (dV_da * da) + (dV_db * db) + (dV_dc * dc) + (dV_dd * dd)
# Density
solid_1_density = solid_1_mean_mass / solid_1_vol
# Density uncertainty
solid_1_mass_e_rel = solid_1_mass_error / solid_1_mean_mass
solid_2_volume_e_rel = solid_1_dV / solid_1_vol
d_density = solid_1_density * (solid_1_mass_e_rel + solid_2_volume_e_rel)
fArch_solid_1 = ft_fArch_solid(solid_1_density)
solid_1_final_density = (solid_1_density * fArch_solid_1)
print(
    f"[*] 1st solid mass:             {solid_1_mean_mass:.3f} +- {solid_1_mass_error:.3f} g\n"
    f"[*] 1st solid volume:           {solid_1_vol:.3f} +- {solid_1_dV:.3f} cm^3\n"
    f"[*] 1st solid measured density: {solid_1_density:.3f} +- {d_density:.3f} g/cm^3\n"
    f"[*] f(Arch):                    {fArch_solid_1:.5f}\n"
    f"[*] 1st solid final density:    {solid_1_final_density:.3f} +- {d_density:.3f} g/cm^3"
)
cprint("---*---*---*---*---*---", Color.YELLOW)

## SECOND SOLID
# Unpack csv
cprint("SECOND SOLID", Color.YELLOW)
solid_2_masses, solid_2_h, solid_2_d = np.loadtxt(
    "data/balance/second_solid.csv", delimiter=",", skiprows=1, unpack=True
)
# Mean values
solid_2_mean_mass = round_std(solid_2_masses.mean(), 2)
solid_2_mean_h = solid_2_h.mean()
solid_2_mean_d = solid_2_d.mean()
# Max deviation
solid_2_max_dev_mass = round_std(max_deviation(solid_2_masses), 2)
solid_2_max_dev_h = max_deviation(solid_2_h)
solid_2_max_dev_d = max_deviation(solid_2_d)
# Final values
solid_2_final_mass = solid_2_mean_mass
solid_2_final_h = solid_2_mean_h - palmer_offset
solid_2_final_d = solid_2_mean_d - palmer_offset
# Error
solid_2_mass_error = round_std(error_balance(e_lin, e_rip, solid_2_max_dev_mass), 2)
solid_2_dd = error(solid_2_max_dev_d, palmer_err_sens)
solid_2_dh = error(solid_2_max_dev_h, palmer_err_sens)
# Prints
print(
    f"[*] Mean Values:    (*) Mass: {solid_2_mean_mass:.3f} g (*) h [Palmer]:  {solid_2_mean_h:.3f} cm (*) d [Palmer]:  {solid_2_mean_d:.3f} cm\n"
    f"[*] Max deviation:  (*) Mass: {solid_2_max_dev_mass:.3f} g (*) h [Palmer]:  {solid_2_max_dev_h:.3f} cm (*) d [Palmer]:  {solid_2_max_dev_d:.3f} cm\n"
    f"[*] Final Values:   (*) Mass: {solid_2_final_mass:.3f} g (*) h [Palmer]:  {solid_2_final_h:.3f} cm (*) d [Palmer]:  {solid_2_final_d:.3f} cm\n"
    f"[*] Error Values:   (*) Mass: {solid_2_mass_error:.3f} g (*) h [Palmer]:  {solid_2_dh:.3f} cm (*) d [Palmer]:  {solid_2_dd:.3f} cm"
)
cprint("---*---*---*---*---*---", Color.YELLOW)
cprint("Second solid results", Color.YELLOW)
den_air_20 = 0.0012
# Volume
solid_2_vol =  (np.pi * (solid_2_final_d**2) * solid_2_final_h) / 4
# Volume uncertainty
solid_2_dV_dd = abs((np.pi * solid_2_final_d * solid_2_final_h) / 2)
solid_2_dV_dh = abs(np.pi * (solid_2_final_d / 2)**2)
solid_2_dV = ((solid_2_dV_dd * solid_2_dd) + (solid_2_dV_dh * solid_2_dh))
# Density
solid_2_density = solid_2_mean_mass / solid_2_vol
fArch_solid_2 = ft_fArch_solid(solid_2_density)
solid_2_mass_e_rel = solid_2_mass_error / solid_2_mean_mass
solid_2_volume_e_rel = solid_2_dV / solid_2_vol
solid_2_d_density = solid_2_density * (solid_2_mass_e_rel + solid_2_volume_e_rel)
solid_2_final_density = solid_2_density * fArch_solid_2
print(
    f"[*] 2nd solid mass:             {solid_2_mean_mass:.3f} +- {solid_2_mass_error:.3f} g \n"
    f"[*] 2nd solid volume:           {solid_2_vol:.3f} +- {solid_2_dV:.3f} cm^3\n"
    f"[*] 2nd solid measured density: {solid_2_density:.3f} +- {solid_2_d_density:.3f} g/cm^3\n"
    f"[*] f(Arch):                    {fArch_solid_2:.5f}\n"
    f"[*] 2nd solid final density:    {solid_2_final_density:.3f} +- {solid_2_d_density:.3f} g/cm^3"
)
cprint("---*---*---*---*---*---", Color.YELLOW)

## SOLID - PYCNOMETER
cprint("SOLID [2] - PYCNOMETER", Color.CYAN)
# Unpack csv
pyc_solid_ma, pyc_solid_m1, pyc_solid_m2, pyc_solid_m3 = np.loadtxt(
    "data/balance/solid_pycnometer.csv", delimiter=",", skiprows=1, unpack=True
)
# Mean Values
pyc_solid_mean_ma = pyc_solid_ma.mean()
pyc_solid_mean_m1 = pyc_solid_m1.mean()
pyc_solid_mean_m2 = pyc_solid_m2.mean()
pyc_solid_mean_m3  = pyc_solid_m3.mean()

# Max deviation
pyc_solid_max_dev_ma = round_std(max_deviation(pyc_solid_ma), 2)
pyc_solid_max_dev_m1 = round_std(max_deviation(pyc_solid_m1), 2)
pyc_solid_max_dev_m2 = round_std(max_deviation(pyc_solid_m2), 2)
pyc_solid_max_dev_m3 = round_std(max_deviation(pyc_solid_m3), 2)

# Errors
pyc_solid_error_ma = round_std(error_balance(e_lin, e_rip, pyc_solid_max_dev_ma), 2)
pyc_solid_error_m1 = round_std(error_balance(e_lin, e_rip, pyc_solid_max_dev_m1), 2)
pyc_solid_error_m2 = round_std(error_balance(e_lin, e_rip, pyc_solid_max_dev_m2), 2)
pyc_solid_error_m3 = round_std(error_balance(e_lin, e_rip, pyc_solid_max_dev_m3), 2)

print(
    f"[*] Solid Pycno Mean Values:   (*) Ma : {pyc_solid_mean_ma:.3f} g (*) M1 {pyc_solid_mean_m1:.3f} g (*) M2: {pyc_solid_mean_m2:.3f} g (*) M3: {pyc_solid_mean_m3:.3f} g\n"
    f"[*] Solid Pycno Max Deviation: (*) Ma : {pyc_solid_max_dev_ma:.3f} g   (*) M1 {pyc_solid_max_dev_m1:.3f} g (*) M2: {pyc_solid_max_dev_m2:.3f} g  (*) M3: {pyc_solid_max_dev_m3:.3f} g\n"
    f"[*] Solid Pycno Final Values:  (*) Ma : {pyc_solid_mean_ma:.3f} g (*) M1 {pyc_solid_mean_m1:.3f} g (*) M2: {pyc_solid_mean_m2:.3f} g (*) M3: {pyc_solid_mean_m3:.3f} g\n"
    f"[*] Solid Pycno Error Values:  (*) Ma : {pyc_solid_error_ma:.2f} g   (*) M1 {pyc_solid_error_m1:.2f} g (*) M2: {pyc_solid_error_m2:.2f} g  (*) M3: {pyc_solid_error_m3:.2f}"
)
cprint("---*---*---*---*---*---", Color.CYAN)
cprint("Solid - pycnometer results (Comparison: Procedure 1 vs Procedure 2)", Color.CYAN)
D_H2O_398 = 0.99997
T = 20.6  # temperatura dell'acqua in °C

dH2OT = linearity_h2o(T)
fT = ft_fT(dH2OT)

# PROCEDURE 1: drm = M1 / (M2 - M3)
denom_p1 = pyc_solid_mean_m2 - pyc_solid_mean_m3
pyc_s1_drm = pyc_solid_mean_m1 / denom_p1
fArch_p1 = ft_fArch(pyc_s1_drm * dH2OT, dH2OT)

pyc_s1_dr = pyc_s1_drm * fT * fArch_p1
pyc_s1_d = pyc_s1_dr * D_H2O_398

# Partial derivatives (Procedure 1)
d1_dm1 = abs(1 / denom_p1)
d1_dm2 = abs(-pyc_solid_mean_m1 / (denom_p1**2))
d1_dm3 = abs(pyc_solid_mean_m1 / (denom_p1**2))

pyc_s1_ddrm = (
    (d1_dm1 * pyc_solid_error_m1)
    + (d1_dm2 * pyc_solid_error_m2)
    + (d1_dm3 * pyc_solid_error_m3)
)
pyc_s1_ddr = pyc_s1_ddrm * fT * fArch_p1
pyc_s1_dd = pyc_s1_ddr * D_H2O_398

print(
    f"[*] Common factors: dH2O(T={T}°C) = {dH2OT:.5f} g/cm^3 | f(T) = {fT:.5f}\n"
    f"--- PROCEDURE 1: M1 / (M2 - M3) ---\n"
    f"[*] f(Arch):                          {fArch_p1:.5f}\n"
    f"[*] Solid Pycno Rel Measured Density: {pyc_s1_drm:.3f} +- {pyc_s1_ddrm:.3f}\n"
    f"[*] Solid Pycno Rel Density:          {pyc_s1_dr:.3f} +- {pyc_s1_ddr:.3f}\n"
    f"[*] Solid Pycno Final Density:        {pyc_s1_d:.3f} +- {pyc_s1_dd:.3f} g/cm^3"
)

# PROCEDURE 2: drm = (Mb - Ma) / (Mb - Mc)
# [Ma = ma, Mb = m2, Mc = m3]
num_p2 = pyc_solid_mean_m2 - pyc_solid_mean_ma
denom_p2 = pyc_solid_mean_m2 - pyc_solid_mean_m3
pyc_s2_drm = num_p2 / denom_p2
fArch_p2 = ft_fArch(pyc_s2_drm * dH2OT, dH2OT)

pyc_s2_dr = pyc_s2_drm * fT * fArch_p2
pyc_s2_d = pyc_s2_dr * D_H2O_398

# Partial derivatives (Procedure 2)
d2_dma = abs(-1 / denom_p2)
d2_dmb = abs((pyc_solid_mean_ma - pyc_solid_mean_m3) / (denom_p2**2))
d2_dmc = abs(num_p2 / (denom_p2**2))

pyc_s2_ddrm = (
    (d2_dma * pyc_solid_error_ma)
    + (d2_dmb * pyc_solid_error_m2)
    + (d2_dmc * pyc_solid_error_m3)
)
pyc_s2_ddr = pyc_s2_ddrm * fT * fArch_p2
pyc_s2_dd = pyc_s2_ddr * D_H2O_398

print(
    f"--- PROCEDURE 2: (Mb - Ma) / (Mb - Mc) ---\n"
    f"[*] f(Arch):                          {fArch_p2:.5f}\n"
    f"[*] Solid Pycno Rel Measured Density: {pyc_s2_drm:.3f} +- {pyc_s2_ddrm:.3f}\n"
    f"[*] Solid Pycno Rel Density:          {pyc_s2_dr:.3f} +- {pyc_s2_ddr:.3f}\n"
    f"[*] Solid Pycno Final Density:        {pyc_s2_d:.3f} +- {pyc_s2_dd:.3f} g/cm^3"
)
cprint("---*---*---*---*---*---", Color.CYAN)

## LIQUID - PYCNOMETER
cprint("LIQUID - PYCNOMETER", Color.CYAN)
# Unpack csv
pyc_liquid_m1, pyc_liquid_m2, pyc_liquid_m3 = np.loadtxt(
    "data/balance/liquid_pycnometer.csv", delimiter=",", skiprows=1, unpack=True
)
# Mean values
pyc_liquid_mean_m1 = pyc_liquid_m1.mean()
pyc_liquid_mean_m2 = pyc_liquid_m2.mean()
pyc_liquid_mean_m3 = pyc_liquid_m3.mean()
# Max deviation
pyc_liquid_max_dev_m1 = round_std(max_deviation(pyc_liquid_m1), 2)
pyc_liquid_max_dev_m2 = round_std(max_deviation(pyc_liquid_m2), 2)
pyc_liquid_max_dev_m3 = round_std(max_deviation(pyc_liquid_m3), 2)
# Errors
pyc_liquid_error_m1 = round_std(error_balance(e_lin, e_rip, pyc_liquid_max_dev_m1), 2)
pyc_liquid_error_m2 = round_std(error_balance(e_lin, e_rip, pyc_liquid_max_dev_m2), 2)
pyc_liquid_error_m3 = round_std(error_balance(e_lin, e_rip,  pyc_liquid_max_dev_m3), 2)
# Prints
print(
    f"[*] Liquid Pycno Mean Values:   (*) M1 {pyc_liquid_mean_m1:.3f} g (*) M2: {pyc_liquid_mean_m2:.3f} g (*) M3: {pyc_liquid_mean_m3:.3f} g\n"
    f"[*] Liquid Pycno Max Deviation: (*) M1 {pyc_liquid_max_dev_m1:.2f} g   (*) M2: {pyc_liquid_max_dev_m2:.2f} g    (*) M3: {pyc_liquid_max_dev_m3:.2f} g\n"
    f"[*] Liquid Pycno Final Values:  (*) M1 {pyc_liquid_mean_m1:.3f} g (*) M2: {pyc_liquid_mean_m2:.3f} g (*) M3: {pyc_liquid_mean_m3:.3f} g\n"
    f"[*] Liquid Pycno Error Values:  (*) M1 {pyc_liquid_error_m1:.2f} g   (*) M2: {pyc_liquid_error_m2:.2f} g    (*) M3: {pyc_liquid_error_m3:.2f}"
)
cprint("---*---*---*---*---*---", Color.CYAN)
cprint("Liquid - pycnometer results", Color.CYAN)
D_H2O_398 = 0.99997
T_2 = 20.2

dH2OT_2 = linearity_h2o(T_2)
fT_2 = ft_fT(dH2OT_2)

denom_l = pyc_liquid_mean_m2 - pyc_liquid_mean_m1
pyc_liquid_density = (pyc_liquid_mean_m3 - pyc_liquid_mean_m1) / denom_l
fArch_2 = ft_fArch(pyc_liquid_density * dH2OT_2, dH2OT_2)

pyc_liquid_rel_density = pyc_liquid_density * fT_2 * fArch_2
pyc_liquid_final_density = pyc_liquid_rel_density * D_H2O_398

# Density uncertainty
d_drm_dm1 = abs((pyc_liquid_mean_m3 - pyc_liquid_mean_m2) / (denom_l**2))
d_drm_dm2 = abs((pyc_liquid_mean_m3 - pyc_liquid_mean_m1) / (denom_l**2))
d_drm_dm3 = abs(1 / denom_l)

pyc_liquid_d_density = (
    (d_drm_dm1 * pyc_liquid_error_m1)
    + (d_drm_dm2 * pyc_liquid_error_m2)
    + (d_drm_dm3 * pyc_liquid_error_m3)
)
pyc_liquid_d_rel_density = pyc_liquid_d_density * fT_2 * fArch_2
pyc_liquid_d_final_density = pyc_liquid_d_rel_density * D_H2O_398

print(
    f"[*] Liquid Pycno dH2O(T={T_2}°C):       {dH2OT_2:.5f} g/cm^3\n"
    f"[*] Liquid Pycno f(T):                 {fT_2:.5f}\n"
    f"[*] Liquid Pycno f(Arch):              {fArch_2:.5f}\n"
    f"[*] Liquid Pycno Rel Measured Density: {pyc_liquid_density:.3f} +- {pyc_liquid_d_density:.3f}\n"
    f"[*] Liquid Pycno Rel Density:          {pyc_liquid_rel_density:.3f} +- {pyc_liquid_d_rel_density:.3f}\n"
    f"[*] Liquid Pycno Final Density:        {pyc_liquid_final_density:.3f} +- {pyc_liquid_d_final_density:.3f} g/cm^3"
)
cprint("---*---*---*---*---*---", Color.CYAN)
