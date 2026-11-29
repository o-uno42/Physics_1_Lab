import numpy as np
from color import Color, cprint

def max_deviation(max, min):
    return ((max - min) / 2)

def error(error_1, error_2):
    return(max(error_1, error_2))

## Check calibration balance
# Linearity error (25 masses: nominal, reading)
data = np.loadtxt("data/balance/linearity.csv", delimiter=",", skiprows=1)
nominal = data[:, 0]
reading = data[:, 1]
diffs = np.abs(nominal - reading)
e_lin = diffs.max()
# Reproducibility error (same mass measured 5 times)
masses = np.loadtxt("data/balance/trials_per_mass.csv", delimiter=",", skiprows=1)
e_rip = max_deviation(masses.max(), masses.min())
# Total error
e_tot = e_lin + e_rip
cprint("Check calibration balance", Color.GREEN)
print(
    f"[*] Linearity error (e_lin): {e_lin:.3f} g\n"
    f"[*] Reproducibility error (e_rip): {e_rip:.3f} g\n"
    f"[*] Total error (e_tot): {e_tot:.3f} g"
)
cprint("---*---*---*---*---*---", Color.GREEN)

## Other instruments
caliber_err_sens = 0.005 # 0.05 mm -> 0.005 cm
palmer_err_sens = 0.001 # 0.01 mm -> 0.001 cm
palmer_offset = -0.003 # -0.03 mm -> -0.003 cm
cprint("Characteristics of the other instruments used", Color.MAGENTA)
print(
    f"[*] caliber_err_sens: {caliber_err_sens}\n"
    f"[*] palmer_err_sens: {palmer_err_sens}\n"
    f"[*] palmer_offset: {palmer_offset}"
)
cprint("---*---*---*---*---*---", Color.MAGENTA)

## FIRST SOLID
solid_1_masses, solid_1_d, solid_1_a, solid_1_b, solid_1_c = np.loadtxt(
    "data/balance/first_solid.csv", delimiter=",", skiprows=1, unpack=True
)
solid_1_mean_mass = solid_1_masses.mean()
solid_1_max_dev = max_deviation(solid_1_masses.max(), solid_1_masses.min());
# Error
solid_1_mass_error = error(solid_1_max_dev, e_tot)
cprint("First solid mass", Color.YELLOW)
print(
    f"[*] 1st solid mean mass: {solid_1_mean_mass:.3f} g\n"
    f"[*] 1st solid max deviation mass: {solid_1_max_dev:.3f} g\n"
    # Final mass (same as mean value)
    f"[*] 1st solid final mass: {solid_1_mean_mass:.3f} g\n"
    # Error
    f"[*] 1st solid error mass: {solid_1_mass_error:.3f} g"
)
cprint("---*---*---*---*---*---", Color.YELLOW)

#Mean value of each side
solid_1_mean_d = solid_1_d.mean()
solid_1_mean_a = solid_1_a.mean()
solid_1_mean_b = solid_1_b.mean()
solid_1_mean_c = solid_1_c.mean()
cprint("First solid sides", Color.YELLOW)
print(
    f"[*] 1st solid mean d: {solid_1_mean_d:.3f} cm\n"
    f"[*] 1st solid mean a: {solid_1_mean_a:.3f} cm\n"
    f"[*] 1st solid mean b: {solid_1_mean_b:.3f} cm\n"
    f"[*] 1st solid mean c: {solid_1_mean_c:.3f} cm"
)
# Max deviation of each side
solid_1_max_dev_d = max_deviation(solid_1_d.max(), solid_1_d.min())
solid_1_max_dev_a = max_deviation(solid_1_a.max(), solid_1_a.min())
solid_1_max_dev_b = max_deviation(solid_1_b.max(), solid_1_b.min())
solid_1_max_dev_c = max_deviation(solid_1_c.max(), solid_1_c.min())
print(
    f"[*] 1st solid max dev d: {solid_1_max_dev_d:.3f} cm\n"
    f"[*] 1st solid max dev a: {solid_1_max_dev_a:.3f} cm\n"
    f"[*] 1st solid max dev b: {solid_1_max_dev_b:.3f} cm\n"
    f"[*] 1st solid max dev c: {solid_1_max_dev_c:.3f} cm"
)
# Final values (Adding the offset to sides measured with Palmer)
solid_1_final_d = solid_1_mean_d
solid_1_final_a = solid_1_mean_a - palmer_offset
solid_1_final_b = solid_1_mean_b - palmer_offset
solid_1_final_c = solid_1_mean_c
print(
    f"[*] 1st solid final value d: {solid_1_final_d:.3f} cm\n"
    f"[*] 1st solid final value a: {solid_1_final_a:.3f} cm\n"
    f"[*] 1st solid final value b: {solid_1_final_b:.3f} cm\n"
    f"[*] 1st solid final value c: {solid_1_final_c:.3f} cm"
)
# Error
dd = error(solid_1_max_dev_d, caliber_err_sens)
da = error(solid_1_max_dev_a, palmer_err_sens)
db = error(solid_1_max_dev_b, palmer_err_sens)
dc = error(solid_1_max_dev_c, caliber_err_sens)
print(
    f"[*] 1st solid error d: {dd:.3f} cm\n"
    f"[*] 1st solid error a: {da:.3f} cm\n"
    f"[*] 1st solid error b: {db:.3f} cm\n"
    f"[*] 1st solid error c: {dc:.3f} cm"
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
mass_e_rel = solid_1_mass_error / solid_1_mean_mass
volume_e_rel = solid_1_dV / solid_1_vol
d_density = solid_1_density * (mass_e_rel + volume_e_rel)
print(
    f"[*] 1st solid mass: {solid_1_mean_mass:.3f} +- {solid_1_mass_error:.3f} cm^3\n"
    f"[*] 1st solid volume: {solid_1_vol:.3f} +- {solid_1_dV:.3f} cm^3\n"
    f"[*] 1st solid density: {solid_1_density:.3f} +- {d_density:.3f} g/cm^3"
)
cprint("---*---*---*---*---*---", Color.YELLOW)

## SECOND SOLID