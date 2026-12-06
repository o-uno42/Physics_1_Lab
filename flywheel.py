import numpy as np
import math
import matplotlib.pyplot as plt
from color import Color, cprint

def max_deviation(values):
    return np.max(np.abs(values - np.mean(values)))

def ft_chauvenet(a_mean, value, std_dev):
    module = abs(value - a_mean) / std_dev

def ft_chauvenet(a_mean, value, a_std, n_tot):
    z = abs(value - a_mean) / a_std
    prob = math.erfc(z / math.sqrt(2))
    n_expected = n_tot * prob
    return n_expected >= 0.5

y1 = 60
y1_d = 0.2
y2 = 110
y2_d = 0.2
T = 20.8
T_d = 0.2

print(
    f"[*] y1: {y1} +- {y1_d}\n"
    f"[*] y2: {y2} +- {y2_d}\n"
    f"[*] Temperature: {T} +- {T_d}"
)

# a = np.loadtxt("data/flywheel/flywheel.csv")

# a_mean = a.mean()
# a_max_dev = max_deviation(a_mean, a, a_max_dev)

clockwise_values = np.loadtxt("data/flywheel/clockwise.csv")
counterclockwise_values = np.loadtxt("data/flywheel/counterclockwise.csv")

clockwise_mean = clockwise_values.mean()
counterclockwise_mean = counterclockwise_values.mean()

clockwise_max_dev = max_deviation(clockwise_values)
counterclockwise_max_dev = max_deviation(counterclockwise_values)

print(
    f"[*] Clockwise mean / max dev: {clockwise_mean:.6f} / {clockwise_max_dev:.6f}\n"
    f"[*] Counterclockwise mean / max dev: {counterclockwise_mean:.6f} / {counterclockwise_max_dev:.6f}\n"
    f"[CONCLUSION] They are not compatible. We decide to take misuration only of the clockwise direction."
)

values = np.loadtxt("data/flywheel/flywheel.csv")

values_sorted = np.sort(values)

cprint("Sorted values (a,  m/s^2):", Color.GREEN)
print(*values_sorted, sep="\n")
cprint("---*---*---*---*---*---", Color.GREEN)

mean_raw = np.mean(values)
std_raw = np.std(values, ddof=1)
n_raw = len(values)
outliers = [v for v in values if not ft_chauvenet(mean_raw, v, std_raw, n_raw)]
cprint(f"Outliers removed by Chauvenet ({len(outliers)}): {outliers}", Color.YELLOW)

clean_values = np.array([v for v in values if ft_chauvenet(mean_raw, v, std_raw, n_raw)])

mean_final = np.mean(clean_values)
std_final = np.std(clean_values, ddof=1)
mean_value_dev = std_final / np.sqrt(len(clean_values))

print(
    f"N_tot (valid): {len(clean_values)}\n"
    f"Mean value: {mean_final:.6f} +- {mean_value_dev:.6f} m/s^2\n"
    f"Standard deviation: {std_final:.6f} m/s^2"
)

# histogram parameters
x_min = 0.07535
x_max = 0.07655
n_bin = 8

n_tot = len(clean_values)
delta_bin = (x_max - x_min) / n_bin

# vectorial calculus for edges
N_k, edges = np.histogram(clean_values, bins=n_bin, range=(x_min, x_max))

X_min_k = edges[:-1]
X_max_k = edges[1:]
X_center_k = 0.5 * (X_min_k + X_max_k)

# vectorial calculus for each bin
F_k = N_k / n_tot
f_k = F_k / delta_bin
sigma_f_k = np.sqrt(N_k) / (n_tot * delta_bin)
f_gauss_k = (1.0 / (std_final * np.sqrt(2 * np.pi))) * np.exp(
    -0.5 * ((X_center_k - mean_final) / std_final) ** 2
)

# prints (tabulati)
print(f"\nN_tot = {n_tot} | N_bin = {n_bin} | Delta_bin = {delta_bin:.6f} m/s^2\n")
header = f"{'Bin':<5} {'X_min':<10} {'X_max':<10} {'X_center':<10} {'N_k':<5} {'F_k':<8} {'f_k':<8} {'sigma_fk':<9} {'f_Gauss':<8}"
print(header)
print("-" * len(header))

for i in range(n_bin):
    print(
        f"{i+1:<5d} {X_min_k[i]:<10.5f} {X_max_k[i]:<10.5f} {X_center_k[i]:<10.6f} "
        f"{N_k[i]:<5d} {F_k[i]:<8.4f} {f_k[i]:<8.1f} {sigma_f_k[i]:<9.1f} {f_gauss_k[i]:<8.1f}"
    )

# histogram bars
plt.bar(
    X_center_k,
    f_k,
    width=delta_bin,
    color="#8ecae6",
    edgecolor="#1d3557",
    alpha=0.8,
    label="Dati sperimentali ($f_k$)"
)

# vertical errors bars (± sigma_fk)
plt.errorbar(
    X_center_k,
    f_k,
    yerr=sigma_f_k,
    fmt="o",
    color="#1d3557",
    capsize=4,
    label="Incertezza ($\\pm\\sigma_{f_k}$)"
)

# gauss curve (teoretical)
x_smooth = np.linspace(x_min, x_max, 300)
y_gauss = (1.0 / (std_final * np.sqrt(2 * np.pi))) * np.exp(
    -0.5 * ((x_smooth - mean_final) / std_final) ** 2
)
plt.plot(x_smooth, y_gauss, color="#e63946", linewidth=2, label="Gaussiana teorica")

# labels
plt.title("Distribuzione dell'accelerazione di caduta del volano")
plt.xlabel("Accelerazione $a$ [m/s$^2$]")
plt.ylabel("Densità di frequenza $f_k$ [s$^2$/m]")
plt.grid(True, linestyle="--", alpha=0.4)
plt.legend()
plt.tight_layout()
plt.show()

# temp 20.8


# moto un acc
# err sist  trasc
# 3 - 4 mis per bin
# xmin e xmax non 
# sigma fk  è 1 o 2 una cifra significativa
# fk stesso numero di cifre significative di Fk
# gauss cade nel valore / valore bin quel bin è compatibile?
# vedi quli bin compatibili
# circa magg ugule 68 per cento sono comaptibili con gaussiana cioè il 68% dei bin devono essere compatiibili con la gauss