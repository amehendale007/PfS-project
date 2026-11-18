# CLAUDE.md

Tidal analysis of NOAA station **8518750 — The Battery, New York, NY**. The code is in `code/`: `objects.py` (the model), `analysis.py`, `animate.py` and `main.py`, with tests in `code/tests/` (`conftest.py` puts `code/` on the import path). `app.py` (the Streamlit app) and `requirements.txt` stay at the top level because Streamlit Community Cloud deploys from there; `app.py` adds `code/` to `sys.path`. Readable files are in `docs/`; README.md describes it. Data lives in `data/` (cleaned CSVs, which the code reads) and `data/raw/` (the original downloads). Every source is cited in MLA style in `docs/sources/works_cited.md` (and, with every tool and reference, in `docs/sources/citations.md`).

## Project
02-120 project: an interactive equilibrium-tide simulator that asks how Earth's tides would change if the Moon were made of cheese (lower density means less lunar mass). See `docs/proposal.md` for the full proposal.

Before changing the Moon, the real-Moon model must reproduce these validation targets:
- Lunar-to-solar tidal force ratio ≈ 2.2
- Dominant period 12.42 h (M2)
- Spring-neap cycle 14.77 days
- Moon mass = 0 → only a 12.00 h solar tide
- Predictions should match the NOAA 2024 data and the published M2/S2 amplitudes in `data/battery_harcon.csv`.
- M2's phase in the 2024 data matches NOAA's published 18.2° once carried to 2024 (130.5° vs 130.3°). The equilibrium model puts high water 7.95 h too early, and the resonance accounts for 5.12 h of that.

## Files

`data/README.md` documents every data file in full. The essentials:

### `data/battery_hourly_2024.csv` (cleaned — use this)
Hourly observed water levels, 2024-01-01 00:00 to 2024-12-31 23:00: 8,784 rows, complete with no gaps.

- Columns: `datetime` (`YYYY-MM-DD HH:MM`), `water_level_m`, `sigma_m`, `flag_inferred` (0/1), `flag_limit` (0/1).
- **Units are metres, the datum is MSL (the 1983–2001 epoch), and times are GMT.** All three were confirmed in plan task 3.3: every row is identical to NOAA's API download with `datum=MSL&time_zone=gmt&units=metric`. Values range from −1.39 to +1.84 with mean +0.20. This differs from the harmonic table, which is in feet.
- 4 rows have `flag_inferred = 1`. No rows have `flag_limit` set.
- `Observations.load()` gives `start` (2024-01-01 00:00 UTC) and `times` in hours from it. `TideSystem.on(start)` puts the model's Moon and Sun on the same dates.

### `data/battery_predictions_2024.csv`
NOAA's predicted tide for the same 8,784 hours (MSL, GMT), columns `datetime`, `prediction_m`. Load it with `Observations.load(DATA / "battery_predictions_2024.csv", column="prediction_m")`. It is used to check the M2 phase astronomy. The raw download is in `data/raw/`, next to `battery_datums.json` (the station's datums).

### `data/battery_harcon.csv` (cleaned — use this)
The 37 harmonic constituents from `data/raw/battery_harcon.json`, one per row.

- Columns: `number`, `name`, `description`, `amplitude_ft`, `amplitude_m` (= ft × 0.3048), `phase_gmt_deg`, `phase_local_deg`, `speed_deg_per_hr`.
- M2 is the dominant constituent (amplitude about 2.2 ft).
- Tidal prediction: h(t) = Σ A·cos(speed·t − phase). Use `phase_gmt_deg` when t is in UTC. A full prediction also needs node factors and equilibrium arguments, which this file does not include. `HarmonicTable.expected_fit(name, start, hours)` supplies them for M2 and S2 only (M2 in 2024: f = 0.964, phase 130.3° at 00:00 UTC on 1 Jan).

### `data/cartwright_edden_1973_semidiurnal.csv`
Equilibrium amplitudes H of the nine semidiurnal tides used in the resonance fit, copied from pyTMD's `cte1973_tab.txt` (Cartwright & Edden 1973). `objects.load_cartwright_edden()` reads it.

### `data/raw/battery_harcon.json` and `data/raw/battery_hourly_2024.csv.numbers` (raw sources)
The original NOAA downloads, from `https://api.tidesandcurrents.noaa.gov/mdapi/prod/webapi/stations/8518750/harcon.json` and the station's water-level page. Despite its name, the `.numbers` file is an **Apple Numbers file** (a zip of `.iwa` protobufs), converted to the cleaned CSV with the `numbers-parser` package.

## Notes
- **Units differ between files:** the observations are in metres and the harmonic table is in feet. Use `amplitude_m` when comparing them.
- Treat everything in `data/` as source data and do not overwrite it. Put derived outputs in new files (figures go in `docs/figures/`).
- Cite any new source in `docs/sources/works_cited.md` and `docs/sources/citations.md` (MLA 9th edition).
