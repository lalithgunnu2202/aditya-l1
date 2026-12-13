# SWIS Level 2 bulk file, 10 December 2025: variables and values

File: `AL1_ASW91_L2_BLK_20251210_UNP_9999_999999_V02.cdf`

**Main finding:** this day contains an ICME (the interplanetary part of a CME) that is listed in
`icme_data_till_july.csv`. The data changes clearly around the listed times, so this file is a usable
labelled example. See section 4.

## 1. What the file is

| Item | Value |
|---|---|
| Source | Aditya-L1, ASPEX payload, SWIS (Solar Wind Ion Spectrometer) |
| Product | Level 2 bulk parameters (density, speed, thermal speed), version 02 |
| Coverage | 2025-12-10 00:00:30 to 23:59:56 UTC |
| Size | 17,274 records x 19 variables, one value per record |
| Cadence | 5 s, with no missing timestamps |
| Generated | 2025-12-12 12:43:05, software version 1.5 |
| Quality label | "10, Good quality data" for the whole file. There is no per-record quality flag. |

**`-1e31` means "no measurement".** Replace it with NaN before doing any maths. The file does not say
why a value is missing.

## 2. Variables and their actual ranges

Ranges exclude fill values.

| Variable | Meaning | Unit | Min | Median | Max | Valid rows |
|---|---|---|---|---|---|---|
| `epoch_for_cdf_mod` | Time, in ms since 0000-01-01 | ms | 00:00:30 | - | 23:59:56 | 100% |
| `proton_density` | Protons per cm³ | cm⁻³ | 0.46 | 3.94 | 24.49 | 49.4% |
| `proton_bulk_speed` | Overall proton flow speed | km/s | 319.5 | 383.6 | 483.5 | 49.4% |
| `proton_xvelocity` | Flow along the Sun-Earth line | km/s | -483.5 | -383.6 | -319.5 | 49.4% |
| `proton_yvelocity` | Sideways flow in the ecliptic | km/s | -68.5 | -3.4 | 54.4 | 100% |
| `proton_zvelocity` | North/south flow | km/s | -74.7 | -4.5 | 17.9 | 100% |
| `proton_thermal` | Random proton motion (heat) | km/s | 21.4 | 40.1 | 70.0 | 49.4% |
| `alpha_density` | Alpha particles (He²⁺) per cm³ | cm⁻³ | 0.016 | 0.076 | 0.934 | 49.4% |
| `alpha_bulk_speed` | Alpha flow speed | km/s | 329.3 | 382.9 | 472.9 | 49.4% |
| `alpha_thermal` | Random alpha motion | km/s | 15.0 | 38.9 | 102.4 | 49.4% |
| `spacecraft_xpos` | Position toward the Sun | km | 1,228,034 | 1,228,071 | 1,228,156 | 100% |
| `spacecraft_ypos` | Position sideways | km | -225,517 | -213,497 | -201,338 | 100% |
| `spacecraft_zpos` | Position north/south | km | -100,593 | -99,846 | -99,054 | 100% |

**The six uncertainty variables contain only fill values**, so ignore them: `numden_p_uncer`,
`bulk_p_uncer`, `thermal_p_uncer`, `numden_a_uncer`, `bulk_a_uncer`, `thermal_a_uncer`.

## 3. What the values signify

The bands are approximate rules of thumb from general solar wind knowledge, not from this file.

| Quantity | Low | Typical | High | This file |
|---|---|---|---|---|
| Speed (km/s) | <400: slow wind | 400-500 | >500: fast wind, from a coronal hole or fast CME | 74% of valid rows are slow; none reach 500 |
| Density (cm⁻³) | <3: thin | 3-10 | >15-20: compressed plasma | 21% below 3, 61% typical, 18% above 10 |
| Proton thermal speed (km/s) | <20-25: cold, a possible ICME clue | 30-60 | >70: hot | Mostly typical; cold from 21:00 to 23:40 |
| Alpha/proton density | <0.02: helium-poor | about 0.04 | >0.08: a common ICME clue | Median 0.022, max 0.069; never above 0.08 |

**Directions (GSE coordinates):**
- **X** points to the Sun. Negative Vx means flow away from the Sun, which is normal.
- **Y** points roughly opposite to Earth's orbital motion. Vy is positive in 30% of rows.
- **Z** points to ecliptic north. Positive Vz is northward and negative is southward. Vz is positive in
  23% of rows. It starts near -59 km/s and stays mostly near zero after midday.
- **Position:** the spacecraft is about 1.25 million km from Earth, on the sunward side.

## 4. What happened during the day

`icme_data_till_july.csv` lists this event as:

| Field | Value |
|---|---|
| Disturbance | 2025/12/10 16:46 |
| ICME plasma/field | 2025/12/10 20:00 to 2025/12/12 00:00 |
| ICME speed / maximum speed | 420 / 460 km/s |
| Magnetic field / Dst | 19 nT / -82 nT |
| Linked LASCO CMEs | 2025/12/08 01:38 and 05:12 |

Values below are approximate, taken from 1-minute, 10-minute and hourly medians:

| Time (UT) | Density | Speed | Proton thermal | What it looks like |
|---|---|---|---|---|
| 00:00-01:50 | 0.5-0.9 | 326-341 | 41-51 | Very thin, slow wind |
| 02:00-05:30 | rises to 4-6 | rises from 344 to 422 | 35-49 | Gradual rise, with data gaps |
| 06:00-16:00 | 2.3-4.7 | 411 falling to 370 | 38-61 | Quiet background |
| 16:10-17:00 | peaks at 8.7 | 381-397 | 39-46 | Modest step near the listed disturbance (16:46) |
| 19:08 | about 8 | 395 | drops from 43 to 28 in one minute | Alphas rise sharply in the minutes around it |
| 19:37-20:20 | 16-22 | 397-399 | 34-38 | Densest plasma of the day, around the listed ICME start (20:00) |
| 20:30-20:50 | 6-12 | jumps from 399 to about 445 | spikes to 65 | Sharp boundary |
| 21:00-23:40 | 10-13 | 441-463 | 22-27 | Faster and unusually cold, consistent with ICME plasma |
| 23:40-23:59 | about 9 | 453-467 | 43-46 | Briefly warm again; the last readings are back near 29 |

- **The labels and data agree reasonably well.** The density peak sits around the listed start, and the
  clearest change in speed and temperature comes about 30-60 minutes later.
- **The ICME continues into the next day**, so this file covers only its first 4 hours. The 11 December
  file is needed for the rest.
- **The alpha/proton ratio would miss this event** with the usual 0.08 threshold.
- **Speed alone would also be weak**, because the event never reaches 500 km/s. The combination of rising
  speed, high density and falling thermal speed is much clearer.
- **This is an interpretation, not proof.** Magnetic field data is needed to confirm the boundaries.

## 5. Traps in this file

1. **About half of the main data is missing.** All proton and alpha density, speed and thermal values,
   and Vx, are missing together. Only Vy and Vz are always present.
2. **There are long gaps.** The longest are 57 minutes (from 09:32), 45 minutes (from 08:33) and
   21 minutes (from 07:22). Of the 144 ten-minute blocks, 12 have no valid data.
3. **Vx is not an independent measurement.** It equals `-proton_bulk_speed` in every valid row.
4. **Alpha thermal speed looks artificially limited.** It always lies between 0.5 and 1.5 times the proton
   value, and no values fall between 0.65 and 0.75. Both suggest an effect of the fitting process.
5. **`VALIDMIN` is wrong for velocity components.** It is 0, so filtering with it would delete every Vx
   value, 12,020 Vy values and 13,226 Vz values.
6. **The metadata has mistakes.** The epoch unit says "sec" but the values are milliseconds. `DEPEND_0`
   points to `epoch_for_cdf`, which doesn't exist; the variable is `epoch_for_cdf_mod`.
7. **Densities are "preliminary"** according to the metadata. Trust their changes more than their
   absolute values.
8. **Converting thermal speed to temperature is ambiguous.** The median is about 0.10 million K if
   v = √(2kT/m), or 0.19 million K if v = √(kT/m). The file doesn't say which applies. This matters for
   the common "colder than half the expected temperature" ICME test: after 21:00 the hourly ratio is
   0.45-0.59 with the first formula, but 0.90-1.17 with the second.

## 6. Comparison with the 31 October file

The variables and their metadata are identical. The values are very different:

| | 31 October | 10 December |
|---|---|---|
| Wind type | Fast, thin, hot | Slow, then an ICME |
| Median speed (km/s) | 670.5 | 383.6 |
| Median density (cm⁻³) | 1.55 | 3.94 |
| Median proton thermal speed (km/s) | 110.6 | 40.1 |
| Median alpha/proton ratio | 0.0055 | 0.022 |
| Valid proton rows | 29.6% | 49.4% |
| Rows with alpha speed copied from protons | 1,189 | 0 |
| In the ICME list | Unknown: the list starts on 7 November | Yes |

Higher speed alone does not indicate a CME: this ICME day was much slower than the October day, which
looks like an ordinary fast stream.

## 7. Using it for CME detection

- **Best features:** changes over time in speed, density and proton thermal speed.
- **Drop:** Vx, the uncertainty variables and the spacecraft position.
- **Average first:** 5-10 minute medians reduce noise, but leave the longest gaps empty.
- **Do not fill long gaps blindly.** Interpolating across 57 minutes would invent data.

## 8. Open items

- The official SWIS data manual was not found, so the quality code and the cause of the missing data are
  unconfirmed. Check the PRADAN portal: https://pradan.issdc.gov.in/al1/
