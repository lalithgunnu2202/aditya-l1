# SWIS Level 2 bulk file: variables and values

File: `AL1_ASW91_L2_BLK_20251031_UNP_9999_999999_V02.cdf`

## 1. What the file is

| Item | Value |
|---|---|
| Source | Aditya-L1, ASPEX payload, SWIS (Solar Wind Ion Spectrometer) |
| Product | Level 2 bulk parameters (density, speed, thermal speed), version 02 |
| Coverage | 2025-10-31 00:00:28 to 23:59:58 UTC |
| Size | 17,270 records x 19 variables, one value per record |
| Cadence | 5 s, with two small gaps (20 s at 11:48:18 and 15 s at 12:00:43) |
| Quality label | "10, Good quality data" for the whole file. There is no per-record quality flag. |

**`-1e31` means "no measurement".** Replace it with NaN before doing any maths. The file does not say why a value is missing.

## 2. Variables and their actual ranges

Ranges exclude fill values.

| Variable | Meaning | Unit | Min | Median | Max | Valid rows |
|---|---|---|---|---|---|---|
| `epoch_for_cdf_mod` | Time, in ms since 0000-01-01 | ms | 00:00:28 | - | 23:59:58 | 100% |
| `proton_density` | Protons per cm³ | cm⁻³ | 0.078 | 1.55 | 2.86 | 29.6% |
| `proton_bulk_speed` | Overall proton flow speed | km/s | 526.9 | 670.5 | 822.4 | 29.6% |
| `proton_xvelocity` | Flow along the Sun–Earth line | km/s | −822.4 | −670.5 | −526.9 | 29.6% |
| `proton_yvelocity` | Sideways flow in the ecliptic | km/s | −14.0 | 28.0 | 200.0 | 98.3% |
| `proton_zvelocity` | North/south flow | km/s | −99.2 | 24.3 | 129.0 | 100% |
| `proton_thermal` | Random proton motion (heat) | km/s | 45.0 | 110.6 | 200.6 | 29.6% |
| `alpha_density` | Alpha particles (He²⁺) per cm³ | cm⁻³ | 0.0035 | 0.0079 | 0.084 | 22.5% |
| `alpha_bulk_speed` | Alpha flow speed | km/s | 447.8 | 678.9 | 822.4 | 29.6% (see section 4, item 3) |
| `alpha_thermal` | Random alpha motion | km/s | 36.1 | 106.9 | 199.7 | 22.3% |
| `spacecraft_xpos` | Position toward the Sun | km | 1,429,222 | 1,434,025 | 1,438,862 | 100% |
| `spacecraft_ypos` | Position sideways | km | −659,158 | −656,690 | −654,072 | 100% |
| `spacecraft_zpos` | Position north/south | km | 38,781 | 40,732 | 42,673 | 100% |

**Uncertainty variables** are effectively empty:
- `numden_p_uncer`, `bulk_p_uncer`, `thermal_p_uncer`, `numden_a_uncer` and `bulk_a_uncer` contain only fill values.
- `thermal_a_uncer` has one value (1040.7, at 05:31:23). Its matching `alpha_thermal` is missing, so ignore it.

## 3. What the values signify

The bands below are approximate rules of thumb from general solar wind knowledge, not from this file.

| Quantity | Low | Typical | High | This file |
|---|---|---|---|---|
| Speed (km/s) | <400: slow wind | 400–500 | >500: fast wind, from a coronal hole or CME | Every valid value is fast; 26% are ≥700 |
| Density (cm⁻³) | <3: thin | 3–10 | >15–20: compressed, such as a shock sheath | Thin all day |
| Proton thermal speed (km/s) | <20–25: cold, possibly a CME interior | 30–60 | >70: hot | Mostly hot |
| Alpha/proton density | <0.02: helium-poor | about 0.04 | >0.08: a common CME clue | Median 0.0055; only 9 rows exceed 0.08 |

**Directions (GSE coordinates):**
- **X** points to the Sun, so negative Vx means flow away from it, which is normal.
- **Y** points roughly opposite to Earth's orbital motion. Vy is positive in 99% of valid rows.
- **Z** points to ecliptic north. Vz is positive in 68% of rows, so positive means northward and negative means southward.
- **Position:** the spacecraft is about 1.58 million km sunward of Earth, consistent with an orbit around L1.

**Trend over the day:** the hourly median speed fell from about 727 km/s at 02h to 587 km/s at 23h. Thermal speed fell from about 139 to 83 km/s. Speed and thermal speed are strongly correlated (0.82). This looks like a fast stream slowly decaying, not a CME arrival, but magnetic field data would be needed to confirm that.

## 4. Traps in this file

1. **About 70% of the main data is missing.** Density, bulk speed, Vx and proton thermal speed are always missing together. The longest gaps between valid readings are about 30 minutes.
2. **Vx is not an independent measurement.** It equals `-proton_bulk_speed` in every valid row, so don't use both as ML features.
3. **Some alpha speeds appear to be copied.** In 1,189 rows the alpha speed equals the proton speed exactly, and alpha density and thermal speed are missing. Use `alpha_bulk_speed` only where `alpha_density` is valid (3,887 rows).
4. **Alpha thermal speed looks artificially limited.** It always lies between 0.5 and 1.5 times the proton value, which suggests limits in the fitting process.
5. **Alpha density is suspiciously low.** A median ratio of 0.55% is far below the usual 4% or so. The metadata calls both densities "preliminary". Don't apply the 0.08 CME threshold without calibrating it first.
6. **`VALIDMIN` is wrong for velocity components.** It is 0, so filtering with it would delete all Vx values, 5,613 Vz values and 139 Vy values.
7. **The last record is an outlier.** At 23:59:58 it has the day's highest speed and thermal speed and its lowest density. Consider excluding it.
8. **The metadata has mistakes.** The epoch unit says "sec" but the values are milliseconds. `DEPEND_0` points to `epoch_for_cdf`, which doesn't exist; the variable is `epoch_for_cdf_mod`.
9. **Converting thermal speed to temperature is ambiguous.** The median is about 0.74 million K if v = √(2kT/m), or 1.48 million K if v = √(kT/m). The file doesn't say which applies. The SWIS paper (Kumar et al., 2025, https://arxiv.org/html/2507.17523v1) defines σ² = kT/m for its moments, but does not explicitly define this variable.

The same paper reports that SWIS **speed** agrees well with NASA's Wind spacecraft (R² ≈ 0.94), while density and thermal speed match in trend but differ in absolute value. Speed is therefore the most trustworthy variable.

## 5. Using it for CME detection

- **Best features:** proton speed, then relative changes in density and thermal speed.
- **Use with caution:** the alpha/proton ratio, Vy and Vz.
- **Drop:** Vx, all uncertainty variables, and position, which only tracks the orbit.
- **Average first:** 5–10 minute medians would reduce noise and fill some gaps, but not the longest ones.
- **Label mismatch:** the events in `icme_data_till_july.csv` are from November 2025, so they don't overlap this file. Only its first four rows were checked.

## 6. Open items

- The official SWIS data manual was not found, so the quality code definitions and the cause of the 70% missing data remain unconfirmed. The PRADAN portal (https://pradan.issdc.gov.in/al1/) is the place to look.
- `understand_cdf.py` treats `-1e31` as real data for variables without a `FILLVAL` attribute, so its min and mean for `thermal_a_uncer` are meaningless. This is not yet fixed.
- `../process_cdf.py` comments that the epoch starts in 2000, but it starts in year 0. The dates still come out right because the 2000-year correction cancels the error. `cdflib.cdfepoch.to_datetime(epoch)` does this directly.
