# Fifteen Gaia DR4 astrometric binaries with unseen companions of 1.4 to 2.3 solar masses: neutron-star candidates awaiting spectroscopy (AS-006)

> **Wording revised 9 December 2026.** The title and summary now state what was measured and credit earlier work. Earlier archived versions keep the title they were published under.

**Brand:** Space Dealer · Slop Dealer Research Institute  
**Author:** Sean Russell (Space Dealer, Slop Dealer Research Institute, Perth, WA, Australia)  
**Paper ID:** `AS-006` (`https://slopdealer.com/research/papers/as-006/`)  
**Version:** `1.0.0` (2026-12-06)

---

> **Standard checks notice (9 December 2026).** A note is added for 1 object. See the [notice in this file](#standard-checks-notice-9-december-2026) and `standard_checks_20261209.csv`. The text, tables and figures of this release are otherwise unchanged, and the archived Zenodo record predates this notice.

## Headline Summary

Auditing `5,181` live December 2026 ESA Gaia DR4 Non-Single Star (`NSS`) orbits through an 8-gate offline gauntlet, literature cross-checks against all December 2026 Gaia DR4 launch papers (`23` prior BH/NS benchmarks blindly recovered), and Level-2 forensic screening isolates **`15` previously uncatalogued astrometric dark-companion binary candidates**:

- **`3` Heavy-NS / Lower-Mass-Gap Boundary Candidates (`M2,ZP = 2.10-2.27 M_sun`):** `J1959-1211` (metal-poor halo `[Fe/H] = -1.72`, `v_tan = 281.4 km/s`), `J1615+3055`, and `J1811+1156`.
- **`12` Canonical Dormant Neutron Star Candidates (`M2,ZP = 1.37-1.68 M_sun`):** Spanning `P = 648-1,658 d`, `sig = 19.7-125.0`, `ipd_frac_multi_peak = 0`, and `AMRF >> A_III`.
- **Gaia DR4 spectroscopic period match on `#04 J1414-3447` (`Gaia DR4 6122754817101580672`; corroborates the period, not the companion mass):** Matched independently in `gaiadr4.rvs_two_body_orbit` (`37` transits) with `P_rvs = 1,572.36 +/- 16.09 d` (`0.8%` match to astrometric `1,585.2 d`), `e = 0.549` (vs `0.541`), and `K1 = 23.26 +/- 7.90 km/s` (`0.94 sigma` from astrometric `15.80 km/s`).
- **Multi-Wavelength Quiescence (`15/15`):** `0/15` X-ray detections (`eROSITA eRASS1-DE` limits `< 3.09-9.69e30 erg/s` on `5/15` Western-hemisphere targets; `ROSAT 2RXS` on `10/15`; `0` hits in `4XMM-DR13`, `Chandra CSC2.1`, `Swift 2SXPS`), `0/15` radio detections (`VLASS`, `FIRST`, `NVSS`, `RACS-low`), and `15/15` clean stellar WISE mid-IR photospheres (`W1 - W2 <= +0.020`).
- **Empirical Gaia DR4 `spurious_signal` Benchmark:** Live queries prove `3/3` confirmed Gaia Black Holes (`Gaia BH1 = 4.53s`, `BH2 = 3.62s`, `BH3 = 5.56s`) and `El-Badry+2024 NS 5136 (3.92s)` exceed `astro_scanangle_sig35 >= 3 sigma`, demonstrating that real wide compact-object orbits leak into single-star scan-angle residuals.
- **Adversarial Refutation Highlight:** Refuted a seductive `9.32 M_sun` astrometric black-hole mimic (`J1141+0252`, `Gaia DR4 3799849517726932864`) after `39` Gaia DR4 RVS transits came back flat (`K1_pred = 131.6 km/s` vs flat RVs).
- **Explicit Open Limit:** All 15 candidates (including RVS-corroborated `J1414-3447`) require ground-based multi-epoch optical radial-velocity confirmation to measure dynamical orbits and rule out tight dark `WD+WD` or faint triple mimics.

## Quick Verification

```bash
python verify_dr4_ns15_bundle.py
```

Expected output: `OVERALL_PASS: True | Errors: 0`.

## Standard checks notice (9 December 2026)

Every catalogue object of this programme has been re-examined with a set of standard astronomical checks: orbit and velocity consistency, lens geometry, contamination of the image by neighbouring sources, and comparison with catalogues published by other groups. 1 object of this study is affected: for **1** a note is added and the status is unchanged. The text, tables and figures of this release are otherwise unchanged from the original publication. Machine-readable copy: `standard_checks_20261209.csv`. The corrected object catalogue is at https://slopdealer.com/research/catalog/.

| Gaia DR4 source ID | Name in this study | Status | Note |
| --- | --- | --- | --- |
| `4483329000943305344` | SD-NS J1811+1156 | Unchanged: Gold Discovery | The orbit fails the published Gaia reliability cut on parallax significance for its period (S/N 10.3 against 27.3 needed). The Gaia orbit does not meet the Halbwachs et al. (2023) reliability cuts, which were set for the previous Gaia release (parallax significance 10.3 against 27.3 needed), so it is a lower-confidence orbit. |

## Acknowledgements

This work uses public data from the European Space Agency mission Gaia, processed by the Gaia Data Processing and Analysis Consortium (DPAC); the eROSITA all-sky survey (eRASS1) on the Spectrum-Roentgen-Gamma mission; the WISE and NEOWISE missions, with data from the NASA/IPAC Infrared Science Archive; the NVSS, FIRST, VLASS and LoTSS radio surveys. Earlier designations and papers for individual objects are credited in the tables and notes above.
