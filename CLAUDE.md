# CLAUDE.md

Data folder for tidal analysis of NOAA station **8518750 — The Battery, New York, NY**. There is no code yet. Use the cleaned CSVs for analysis; the originals are kept as raw sources.

## Project
02-120 project: an interactive equilibrium-tide simulator that asks how Earth's tides would change if the Moon were made of cheese (lower density means less lunar mass). See `proposal.md` for the full proposal.

Before changing the Moon, the real-Moon model must reproduce these validation targets:
- Lunar-to-solar tidal force ratio ≈ 2.2
- Dominant period 12.42 h (M2)
- Spring-neap cycle 14.77 days
- Moon mass = 0 → only a 12.00 h solar tide
- Predictions should match the NOAA 2024 data and the published M2/S2 amplitudes in `battery_harcon.csv`.

## Files

### `battery_hourly_2024.csv` (cleaned — use this)
Hourly observed water levels, 2024-01-01 00:00 to 2024-12-31 23:00: 8,784 rows, complete with no gaps.

- Columns: `datetime` (`YYYY-MM-DD HH:MM`), `water_level_m`, `sigma_m`, `flag_inferred` (0/1), `flag_limit` (0/1).
- **Units are metres** (inferred, since values range from −1.39 to +1.84 with mean +0.20). This differs from the harmonic table, which is in feet.
- The datum and time zone are not recorded (probably MSL and GMT, NOAA's defaults). Confirm before comparing phases.
- 4 rows have `flag_inferred = 1`. No rows have `flag_limit` set.

### `battery_harcon.csv` (cleaned — use this)
The 37 harmonic constituents from `battery_harcon.json`, one per row.

- Columns: `number`, `name`, `description`, `amplitude_ft`, `amplitude_m` (= ft × 0.3048), `phase_gmt_deg`, `phase_local_deg`, `speed_deg_per_hr`.
- The JSON `comments` field was dropped because it is identical on every row (see below).

### `battery_harcon.json` (raw source)
NOAA harmonic constituents for station 8518750, from
`https://api.tidesandcurrents.noaa.gov/mdapi/prod/webapi/stations/8518750/harcon.json`.

- Top-level keys: `units` (`"feet"`), `HarmonicConstituents` (list of 37), `self` (source URL).
- Each constituent has: `number`, `name` (e.g. `M2`, `S2`, `N2`, `K1`, `O1`, `SA`, `SSA`, …), `description`, `amplitude` (feet), `phase_GMT` and `phase_local` (degrees), `speed` (degrees/hour), `comments`.
- Comments say the values are a vector average of 2018–2022; SA and SSA come from 2002–2022.
- M2 is the dominant constituent (amplitude about 2.2 ft).
- Tidal prediction: h(t) = Σ A·cos(speed·t − phase). Use `phase_GMT` when t is in UTC. A full prediction also needs node factors and equilibrium arguments, which this file does not include.

### `battery_hourly_2024.csv.numbers` (raw source)
Despite the `.csv` in the name, this is an **Apple Numbers file** (a zip of `.iwa` protobufs), so it cannot be read as CSV directly.

- Original NOAA columns: `Date Time`, ` Water Level`, ` Sigma`, ` I`, ` L ` (with stray spaces). Converted to `battery_hourly_2024.csv` using the `numbers-parser` package.

## Notes
- **Units differ between files:** the observations are in metres and the harmonic table is in feet. Use `amplitude_m` when comparing them.
- Treat both files as raw source data and do not overwrite them. Put derived outputs in new files.
