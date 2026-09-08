#!/usr/bin/env python3
"""Recalculate Chapter VII's gamma-gamma absorption tables (NumPy + SciPy).

Equations (7.46) and (7.48) assume a black-body photon field and the
Breit-Wheeler pair-production cross section. All integration variables and
results are dimensionless: epsilon = E_gamma / (m_e^2 c^4 / kT),
eta = R_ph / R_c, and the path-length result is l_gamma / l_0.

This optional scientific check does not participate in the LaTeX build.
It prints values at the book's tabulation points and checks convergence;
it does not edit the manuscript or compare serialized source files.
"""

import numpy as np
from scipy.special import roots_legendre


def pair_kernel(v):
    """Common dimensionless cross-section factor in (7.46) and (7.48)."""
    return v / (1 - v**2) ** 2 * (
        (3 - v**4) * np.log((1 + v) / (1 - v)) + 2 * v * (v**2 - 2)
    )


def planck_tail(argument):
    """Integral of the Planck factor, evaluated without cancellation."""
    return -np.log1p(-np.exp(-argument))


def absorption_tables(nodes):
    roots, weights = roots_legendre(nodes)
    v, weights = (roots + 1) / 2, weights / 2
    cross_section = pair_kernel(v) * weights

    # Table 7.4: isotropic black-body radiation, equation (7.46).
    energies = np.array([0.1, 0.2, 0.3, 0.5, 0.7, 0.9, 1, 2, 3, 4, 5, 7, 10])
    path_lengths = np.array([
        epsilon**2 / np.sum(
            cross_section * planck_tail(1 / (epsilon * (1 - v**2)))
        )
        for epsilon in energies
    ])

    # Table 7.5: outward photon outside a spherical photosphere, (7.48).
    energies_outside = np.array([1, 2.15, 3, 6, 10, 20, 30])
    radius_ratios = np.array([0.1, 0.3, 0.5, 0.7, 0.9, 1])
    optical_depths = np.empty((len(energies_outside), len(radius_ratios)))
    for j, eta in enumerate(radius_ratios):
        x = eta * v
        # 1-sqrt(1-x^2) = x^2/(1+sqrt(1-x^2)); stable near x=0.
        angular_factor = x**2 / (1 + np.sqrt(1 - x**2))
        denominator = angular_factor[:, None] * (1 - v[None, :] ** 2)
        for i, epsilon in enumerate(energies_outside):
            inner = np.sum(
                planck_tail(2 / (epsilon * denominator)) * cross_section,
                axis=1,
            )
            optical_depths[i, j] = np.sum(inner * eta * weights / x**2)
    return energies, path_lengths, energies_outside, radius_ratios, optical_depths


def main():
    coarse = absorption_tables(400)
    fine = absorption_tables(800)
    relative_change = max(
        np.max(np.abs(coarse[index] / fine[index] - 1)) for index in (1, 4)
    )
    if relative_change > 1e-5:
        raise RuntimeError(f"Quadrature has not converged: {relative_change:.3g}")
    if np.any(fine[1] <= 0) or np.any(fine[4] <= 0):
        raise RuntimeError("Absorption lengths and optical depths must be positive")
    print(f"400 to 800 nodes: maximum relative change {relative_change:.3g}")
    print("Table 7.4: epsilon_gamma, l_gamma/l_0")
    for epsilon, length in zip(fine[0], fine[1]):
        print(f"{epsilon:g}: {length:.8g}")
    print("Table 7.5: epsilon_gamma; eta =", ", ".join(map(str, fine[3])))
    for epsilon, row in zip(fine[2], fine[4]):
        print(f"{epsilon:g}: " + ", ".join(f"{value:.8g}" for value in row))


if __name__ == "__main__":
    main()
