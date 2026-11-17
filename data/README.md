# Data

Every data file the project reads, with where it came from. The full citations, in MLA
style, are in [../sources/works_cited.md](../sources/works_cited.md). The code reads only
the cleaned files in this folder. The original downloads in `raw/` are kept untouched as
the record of what was downloaded.

| File | What it is | Source |
|---|---|---|
| `battery_hourly_2024.csv` | Hourly water levels at The Battery, NY, 2024 (cleaned) | NOAA, "Water Levels" |
| `battery_harcon.csv` | The station's 37 harmonic constituents (cleaned) | NOAA, "Harmonic Constituents" |
| `cartwright_edden_1973_semidiurnal.csv` | Equilibrium amplitudes of the nine semidiurnal tides used to measure the harbour's resonance | Cartwright and Edden, via pyTMD |
| `raw/battery_hourly_2024.csv.numbers` | The original hourly download, as an Apple Numbers file | NOAA, "Water Levels" |
| `raw/battery_harcon.json` | The original harmonic-constituent download | NOAA, "Harmonic Constituents" |

## `battery_hourly_2024.csv`

NOAA station 8518750, The Battery, New York, NY: verified hourly heights from 2024-01-01
00:00 to 2024-12-31 23:00. There are 8,784 rows and no gaps.

- Columns: `datetime` (`YYYY-MM-DD HH:MM`), `water_level_m`, `sigma_m`, `flag_inferred`
  (0/1), `flag_limit` (0/1).
- Units are **metres**. This is inferred from the values, which run from −1.39 to +1.84
  with a mean of +0.20. The harmonic table is in feet.
- The datum and time zone were not recorded with the download (probably MSL and GMT,
  NOAA's defaults). They matter for phases, not amplitudes. Plan task 3.3 is to confirm
  them.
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
  which this table doesn't include.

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
