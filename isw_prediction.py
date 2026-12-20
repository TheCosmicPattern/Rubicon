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

import math
import json
import os

OUTPUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "experiment_results")

# ===================================================================
# OGSI METRIC
# ===================================================================
# ds² = -A²(σ)c²dt² + a²(t)dx²
# A(σ) = 1 + λσ
# λ ≈ 0.03 (from Pantheon+SH0ES mass step, 3.4σ detection)
# σ = sSFR × m* / ρ_CMB (entropy production density)

LAMBDA_OGSI = 0.03  # From Γ = -0.033 ± 0.010 mag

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
    # dΦ/dt ∝ f(Ω_Λ) × H(z)
    # The ISW effect is strongest during matter→DE transition
    om = Omega_matter_z(z)
    ol = Omega_Lambda_z(z)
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


# ===================================================================
# COMPUTE THE PREDICTION
# ===================================================================

def compute_isw_prediction():
    print("=" * 70)
    print("  THE RUBICON — ISW PREDICTION")
    print("  Registered model calculation (not a measured signal)")
    print("=" * 70)

    # --- σ(z) profile ---
    print("\n--- Cosmic Star Formation & Entropy Production ---\n")
    print(f"{'z':>6} {'SFRD':>10} {'σ(z)/σ(0)':>10} {'A(σ)':>10}")
    print("-" * 40)

    z_values = [0, 0.1, 0.2, 0.3, 0.5, 0.7, 1.0, 1.5, 2.0, 3.0, 5.0]
    for z in z_values:
        print(f"{z:>6.1f} {sfrd(z):>10.4f} {sigma_normalized(z):>10.4f} {A_ogsi(z):>10.6f}")

    # --- ISW signal by redshift ---
    print("\n--- ISW Signal: OGSI vs ΛCDM ---\n")
    print(f"{'z':>6} {'ISW_ΛCDM':>10} {'ISW_OGSI':>10} {'Ratio':>10} {'Δ(%)':>8}")
    print("-" * 48)

    for z in [0.1, 0.2, 0.3, 0.5, 0.7, 1.0, 1.5, 2.0, 2.5, 3.0]:
        il = isw_kernel_lcdm(z)
        io = isw_kernel_ogsi(z)
        ratio = io / il if il > 0 else 0
        delta = (ratio - 1) * 100
        print(f"{z:>6.1f} {il:>10.6f} {io:>10.6f} {ratio:>10.6f} {delta:>7.2f}%")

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
    bin_results = []

    print(f"{'Bin':>20} {'Samples':>7} {'ΛCDM':>10} {'OGSI':>10} {'OGSI/ΛCDM':>10} {'Δ(%)':>8}")
    print("-" * 62)

    for z_lo, z_hi, label in bins:
        int_lcdm = 0
        int_ogsi = 0
        samples = 0
        z = z_lo
        while z < z_hi:
            int_lcdm += isw_kernel_lcdm(z) * dz
            int_ogsi += isw_kernel_ogsi(z) * dz
            samples += 1
            z += dz
        ratio = int_ogsi / int_lcdm if int_lcdm > 0 else 0
        delta = (ratio - 1) * 100
        bin_results.append({
            'z_lo': z_lo, 'z_hi': z_hi, 'label': label,
            'samples': samples,
            'lcdm': int_lcdm, 'ogsi': int_ogsi,
            'ratio': ratio, 'enhancement_pct': delta,
        })
        print(f"  z={z_lo:.1f}-{z_hi:.1f} {label:>12} {samples:>7} {int_lcdm:>10.6f} {int_ogsi:>10.6f} {ratio:>10.6f} {delta:>7.2f}%")

    # Total
    total_lcdm = sum(b['lcdm'] for b in bin_results)
    total_ogsi = sum(b['ogsi'] for b in bin_results)
    total_ratio = total_ogsi / total_lcdm if total_lcdm > 0 else 0
    total_delta = (total_ratio - 1) * 100
    total_samples = sum(b['samples'] for b in bin_results)
    print(f"  {'TOTAL':>20} {total_samples:>7} {total_lcdm:>10.6f} {total_ogsi:>10.6f} {total_ratio:>10.6f} {total_delta:>7.2f}%")

    # --- THE PREDICTION ---
    print("\n" + "=" * 70)
    print("  THE SPECIFIC PREDICTION")
    print("=" * 70)

    print(f"""
OGSI predicts the ISW signal is enhanced by {total_delta:.1f}% relative to ΛCDM.

The enhancement profile follows σ(z):
  - Strongest at LOW redshift (z < 0.5): +{bin_results[0]['enhancement_pct']:.2f}%
  - Intermediate (z = 0.5-1.0):          +{bin_results[1]['enhancement_pct']:.2f}%
  - Weakening toward cosmic noon (z > 1): +{bin_results[2]['enhancement_pct']:.2f}%
  - Minimal at high redshift (z > 2):     +{bin_results[4]['enhancement_pct']:.2f}%

ΛCDM predicts NONE of this enhancement.

The fractional excess decreases throughout the five registered bins.
Continued mathematically, it has a unique minimum near z=21.247 before
increasing. That continuation is not a validated physical prediction.

To test the registered template, apply the actual survey response to
both models, and compare their joint predictions with the measured
ISW-galaxy cross-correlations and covariance. Agreement with this
template would not establish its unique physical cause.
""")

    # --- Connection to the refractivity model ---
    print("--- Connection to the Rubicon Structure ---\n")
    print(f"  Adopted λ = {LAMBDA_OGSI}; mass-step magnitude |Γ| = 0.033 ± 0.010 mag.")
    print(f"  (11/15)^11 = {(11/15)**11:.6f}; numerical proximity is not a derivation.")
    print("  Excess = λ × σ(z)/σ(0) × (15/11)^z.")

    # Save results
    results = {
        'lambda_ogsi': LAMBDA_OGSI,
        'omega_m': OMEGA_M,
        'omega_l': OMEGA_L,
        'total_enhancement_pct': total_delta,
        'redshift_step': dz,
        'bins': bin_results,
        'prediction': f"ISW model excess of {total_delta:.1f}% over the baseline in the registered bins",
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
