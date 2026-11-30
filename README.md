# Physics_1_Lab

Experimental data processing, linear uncertainty propagation, and systematic error correction for the Physics 1 Laboratory.

```markdown
## Requirements

- Python 3.10+
- `numpy`

```bash
pip install numpy

```

## Project Structure

```text
Physics_1_Lab/
├── balance.py                  # Main analysis and error propagation script
├── color.py                    # ANSI terminal formatting helper
└── data/
    └── balance/
        ├── linearity.csv           # Balance linearity calibration data
        ├── trials_per_mass.csv     # Repeated mass trials for reproducibility
        ├── first_solid.csv         # Geometric dimensions & mass (hollow parallelepiped)
        ├── second_solid.csv        # Geometric dimensions & mass (solid cylinder)
        ├── solid_pycnometer.csv    # Pycnometer weighings for solid #2
        └── liquid_pycnometer.csv   # Pycnometer weighings for unknown liquid

```

## Experiments

### 01. Balance & Measuring Instruments Characterization

Evaluates the metrological performance of the laboratory balance and micrometer instruments:

* **Linearity error ($e_{\text{lin}}$):** maximum absolute deviation $\max |m_{\text{nom}} - m_{\text{read}}|$ across reference masses (`linearity.csv`).
* **Reproducibility error ($e_{\text{rip}}$):** half-dispersion $\frac{m_{\max} - m_{\min}}{2}$ across repeated weighings of the same reference mass (`trials_per_mass.csv`).
* **Total balance error ($e_{\text{tot}}$):** combined instrumental uncertainty defined as $e_{\text{tot}} = e_{\text{lin}} + e_{\text{rip}}$.
* **Caliper & Palmer Micrometer:** applies instrument sensitivity uncertainties ($\Delta_{\text{cal}} = 0.005\text{ cm}$, $\Delta_{\text{palm}} = 0.001\text{ cm}$) and subtracts the Palmer zero-offset error ($x = x_{\text{mean}} - x_0$, with $x_0 = -0.003\text{ cm}$).
* **Measurement Uncertainty Rule:** for every repeated quantity $X$, total uncertainty is assigned as $\Delta X = \max\left(\frac{X_{\max} - X_{\min}}{2},\; \Delta_{\text{instr}}\right)$.

### 02. Solid Density via Geometric Method

Determines volume, density, and linear error propagation ($N \le 10$) for two metallic specimens:

* **First Solid (Hollow Parallelepiped — `first_solid.csv`):**

$$V = a \cdot b \cdot c - \frac{\pi d^2 c}{4}$$


* **Second Solid (Cylinder — `second_solid.csv`):**

$$V = \frac{\pi d^2 h}{4}$$


* **Density & Uncertainty:** computes $\delta_m = \frac{M}{V}$, propagates volume and density uncertainties via partial derivatives $\Delta f = \sum_i \left|\frac{\partial f}{\partial x_i}\right|\Delta x_i$, and evaluates the air buoyancy correction factor $f_{\text{Arch}} = 1 + \frac{\delta_{\text{air}}}{\delta_X}$.

### 03. Solid & Liquid Density via Pycnometer Method

Computes relative measured density ($\delta_{rm}$), temperature- and buoyancy-corrected relative density ($\delta_r$), and absolute density ($\delta = \delta_r \cdot \delta_{\text{H}_2\text{O}}(3.98^\circ\text{C})$) using:

* **Temperature correction factor:** $f(T) = \frac{\delta_{\text{H}_2\text{O}}(T)}{\delta_{\text{H}_2\text{O}}(3.98^\circ\text{C})}$
* **Air buoyancy correction factor:** $f_{\text{Arch}} = 1 + \frac{\delta_{\text{air}}}{\delta_X} - \frac{\delta_{\text{air}}}{\delta_{\text{H}_2\text{O}}(T)}$
* **Solid Pycnometer (`solid_pycnometer.csv` — Procedure 1):**

$$\delta_{rm} = \frac{M_1}{M_2 - M_3}$$


* **Liquid Pycnometer (`liquid_pycnometer.csv`):**

$$\delta_{rm} = \frac{M_3 - M_1}{M_2 - M_1}$$



Propagates uncertainties analytically using exact partial derivatives with respect to $M_1, M_2, M_3$.

## Input CSV Formats

* `linearity.csv` — `nominal,reading` (g)
* `trials_per_mass.csv` — `m1,m2,m3,m4,m5` (g)
* `first_solid.csv` — `mass,d,a,b,c` (g, cm)
* `second_solid.csv` — `mass,h,d` (g, cm)
* `solid_pycnometer.csv` — `ma,m1,m2,m3` (g)
* `liquid_pycnometer.csv` — `m1,m2,m3` (g)

## Usage

```bash
python3 balance.py

```