# Dimuon Mass Demo

A small Python example of a basic particle-physics analysis: simulate a
dimuon invariant-mass spectrum (Z boson signal + background), then fit the peak.

## What it does
- Computes invariant mass from (pT, eta, phi) of two muons
- Generates toy signal (Breit-Wigner with detector smearing) and background
- Fits a Gaussian peak plus exponential background with `scipy.optimize.curve_fit`
- Saves a plot of the data and fit

## Run
```bash
pip install -r requirements.txt
python dimuon_mass.py
```

## Output
Prints the fitted Z mass and width, and writes `dimuon_mass.png`.

## Possible extensions
- Use real open data from the [CERN Open Data Portal](https://opendata.cern.ch)
- Add a proper Voigt-profile fit
- Add unit tests for `invariant_mass`
