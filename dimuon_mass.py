"""Simulate a dimuon invariant-mass spectrum and fit the Z boson peak.

A small, self-contained example of a typical particle-physics analysis:
generate toy data, compute a kinematic quantity, histogram it, and fit it.
"""
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

rng = np.random.default_rng(42)
MZ, GAMMA = 91.19, 2.50  # Z boson mass and width in GeV


def invariant_mass(pt1, eta1, phi1, pt2, eta2, phi2, m_mu=0.1057):
    """Invariant mass of two particles from (pT, eta, phi), in GeV."""
    def four_vec(pt, eta, phi):
        px, py, pz = pt * np.cos(phi), pt * np.sin(phi), pt * np.sinh(eta)
        e = np.sqrt(px**2 + py**2 + pz**2 + m_mu**2)
        return e, px, py, pz

    e1, px1, py1, pz1 = four_vec(pt1, eta1, phi1)
    e2, px2, py2, pz2 = four_vec(pt2, eta2, phi2)
    m2 = (e1 + e2)**2 - (px1 + px2)**2 - (py1 + py2)**2 - (pz1 + pz2)**2
    return np.sqrt(np.clip(m2, 0, None))


def simulate_signal(n):
    """Toy Z -> mu+ mu- events: Breit-Wigner mass with detector smearing."""
    m = MZ + (GAMMA / 2) * np.tan(np.pi * (rng.random(n) - 0.5))
    m = m[(m > 60) & (m < 120)]
    return m + rng.normal(0, 1.2, m.size)  # detector resolution


def simulate_background(n):
    """Toy continuum background: falling exponential spectrum."""
    return 60 + rng.exponential(30, n)


def peak_model(x, amp, mu, sigma, b0, slope):
    """Gaussian peak on top of an exponential background."""
    return amp * np.exp(-0.5 * ((x - mu) / sigma)**2) + b0 * np.exp(-slope * (x - 60))


def main():
    masses = np.concatenate([simulate_signal(20000), simulate_background(15000)])
    masses = masses[(masses > 60) & (masses < 120)]

    counts, edges = np.histogram(masses, bins=60, range=(60, 120))
    centers = 0.5 * (edges[:-1] + edges[1:])

    popt, pcov = curve_fit(peak_model, centers, counts,
                           p0=[1500, 91, 2, 500, 0.03],
                           sigma=np.sqrt(np.maximum(counts, 1)))
    perr = np.sqrt(np.diag(pcov))
    print(f"Fitted Z mass:  {popt[1]:.2f} +/- {perr[1]:.2f} GeV (true {MZ})")
    print(f"Fitted width:   {abs(popt[2]):.2f} +/- {perr[2]:.2f} GeV")

    x = np.linspace(60, 120, 500)
    plt.errorbar(centers, counts, yerr=np.sqrt(counts), fmt="ko", ms=3, label="Toy data")
    plt.plot(x, peak_model(x, *popt), "r-", label="Gaussian + exponential fit")
    plt.xlabel("Dimuon invariant mass [GeV]")
    plt.ylabel("Events / GeV")
    plt.legend()
    plt.savefig("dimuon_mass.png", dpi=150, bbox_inches="tight")
    print("Saved dimuon_mass.png")


if __name__ == "__main__":
    main()
