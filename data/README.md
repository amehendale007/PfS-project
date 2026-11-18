# Data

Every data file the project reads, with where it came from. The full citations, in MLA
style, are in [docs/sources/works_cited.md](../docs/sources/works_cited.md). The code reads only
the cleaned files in this folder. The original downloads in `raw/` are kept untouched as
the record of what was downloaded.

| File | What it is | Source |
|---|---|---|
| `battery_hourly_2024.csv` | Hourly water levels at The Battery, NY, 2024 (cleaned) | NOAA, "Water Levels" |
| `battery_harcon.csv` | The station's 37 harmonic constituents (cleaned) | NOAA, "Harmonic Constituents" |
| `battery_predictions_2024.csv` | NOAA's predicted tide at The Battery for every hour of 2024 (cleaned) | NOAA, "Tide Predictions" |
| `cartwright_edden_1973_semidiurnal.csv` | Equilibrium amplitudes of the nine semidiurnal tides used to measure the harbour's resonance | Cartwright and Edden, via pyTMD |
| `raw/battery_hourly_2024.csv.numbers` | The original hourly download, as an Apple Numbers file | NOAA, "Water Levels" |
| `raw/battery_harcon.json` | The original harmonic-constituent download | NOAA, "Harmonic Constituents" |
| `raw/battery_predictions_2024.csv` | The original prediction download | NOAA, "Tide Predictions" |
| `raw/battery_datums.json` | The station's datums (MSL, MLLW, NAVD88 and others), in metres above the station's zero | NOAA, "Datums" |

## `battery_hourly_2024.csv`

NOAA station 8518750, The Battery, New York, NY: verified hourly heights from 2024-01-01
00:00 to 2024-12-31 23:00. There are 8,784 rows and no gaps.

- Columns: `datetime` (`YYYY-MM-DD HH:MM`), `water_level_m`, `sigma_m`, `flag_inferred`
  (0/1), `flag_limit` (0/1).
- Units are **metres**, the datum is **mean sea level (MSL)** and times are **GMT**. None
  of the three was recorded with the download. All were confirmed on 18 November 2026
  (plan task 3.3) by fetching the same year from NOAA's data API
  (`api.tidesandcurrents.noaa.gov/api/prod/datagetter`, product `hourly_height`,
  `units=metric`). With `datum=MSL` and `time_zone=gmt`, all 8,784 values, sigmas and
  timestamps are identical to this file. With NAVD88 or MTL, every value is off by 0.063 m
  or 0.030 m, and with `time_zone=lst` (local standard time) only 2 of the 8,784 values
  match. That re-download isn't kept, because it is this file.
- The MSL is the station's 1983–2001 average (`raw/battery_datums.json`). The 2024 values
  run from −1.39 to +1.84 m with a mean of +0.20 m above it, a figure that includes the
  sea-level rise since then. The harmonic table is in feet.
- Four rows have `flag_inferred = 1`, and none have `flag_limit` set.
- Converted from `raw/battery_hourly_2024.csv.numbers` with the `numbers-parser` package
  (Connell). Despite the `.csv` in its name, that file is an Apple Numbers document (a zip
  of `.iwa` protobufs), so it can't be read as CSV. Its original columns were
  `Date Time`, ` Water Level`, ` Sigma`, ` I`, ` L ` (with stray spaces).

## `battery_harcon.csv`

The 37 harmonic constituents from `raw/battery_harcon.json`, one per row, downloaded from
`https://api.tidesandcurrents.noaa.gov/mdapi/prod/webapi/stations/8518750/harcon.json`.

- Columns: `number`, `name`, `description`, `amplitude_ft`, `amplitude_m` (= ft × 0.3048),
  `phase_gmt_deg`, `phase_local_deg`, `speed_deg_per_hr`.
- The JSON's `comments` field was dropped because every row had the same one: the values
  are a vector average over 2018–2022, and over 2002–2022 for SA and SSA.
- `phase_local_deg` is `phase_gmt_deg` shifted to Eastern Standard Time (UTC−5).
- The prediction is h(t) = Σ A·cos(speed·t − phase), using `phase_gmt_deg` when t is in
  UTC. A full NOAA-grade prediction also needs node factors and equilibrium arguments,
  which this table doesn't include. `HarmonicTable.expected_fit` supplies both for M2 and
  S2 only.

## `battery_predictions_2024.csv`

NOAA's predicted (astronomical) tide at The Battery for every hour from 2024-01-01 00:00 to
2024-12-31 23:00, made by NOAA's own software from the station's harmonic constants. It is
used to check `HarmonicTable.expected_fit` and the time zone: a fit of M2 to it should
give the same phase as NOAA's published G carried to 2024, and it does, to 0.1°.

- Downloaded on 18 November 2026 from
  `https://api.tidesandcurrents.noaa.gov/api/prod/datagetter?product=predictions&station=8518750&begin_date=20240101&end_date=20241231&datum=MSL&time_zone=gmt&units=metric&interval=h&format=csv`
  into `raw/battery_predictions_2024.csv`.
- Columns: `datetime` (`YYYY-MM-DD HH:MM`, GMT) and `prediction_m` (metres above MSL),
  renamed from the raw file's `Date Time` and ` Prediction`. There are 8,784 rows, the
  same hours as the observations, and the values are otherwise unchanged.
- Load it with `Observations.load(DATA / "battery_predictions_2024.csv", column="prediction_m")`.

## `raw/battery_datums.json`

The station's tidal datums, downloaded on 18 November 2026 from
`https://api.tidesandcurrents.noaa.gov/mdapi/prod/webapi/stations/8518750/datums.json?units=metric`.
Heights are metres above the station datum (STND): MSL 1.785, MTL 1.755, MLLW 1.002,
NAVD88 1.848, over the 1983–2001 epoch. It also gives the Greenwich high-water interval,
0.84 h, which the README uses as a cross-check on when M2's high water comes. No code reads
this file.

## `cartwright_edden_1973_semidiurnal.csv`

Nine lines copied from `pyTMD/data/cte1973_tab.txt` in pyTMD (Sutterley et al.), commit
`535dea8`. That file is a machine-readable copy of the tables in Cartwright and Edden
(1973), "Corrected Tables of Tidal Harmonics".

- Columns: `name`, `doodson_number`, `degree`, `order`, `doodson_arguments` (the s, h, p,
  N′, p′ multipliers), and `H`, the line's amplitude in Cartwright and Tayler's normalised
  units, with the sign as printed.
- `objects.equilibrium_amplitude()` turns H into metres:
  H × 3√(5/96π) × cos²(latitude), which gives 0.244 m for M2 at the equator. L2's H is
  negative, which is a phase of 180°, so the code uses |H|.
- These nine are the gravitational semidiurnal tides in NOAA's table, less two: LAM2 and
  R2 are left out because their equilibrium heights at The Battery are about 1 mm and
  0.5 mm. NOAA's other constituents are diurnal, long-period or shallow-water tides (such
  as 2SM2 and M4), and none of those is part of this fit.
