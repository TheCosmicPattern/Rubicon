#!/usr/bin/env python3
"""
THE RUBICON — ISW Prediction Calculator

Computes the specific, falsifiable ISW (Integrated Sachs-Wolfe) signal
modification predicted by the OGSI metric relative to ΛCDM.

Reproduces the registered March 2026 model calculation. This is neither
a measurement nor a derivation from the finite code; a joint observational
test requires survey response and covariance (see CHECKED.md).

Run: python3 isw_prediction.py

No dependencies beyond standard Python.
"""

import json
import math
import os
from fractions import Fraction

OUTPUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "experiment_results")

# ===================================================================
# OGSI METRIC
# ===================================================================
# ds² = -A²(σ)c²dt² + a²(t)dx²
# A(σ) = 1 + λσ
# The registered model adopts λ = 0.03 by comparison with a mass step in magnitudes.
# σ = sSFR × m* / ρ_CMB (entropy production density)

LAMBDA_OGSI = 0.03

# Cosmological parameters (Pantheon+ best fit)
OMEGA_M = 0.32
OMEGA_L = 0.68
H0_PLANCK = 67.4   # km/s/Mpc
H0_SHOES = 73.0    # km/s/Mpc

# ===================================================================
# COSMIC STAR FORMATION RATE DENSITY
# ===================================================================
# Madau & Dickinson (2014) parametric fit
# ψ(z) = 0.015 × (1+z)^2.7 / (1 + ((1+z)/2.9)^5.6)
# Units: M_sun / yr / Mpc³

def sfrd(z):
    """Cosmic star formation rate density (Madau & Dickinson 2014)."""
    return 0.015 * (1 + z)**2.7 / (1 + ((1 + z) / 2.9)**5.6)

# σ(z) ∝ SFRD(z) / ρ_CMB(z)
# ρ_CMB ∝ (1+z)^4
# Normalized to σ(z=0) = 1

def sigma_relative(z):
    """Relative entropy production density."""
    return sfrd(z) / (1 + z)**4

SIGMA_0 = sigma_relative(0)

def sigma_normalized(z):
    """σ(z) normalized to today's value."""
    return sigma_relative(z) / SIGMA_0

def A_ogsi(z):
    """OGSI metric lapse function A(σ) = 1 + λσ."""
    return 1 + LAMBDA_OGSI * sigma_normalized(z)

# ===================================================================
# ΛCDM BACKGROUND COSMOLOGY
# ===================================================================

def H_ratio_squared(z):
    """H²(z) / H²(0) in flat ΛCDM."""
    return OMEGA_M * (1 + z)**3 + OMEGA_L

def H(z):
    """Hubble parameter H(z) in km/s/Mpc (using Planck H0)."""
    return H0_PLANCK * math.sqrt(H_ratio_squared(z))

def Omega_Lambda_z(z):
    """Dark energy density fraction at redshift z."""
    return OMEGA_L / H_ratio_squared(z)

def Omega_matter_z(z):
    """Matter density fraction at redshift z."""
    return OMEGA_M * (1 + z)**3 / H_ratio_squared(z)

# ===================================================================
# GROWTH FACTOR (linear perturbation theory)
# ===================================================================
# D(a) ∝ H(a) × ∫₀ᵃ da' / (a'H(a'))³
# Growth-factor approximation below; the separate rate f is approximated by Ω_m^0.55.

def growth_factor(z):
    """Linear growth factor D(z), normalized to D(0)=1."""
    # Carroll, Press & Turner (1992) approximation
    om = Omega_matter_z(z)
    ol = Omega_Lambda_z(z)
    D = (5/2) * om / (om**(4/7) - ol + (1 + om/2) * (1 + ol/70))
    D0_om = Omega_matter_z(0)
    D0_ol = Omega_Lambda_z(0)
    D0 = (5/2) * D0_om / (D0_om**(4/7) - D0_ol + (1 + D0_om/2) * (1 + D0_ol/70))
    return D / D0 / (1 + z)

# ===================================================================
# ISW KERNEL
# ===================================================================
# The ISW effect arises from time-varying gravitational potentials:
#   ΔT/T_ISW = -2 ∫ (∂Φ/∂t) / c² dt
#
# In ΛCDM:
#   With the usual growth normalization, Φ ∝ D(a)/a for a fixed comoving mode.
#   The registered numerical kernel below uses an approximate growth rate.
#
# The OGSI multiplicative excess implemented here is an additional model
# assumption, not a derivation of perturbation dynamics from the lapse.

def isw_kernel_lcdm(z):
    """
    ΛCDM ISW kernel (unnormalized).
    Proportional to the rate of change of the gravitational potential.
    """
    om = Omega_matter_z(z)
    # ISW kernel ∝ (1 - f) × H where f ≈ Ω_m^0.55 is the growth rate
    f_growth = om**0.55
    return (1 - f_growth) * math.sqrt(H_ratio_squared(z)) * growth_factor(z)

def relative_enhancement(z):
    """Registered fractional excess, without subtracting one."""
    return LAMBDA_OGSI * sigma_normalized(z) * (15/11)**z


def relative_log_slope(z):
    """Derivative of log(relative_enhancement) for z >= 0."""
    t = 1 + z
    u = (t / 2.9)**5.6
    return math.log(15/11) - (1.3 + 5.6 * u / (1 + u)) / t


def isw_kernel_ogsi(z):
    """Registered multiplicative model evaluated on the approximate baseline."""
    return isw_kernel_lcdm(z) * (1 + relative_enhancement(z))


def contrast(baseline, model):
    """Ratio and percentage excess at a positive baseline."""
    if not (baseline > 0 and math.isfinite(baseline) and math.isfinite(model)):
        raise ValueError("the model comparison requires a finite positive baseline and finite prediction")
    ratio = model / baseline
    return ratio, (ratio - 1) * 100


def sample_bin(lo, hi, step, *, indexed=False):
    """Compare the registered running sum with a grid indexed by exact decimal steps."""
    if not (0 <= lo < hi and step > 0 and all(map(math.isfinite, (lo, hi, step)))):
        raise ValueError("expected a finite increasing bin and positive spacing")
    if indexed:
        # Decide membership before evaluating the floating-point kernels.
        start, stop, width = map(lambda value: Fraction(str(value)), (lo, hi, step))
        for i in range(math.ceil((stop-start)/width)):
            yield float(start+i*width)
    else:
        z = lo
        while z < hi:
            yield z
            if z+step == z:
                raise ValueError("step does not advance the sampled redshift")
            z += step


def integrate(bins, step, *, indexed=False):
    rows = []
    for lo, hi, label in bins:
        baseline = model = 0
        for samples, z in enumerate(sample_bin(lo, hi, step, indexed=indexed), 1):
            baseline += isw_kernel_lcdm(z) * step
            model += isw_kernel_ogsi(z) * step
        ratio, excess = contrast(baseline, model)
        rows.append(dict(z_lo=lo, z_hi=hi, label=label, samples=samples, lcdm=baseline,
                         ogsi=model, ratio=ratio, enhancement_pct=excess))
    total = {name: sum(row[name] for row in rows) for name in ("lcdm", "ogsi", "samples")}
    total["ratio"], total["enhancement_pct"] = contrast(total["lcdm"], total["ogsi"])
    # Identical bin integrals can sum differently on two interpreters.
    # Keep the registered computation and recover what those bins fix
    # exactly. Converting after the addition loses this distinction.
    baseline = sum(Fraction(row["lcdm"]) for row in rows)
    model = sum(Fraction(row["ogsi"]) for row in rows)
    total["bin_sum_excess_pct"] = str(100 * (model - baseline) / baseline)
    return rows, total


def compute_isw_prediction():
    print("=" * 70)
    print("  THE RUBICON — ISW PREDICTION")
    print("  Registered model calculation (not a measured signal)")
    print("=" * 70)

    # --- σ(z) profile ---
    print("\n--- Cosmic Star Formation & Entropy Production ---\n")
    print("z, SFRD, σ(z)/σ(0), A(σ)")

    z_values = [0, 0.1, 0.2, 0.3, 0.5, 0.7, 1.0, 1.5, 2.0, 3.0, 5.0]
    for z in z_values:
        print(z, sfrd(z), sigma_normalized(z), A_ogsi(z))

    # --- ISW signal by redshift ---
    print("\n--- ISW Signal: OGSI vs ΛCDM ---\n")
    print("z, ISW_ΛCDM, ISW_OGSI, ratio, percent excess")

    for z in [0.1, 0.2, 0.3, 0.5, 0.7, 1.0, 1.5, 2.0, 2.5, 3.0]:
        il = isw_kernel_lcdm(z)
        io = isw_kernel_ogsi(z)
        ratio, delta = contrast(il, io)
        print(z, il, io, ratio, delta)

    # --- Integrated ISW by redshift bin ---
    print("\n--- Integrated ISW by Redshift Bin ---\n")

    bins = [
        (0.1, 0.5, "Low-z (nearby)"),
        (0.5, 1.0, "Intermediate"),
        (1.0, 1.5, "Pre-cosmic-noon"),
        (1.5, 2.0, "Cosmic noon"),
        (2.0, 3.0, "High-z"),
    ]

    dz = 0.005
    bin_results, total = integrate(bins, dz)
    indexed, control = integrate(bins, dz, indexed=True)
    total_delta = total["enhancement_pct"]
    print("Bin, sample count, baseline, model, ratio, percent excess")
    for row in [*bin_results, dict(total, label="Total")]:
        span = f'z={row["z_lo"]} to {row["z_hi"]}' if "z_lo" in row else ""
        print(span, row["label"], row["samples"], row["lcdm"], row["ogsi"],
              row["ratio"], row["enhancement_pct"])
    print("Indexed decimal grid:", [row["samples"] for row in indexed],
          "total percent excess", control["enhancement_pct"])
    for label, result in (("Registered", total), ("Indexed", control)):
        exact = Fraction(result["bin_sum_excess_pct"])
        print(label, "percent excess from the stored bins", exact,
              "computed total minus this value", Fraction(result["enhancement_pct"]) - exact)

    # --- THE PREDICTION ---
    print("\n" + "=" * 70)
    print("  THE SPECIFIC PREDICTION")
    print("=" * 70)

    print(f"""
Across the five bins above, the integrated model kernel exceeds the ΛCDM
baseline by {total_delta}%. Each bin contributes in proportion to its
integrated baseline. Giving the five bin percentages equal weight would
instead yield {sum(b['enhancement_pct'] for b in bin_results)/len(bin_results)}%.

The fractional excess decreases throughout the five registered bins.
Continued mathematically, it has one minimum between z=21.246 and 21.247 before
increasing. That continuation is not a validated physical prediction.

To test the registered template, apply the actual survey response to
both models, and compare their joint predictions with the measured
ISW-galaxy cross-correlations and covariance. Agreement with this
template would not establish its unique physical cause.
""")

    # --- Connection to the refractivity model ---
    print("--- Connection to the Rubicon Structure ---\n")
    print(f"  Adopted λ = {LAMBDA_OGSI}; mass-step magnitude |Γ| = 0.033 ± 0.010 mag.")
    print(f"  (11/15)^11 = {Fraction(11, 15)**11}. Compare the shared base in CHECKED.md.")
    print("  Excess = λ × σ(z)/σ(0) × (15/11)^z.")

    # Save results
    results = {
        'lambda_ogsi': LAMBDA_OGSI,
        'omega_m': OMEGA_M,
        'omega_l': OMEGA_L,
        'total_enhancement_pct': total_delta,
        'bin_sum_excess_pct': total['bin_sum_excess_pct'],
        'redshift_step': dz,
        'bins': bin_results,
        'indexed_grid': {'bins': indexed, 'total': control},
        'prediction': f"ISW model excess of {total_delta}% over the baseline in the registered bins",
        'test_method': "ISW-galaxy cross-correlation tomography (Planck × DESI/SDSS)",
        'falsification': "Joint comparison of both templates with survey response and covariance; a fixed percent alone does not establish rejection.",
    }

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "isw_prediction.json"), 'w') as f:
        json.dump(results, f, indent=2)

    print(f"\nResults saved to {OUTPUT_DIR}/isw_prediction.json")
    return results


if __name__ == "__main__":
    compute_isw_prediction()
