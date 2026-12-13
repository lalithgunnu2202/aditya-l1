# CDF files vs `SWIS_BLK_5min.parquet`

## 1. Summary

The Parquet file turns a year of daily CDF files into one small, clean, evenly spaced table. It is much
easier to train a model on. It loses the 5-second detail, so keep the CDF files.

One thing to check: **the 31 October data in the Parquet differs from your local CDF copy** (section 5).

## 2. What is in the Parquet

| Item | Value |
|---|---|
| Period | 2025-10-31 00:00 to 2026-11-12 23:55 UTC |
| Rows | 108,864, one per 5 minutes, evenly spaced, no duplicates |
| Columns | `time_utc`, `total_records`, and a median and valid count for 8 variables |
| Days | 372 with data, 30 of them partial (under 16,000 readings), 6 with none |
| Days with none | 2025-12-17, 2026-02-17, 2026-04-16, 2026-05-22, 2026-08-16, 2026-10-16 |
| Raw readings used | 6,156,409 |

## 3. CDF compared with Parquet

| | CDF files | Parquet | Benefit to you |
|---|---|---|---|
| Files | One per day | One | No loop over files |
| Size | About 370 MB (estimated from two files) | 7.9 MB | About 47 times smaller |
| Rows | About 6.2 million | 108,864 | About 57 times fewer |
| Load time on this PC | About 1.8 s per day, so about 11 min for all (estimate) | 0.14 s | Fast experiments |
| Missing values | `-1e31`, easy to use by mistake | NaN | Safe to do maths on |
| Time | Milliseconds since year 0 | UTC timestamps | Easy to match with the ICME list |
| Missing days | Simply absent | Empty rows | Time steps stay regular |
| Alpha speed | Can be a copy of proton speed | Blank without alpha density | No fake alpha values |
| Noise | Every 5 s reading | 5-minute median | Outliers have little effect |

## 4. What you lose

| Lost | Does it matter? |
|---|---|
| 5-second detail | Yes, for exact boundary timing and turbulence |
| Spread within a window (standard deviation) | Yes. It is a useful ICME feature and is not saved |
| Peaks. On 10 December, top density fell from 24.5 to 21.7 and top speed from 483 to 472 | A little |
| Readings in windows with fewer than 12 values (3-10% on the two local days) | A little |
| `proton_xvelocity` | No, it is the negative of proton speed |
| Uncertainty variables | No, they were empty in the files checked |
| Spacecraft position, units and metadata | Only if you need them later. Units: cm⁻³ and km/s |

## 5. Check against your local CDF files

- **10 December:** every value matches exactly.
- **31 October:** the values differ. The Parquet has 17,259 proton readings for that day, and your local
  file has 5,110. The number of records (17,270) is the same.
  - The likely reason is that the Drive folder holds a different processing of that day. This is not
    confirmed. Compare the two files' `Generation_date`.
  - If so, the "70% missing" finding in `CDF_REPORT.md` applies to your local copy only.

## 6. How complete the year is

| Variables | Windows with a value |
|---|---|
| Proton density, speed, thermal speed | 89% |
| `proton_yvelocity` | 92% |
| `proton_zvelocity` | 80% |
| Alpha density, speed, thermal speed | 47% |

- Proton data is weakest in December 2025 (55%) and February 2026 (76%).
- There are 123 gaps of one hour or more in proton speed. Do not interpolate across them.

Ranges of the 5-minute medians:

| Variable | Min | Median | Max |
|---|---|---|---|
| Proton density (cm⁻³) | 0.01 | 3.05 | 52.7 |
| Proton speed (km/s) | 216 | 437 | 1190 |
| Proton thermal speed (km/s) | 11.6 | 53.4 | 289 |
| Alpha density (cm⁻³) | 0.002 | 0.052 | 2.26 |

70 windows have a thermal speed above the CDF's stated `VALIDMAX` of 200. Check them before training.

## 7. What the year shows about ICMEs

All 24 events in `icme_data_till_july.csv` have data. Each was compared with the 24 hours before its
disturbance time.

| Sign during the ICME | Events showing it |
|---|---|
| Peak density more than twice the earlier median | 18 of 24 |
| Median thermal speed lower | 17 of 24 |
| Median speed higher | 14 of 24 |
| Alpha/proton ratio above 0.08 at least once | 9 of 24 |

- A ratio above 0.08 is about 4 times as common inside ICMEs (2.0% of windows) as outside (0.5%). It is a
  helpful feature, but misses most events if used alone.
- No single sign finds every ICME. Use several together.
- These counts are a first look, not a detection test. A peak over a long event can exceed twice the
  earlier median by chance.
- Only about 12% of windows are inside an ICME, so judge a model by precision and recall, not accuracy.
- The list ends in early July 2026. About 129 days after that have no labels, so do not train on them
  as "no ICME".

## 8. Suggested next steps

1. Add standard deviation, minimum and maximum per window to the notebook and run it again.
2. Confirm which version of 31 October is in Drive.
3. Get ICME labels for July to November 2026.
4. Split training and test data by date, not by random rows.
