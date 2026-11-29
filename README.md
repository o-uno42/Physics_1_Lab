# Physics_1_Lab
Experimental data processing, uncertainty propagation, and plotting for Physics 1 Lab.

## Requirements

* Python 3.10+
* `numpy`

```bash
pip install numpy

```

## Experiments

### 01. Balance Characterization & Uncertainty Analysis

Evaluates the metrological performance of a laboratory balance from raw `.csv` datasets by computing:

* **Linearity error ($e_{\text{lin}}$):** maximum absolute deviation between nominal sample masses and scale readings across the measuring range (`linearity.csv`).
* **Reproducibility error ($e_{\text{rip}}$):** half-dispersion $\frac{m_{\max} - m_{\min}}{2}$ across repeated weighings of the same reference mass (`trials_per_mass.csv`).
* **Total mass error ($e_{\text{tot}}$):** combined measurement uncertainty defined as $e_{\text{tot}} = e_{\text{lin}} + e_{\text{rip}}$.

#### Input Format

* `linearity.csv` — two columns: `nominal,reading`
* `trials_per_mass.csv` — single row of repeated measurements: `m1,m2,m3,m4,m5`

#### Usage

```bash
python3 balance.py

```