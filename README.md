# What would happen to Earth's tides if the Moon were made of cheese?

**Atharv Mehendale — 02-120 Programming for Scientists, Fall 2026**

[![CI](https://github.com/amehendale007/PfS-project/actions/workflows/python-package-conda.yml/badge.svg?branch=main)](https://github.com/amehendale007/PfS-project/actions/workflows/python-package-conda.yml)

An interactive equilibrium-tide simulator. It computes the tide raised on Earth by the
Moon and the Sun, lets you rebuild the Moon out of any material you like, and shows what
that does to the tides at The Battery, New York. The real-Moon case is checked against
four known results and against a year of NOAA water-level data before anything is
changed.

![Rock Moon against a cheese Moon](figures/tide_cheese.gif)

- **Video demo** — not recorded yet (due Tuesday, December 1)
- **Live web app** — <https://pfs-project-4flf6ku9whjljgmn59vn2y.streamlit.app/>
- **More animations** — [ANIMATIONS.md](ANIMATIONS.md)
- **Original proposal** — [proposal.md](proposal.md)
- **Plan for the rest** — [plan_of_work.md](plan_of_work.md)

## The question

Tides depend on the Moon's *mass*, not on what it is made of. Cheese is about
1.10 g/cm³ against rock's 3.34, so a Moon of the same size made of cheese would have
roughly a third of the real Moon's mass. The question is what that weaker pull does to
the balance between the lunar and the solar tide: the dominant tidal period, the strength
of spring and neap tides, and the tidal range over a year.

## The answer so far

A cheese Moon pulls weakly enough that **the Sun takes over**.

The lunar-to-solar tidal force ratio falls from 2.17 to 0.72, which crosses 1 — the Sun
becomes the stronger tide-raiser. The consequence is a change in the *rhythm* of the
tides, not just their size: the dominant period at The Battery flips from the lunar
12.42 h to the solar 12.00 h, and the tidal range drops to 54% of today's.

| Moon | density (g/cm³) | mass vs real | lunar/solar force | tide range (m) | dominant period |
|---|---|---|---|---|---|
| iron | 7.87 | 2.36 | 5.12 | 0.864 | 12.42 h |
| **rock (the real Moon)** | **3.34** | **1.00** | **2.17** | **0.448** | **12.42 h** |
| **cheese** | **1.10** | **0.33** | **0.72** | **0.242** | **12.00 h** |
| ice | 0.92 | 0.28 | 0.60 | 0.226 | 12.00 h |
| no mass at all | 0.00 | 0.00 | 0.00 | 0.141 | 12.00 h |

The M2 constituent itself keeps its 12.42 h period no matter what the Moon is made of,
because that period is set by how fast the Earth turns under the Moon rather than by how
hard the Moon pulls. What changes is which constituent is the largest one. The spring-neap
cycle also barely moves, from 14.77 days to 14.83, because a lighter Moon takes only
slightly longer to complete an orbit.

## How I know it's right

The proposal named four checks, and the model has to pass all of them with the real Moon
before the Moon is allowed to change. `main.py` prints them on every run.

| Check | Target | Model | Where it comes from |
|---|---|---|---|
| Lunar/solar tidal force ratio | 2.2 | **2.17** | Published value |
| Dominant tidal period | 12.42 h | **12.42 h** | The M2 tide |
| Spring-neap cycle | 14.77 d | **14.77 d** | Half a synodic month |
| Moon mass set to zero | 12.00 h | **12.00 h** | Solvable by hand: only the solar tide is left |

The last one is the hand-solvable special case. With no lunar mass the only tide left is
solar, so a point on Earth must pass under the two solar bulges once every half solar
day, which is exactly 12.00 h. The model returns 12.000 h.

`objects.py` computes the first three analytically, from the orbital periods and the
inverse-cube distance law, while `main.py` measures them from the simulated time series
with an FFT. The two agree, which means the time series really does contain the periods
the theory says it should.

### Against the NOAA data

Comparing one year of observed hourly water levels at The Battery with the model:

| Quantity | NOAA published | Fit to the 2024 data | This model |
|---|---|---|---|
| Dominant period | — | 12.42 h | 12.42 h |
| M2 amplitude | 0.671 m | 0.647 m | 0.154 m |
| S2 amplitude | 0.128 m | 0.127 m | 0.071 m |
| M2/S2 ratio | 5.24 | 5.09 | 2.17 |

The periods match exactly and my harmonic fit reproduces NOAA's published amplitudes to
within 4%, which says the data handling is sound. The amplitudes from the model are about
four times too small, and that gap is real physics rather than a bug: equilibrium theory
describes the shape the ocean would take if it could respond instantly and there were no
continents. Real tides at The Battery are amplified because New York Harbour and the
shelf behind it resonate near the semidiurnal period, and resonance favours M2 over S2,
which is why the observed M2/S2 ratio is 5.24 against the model's 2.17. Adding a simple
basin model is the next direction named in the proposal.

## How to run it

Needs Python 3 with `numpy`, `matplotlib` and `pillow` (for writing GIFs), plus `pytest` for
the tests and `streamlit` (1.52 or newer) for the app. Install them with pip or with conda:

```sh
pip install -r requirements.txt
# or
conda env create -f conda/environment.yml && conda activate pfs-tides
```

Then, from the repository root:

```sh
python3 main.py              # run the checks, compare all materials, save figures/tides.png
python3 main.py iron         # same, with iron as the material shown against the real Moon

python3 animate.py           # animate rock vs cheese, 15 days -> figures/tide_cheese.gif
python3 animate.py iron --days 8
python3 animate.py cheese --show    # play it live instead of saving to a file

streamlit run app.py         # open the simulator in a browser (so far, the four controls, the readout strip, the comparison view and the tide over time)
```

`animate.py` also takes `--step` (hours per frame), `--fps`, `--dpi`, `--out` and
`--frame N` for a single still. Materials are `cheese`, `ice`, `iron` and `none`.

To use the model directly:

```python
import numpy as np
from objects import TideSystem, THE_BATTERY

cheese = TideSystem.with_moon("cheese")      # or any density: TideSystem.with_moon(2.0)
t = np.arange(30 * 24, dtype=float)          # hours
height = cheese.tide_at(THE_BATTERY, t)      # metres

print(cheese.force_ratio, cheese.spring_neap_days)
print(TideSystem.with_moon("rock").validate())
```

## What's in the repository

| File | What it is |
|---|---|
| `objects.py` | The model. Every object the simulator needs, and no printing or plotting. |
| `analysis.py` | Measurements on a tide series: dominant period, spring and neap ranges, constituent fits, and the app's readouts. |
| `main.py` | Runs the four checks, compares the materials, compares against the NOAA data. |
| `animate.py` | Draws the animations. |
| `ANIMATIONS.md` | The rendered animations, with a legend for how to read them. |
| `proposal.md` | The original one-page proposal. |
| `plan_of_work.md` | The detailed plan for finishing: gaps, schedule, risks. |
| `battery_hourly_2024.csv` | Cleaned NOAA hourly water levels, 2024 (metres). |
| `battery_harcon.csv` | Cleaned NOAA harmonic constituents (both feet and metres). |
| `battery_harcon.json`, `*.numbers` | The raw downloads, kept untouched as sources. |
| `figures/` | Generated plots and animations. |
| `journal/` | Claude Code session logs, collected automatically. |

Inside `objects.py`:

- `Material` and `MATERIALS` — rock, cheese, ice, iron and a massless Moon, with densities.
- `Body` → `Orbiter` → `Moon` / `Sun`, and `Earth`. A `Moon` is built from a density, keeps
  the real Moon's radius, and gets a Kepler-corrected orbital period.
- `Ocean` — the tide surface itself: the height all the way round a circle of latitude,
  the height at one site, and the lunar and solar parts separately.
- `TideSystem` — an Earth, a Moon and a Sun together, with `tide_at`, `force_ratio`,
  `m2_period`, `spring_neap_days` and `validate()`.
- `Observations` and `HarmonicTable` — loaders for the two NOAA files.

## The model, and what it assumes

The tide height from one body is the equilibrium tide,

    h = (3/2) · (M / M_earth) · (R_earth⁴ / d³) · (cos²ψ − 1/3)

where ψ is the angle between the point on Earth and the direction of the body, and the
lunar and solar contributions add. Changing the Moon's material changes `M` through its
density, at fixed radius, which also changes the orbital period slightly through Kepler's
third law.

The simplifications, all of which are worth knowing when reading the output:

- The ocean responds instantly and covers the whole Earth. No continents, no friction, no
  resonance — this is why the modelled amplitudes are about four times too small.
- The Moon and the Sun are treated as moving in Earth's equatorial plane, so the daily
  inequality between successive high tides (the K1 and O1 tides) does not appear.
- Circular orbits, so there is no N2 tide from the Moon's changing distance.
- The datum and time zone of the NOAA observations are not recorded in the download and
  are assumed to be MSL and GMT, NOAA's defaults. This affects phases, not amplitudes, so
  the amplitude comparisons above stand either way.

## Where this is going

1. A basin model, so that a solar-dominated tide can be run through a resonance and
   compared with the real coastline rather than an idealised ocean.
2. Whether a cheese Moon could survive its own gravity at all. `Body.central_pressure`
   already gives 0.51 GPa at the centre of a cheese Moon against 4.71 GPa for rock, which
   is the start of that question.

## Data

NOAA CO-OPS station **8518750, The Battery, New York, NY**.

- Verified hourly water levels for 2024: 8,784 rows, no gaps, 4 rows flagged inferred.
- The station's 37 published harmonic constituents, from
  `https://api.tidesandcurrents.noaa.gov/mdapi/prod/webapi/stations/8518750/harcon.json`.

Both were downloaded and committed before the proposal. The observations are in metres and
the harmonic table is published in feet; `battery_harcon.csv` carries both.

## Course deliverables

| Date | What | Status |
|---|---|---|
| Oct 7 | Proposal | Submitted — [proposal.md](proposal.md) |
| Oct 30 | Journal checkpoint 1, repo link due on Canvas | Journal in `journal/` |
| Nov 4–13 | TA check-in | — |
| Nov 10 | Journal checkpoint 2 | — |
| Nov 20 | First version of the app live on the web | Done — [live on Streamlit Community Cloud](https://pfs-project-4flf6ku9whjljgmn59vn2y.streamlit.app/) |
| Dec 1 | Demo day; final app, code and video due | Not started |
| Dec 3 | Project assessment, in class | — |

## Plan of work

The full plan for the remaining four weeks — what is still missing against the proposal, the
order it gets built in, the resonance model worked out, the risk register and the definition
of done — is in **[plan_of_work.md](plan_of_work.md)**. The shape of it:

| Week | Dates | Focus | Hours | Gate |
|---|---|---|---|---|
| 1 | Oct 30 – Nov 6 | Foundation: tests, CI, refactor | ~8 | CI green; `main.py` has no physics |
| 2 | Nov 6 – Nov 13 | Build the interactive app | ~12 | Every control works locally |
| 3 | Nov 13 – Nov 20 | Deploy; the basin resonance model | ~10 | **URL live (course deadline)** |
| 4 | Nov 20 – Nov 27 | Survivability, polish, write-up | ~8 | `v1.0` tagged |
| 5 | Nov 27 – Dec 1 | The demo | ~5 | **Video recorded (course deadline)** |

About 43 hours over 33 days. The four validation checks already pass and the science core is
done, so what is left is the interactive half of the proposal, the engineering around it, and
the presentation. The critical path, if only five things get done: **tests and green CI →
refactor `main.py` → build the app → deploy → record the video.**
