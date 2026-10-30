# What would happen to Earth's tides if the Moon were made of cheese?

**Atharv Mehendale — 02-120 Programming for Scientists, Fall 2026**

An interactive equilibrium-tide simulator. It computes the tide raised on Earth by the
Moon and the Sun, lets you rebuild the Moon out of any material you like, and shows what
that does to the tides at The Battery, New York. The real-Moon case is checked against
four known results and against a year of NOAA water-level data before anything is
changed.

![Rock Moon against a cheese Moon](figures/tide_cheese.gif)

- **Video demo** — not recorded yet (due Tuesday, December 1)
- **Live web app** — not deployed yet (first version due Friday, November 20)
- **More animations** — [ANIMATIONS.md](ANIMATIONS.md)
- **Original proposal** — [proposal.md](proposal.md)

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

Needs Python 3 with `numpy`, `matplotlib` and `pillow` (for writing GIFs):

```sh
pip install numpy matplotlib pillow
```

Then, from the repository root:

```sh
python3 main.py              # run the checks, compare all materials, save figures/tides.png
python3 main.py iron         # same, with iron as the material shown against the real Moon

python3 animate.py           # animate rock vs cheese, 15 days -> figures/tide_cheese.gif
python3 animate.py iron --days 8
python3 animate.py cheese --show    # play it live instead of saving to a file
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
| `main.py` | Runs the four checks, compares the materials, compares against the NOAA data. |
| `animate.py` | Draws the animations. |
| `ANIMATIONS.md` | The rendered animations, with a legend for how to read them. |
| `proposal.md` | The original one-page proposal. |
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
| Nov 20 | First version of the app live on the web | Not started |
| Dec 1 | Demo day; final app, code and video due | Not started |
| Dec 3 | Project assessment, in class | — |

## Plan of work

Written Friday October 30, 2026, with 4½ weeks left. The science core is done and all four
validation checks pass, so what remains is the *interactive* half of the proposal, plus
engineering and presentation. Everything below is paced to the two course dates that matter:
**Nov 20** for the first version live on the web, **Dec 1** for demo day.

### What is still missing

| # | Gap | Why it matters |
|---|---|---|
| 1 | **The interactive simulator** | The headline deliverable, and it does not exist |
| 2 | **Tests, and a CI that passes** | Every push has failed since the workflow was added |
| 3 | **`main.py` duplicates `objects.py`** | Two copies of the physics can drift apart |
| 4 | **Both proposal directions** | Basin resonance and cheese-Moon survivability |
| 5 | **Datum and time zone unconfirmed** | Only amplitudes have ever been compared, never phases |
| 6 | **Journal, TA check-in, video** | Course deliverables, with fixed dates |
| 7 | **Repo hygiene** | `.git` is 24 MB, mostly GIFs; no `LICENSE` |

**1 — The interactive simulator.** The proposal promises a simulator where the user can pick
a material *or set any density with a slider* and compare side by side with the real Moon.
What exists is `main.py`, which prints a table and saves a PNG, and `animate.py`, which
renders a GIF. Both are batch tools. Nothing is interactive and nothing is on the web. Three
sub-promises sit inside this one, and the model already supports all three:

- *Tide at a chosen latitude* — hard-wired to The Battery's 40.70°N in both scripts, though
  `Ocean.height()` takes a latitude argument.
- *Lunar and solar parts shown separately* — `TideSystem.parts_at()` is used in one panel of
  `main.py`, but not in the animation and not interactively.
- *How the Moon's orbit responds* — the Kepler correction is computed in `Moon.from_density`
  and printed in a table column, but never shown.

**2 — Tests and CI.** The workflow runs `conda env update --file environment.yml`, and
`environment.yml` does not exist. There is no `requirements.txt` either, and `pytest` has no
test files to collect. `TideSystem.validate()` returns the four numbers but nothing asserts
on them, so "the model must pass these before the Moon is allowed to change" is enforced by
me reading the terminal.

**3 — The stale fork.** `main.py` still carries its own `G`, `EARTH_MASS`,
`MOON_PERIOD_DAYS`, `Body`, `make_moon`, `body_tide` and `DENSITIES`, and its docstring still
says "First draft". `animate.py` imports from `objects.py` properly; `main.py` never got
migrated.

**4 — The two directions.** Basin resonance is the explanation the results section leans on
for the 4× amplitude gap, but it is an assertion rather than a result.
`Body.central_pressure` is implemented and quoted above, but nothing compares it to the
strength of cheese and it appears in no output.

**6 — Course deliverables.** `journal/` holds raw `.jsonl` session logs, not anything a human
reads. The TA check-in is not booked, the video is not recorded, and this README still
describes an unfinished app in the future tense.

### Open decision — how the app gets built

Everything after week 1 depends on this.

- **Streamlit on Streamlit Community Cloud** *(assumed by the plan below)* — keeps
  `objects.py` as the single source of truth, sliders and side-by-side panels are a few lines
  each, and deploying means pointing it at this repository. Free apps sleep after inactivity
  and take ~30 s to wake, so on demo day it needs opening five minutes early.
- **GitHub Pages with Pyodide** — the same Python in the browser, never sleeps, no account
  needed, but more setup.
- **Rewriting the physics in JavaScript** — avoid. It forks the model again, which is gap 3
  all over.

### The schedule

| Week | Dates | Focus | Hours | Done when |
|---|---|---|---|---|
| 1 | Oct 30 – Nov 6 | Foundation | ~8 | CI green, `main.py` has no physics in it |
| 2 | Nov 6 – Nov 13 | Build the app | ~12 | Every slider works locally |
| 3 | Nov 13 – Nov 20 | Deploy, and resonance | ~10 | The URL is live |
| 4 | Nov 20 – Nov 27 | Survivability, polish | ~8 | `v1.0` tagged |
| 5 | Nov 27 – Dec 1 | The demo | ~5 | Video recorded, dry-run done |

#### Week 1 — foundation (~8 h)

The goal is that by Friday the repository is honest and testable, and the app skeleton runs.

- [ ] **Kill the duplication.** Rewrite `main.py` to import from `objects.py`, deleting its
      local `Body`, `make_moon`, `body_tide` and constants. Move `dominant_period`,
      `spring_neap` and `fit_m2_s2` into `objects.py` or a new `analysis.py` — they are model,
      not presentation. The printed numbers must come out unchanged; that is the regression
      test for the refactor.
- [ ] **Add `environment.yml` and `requirements.txt`** pinning `numpy`, `matplotlib`,
      `pillow`, `pytest`, `streamlit`. This alone fixes the red CI.
- [ ] **Write `test_objects.py`** — about ten tests: the four proposal checks as assertions,
      cheese mass ≈ ⅓ rock, `force_ratio` below 1 for cheese, massless Moon giving exactly
      12.000 h, `Observations.load` returning 8,784 rows with no NaNs, and the observed data's
      FFT dominant period at 12.42 h.
- [ ] **Decide the deployment route**, and get a one-slider "hello world" running locally.

> **Done when:** CI is green, `main.py` contains no physics, one slider moves one number.

#### Week 2 — build the app (~12 h)

The heavy week, and two checkpoints land inside it.

- [ ] **Four controls:** material picker · free density slider, 0–8 g/cm³ · latitude slider,
      −90° to +90° · time window.
- [ ] **View 1** — the two-panel top-down animation from `animate.py`, rock against the chosen
      Moon, redrawn live.
- [ ] **View 2** — the time series, lunar and solar parts separable by a toggle. This is
      `parts_at()`, already written.
- [ ] **View 3** — a live readout strip: lunar/solar ratio, dominant period, spring and neap
      range, orbital period, Kepler orbit shift, all recomputed as the sliders move.
- [ ] **Share the figure code.** Refactor `animate.py`'s `build()` and `update()` so the app
      and the GIF renderer use one copy, not two — the same discipline as week 1.
- [ ] **Nov 10 — journal checkpoint 2.** Write `JOURNAL.md` as a human-readable log: the
      question, what got built each week, the 4× amplitude surprise and how I diagnosed it,
      what I would do differently. Link the raw `.jsonl` logs rather than making anyone read
      them.
- [ ] **Book the TA check-in for this week,** not week 1 — the point is to show the app
      half-working and ask about the resonance model, where the remaining risk sits.

> **Done when:** every slider works locally and the readouts update.

#### Week 3 — deploy, and the science extension (~10 h)

- [ ] **Deploy by Wednesday Nov 18,** not Friday, leaving two days of slack for dependency
      surprises on the host. Then replace the "not deployed yet" line at the top of this
      README with the live URL — it is the first thing a reader checks.
- [ ] **Build the basin resonance model.** The highest-value science left, because it turns
      the 4× gap from an excuse into a result. A damped driven oscillator for the harbour,

          gain(ω) = 1 / sqrt( (1 − (ω/ω₀)²)² + (ω / (Q·ω₀))² )

      with ω₀ at the New York Harbour and shelf semidiurnal resonance and `Q` tuned to one
      number, the observed M2 amplitude. Then *predict* S2 and check it, and check the
      modelled M2/S2 ratio moving from 2.17 toward the observed 5.24. One fitted parameter,
      two independent predictions.
- [ ] **Run the resonance on the cheese Moon** — the payoff the proposal asked for. A
      solar-dominated tide driven through a resonance tuned near the *lunar* period gets
      suppressed further still, so the cheese-Moon range may fall below the 54% quoted above.
- [ ] **Confirm the datum and time zone** from the NOAA CO-OPS metadata API, then add an M2
      *phase* comparison to the validation table.

> **Done when:** the URL is live and the results table has a resonance-corrected row.

#### Week 4 — survivability, polish, write-up (~8 h)

- [ ] **Answer whether a cheese Moon can exist.** A `survives()` or `structural_summary()` on
      `Body` comparing `central_pressure` with a yield strength for cheese, of order 1 MPa.
      The answer is a decisive no by three orders of magnitude — a good punchline for the
      demo. Put it in the app as a one-line verdict under the density slider.
- [ ] **Rewrite this README in the past tense** with the final numbers, the resonance result
      and the live URL, plus a short "limits of this model" section — the assumptions list
      above is most of the material already.
- [ ] **Polish:** consistent docstrings · `flake8 --max-line-length=127` actually passing
      rather than running at exit-zero · a `LICENSE` · GIFs re-rendered at lower dpi to stop
      the repository bloating.
- [ ] **Tag `v1.0`,** so there is a frozen state before demo week.

> **Done when:** `v1.0` is tagged and the README describes a finished app.

#### Week 5 — the demo (~5 h)

- [ ] **Script the video before recording.** Three to four minutes: the question (my brother
      asking it is the hook) → the real-Moon validation → drag the slider to cheese and watch
      the dominant period flip from 12.42 h to 12.00 h → the NOAA comparison → the cheese Moon
      crushing itself. Record from the live app, not from slides.
- [ ] **Dry-run on the demo machine,** on the venue's network, with the app already awake.
- [ ] **Rehearse the three certain questions** for the Dec 3 assessment: why the amplitudes
      are 4× too small · why the M2 period itself does not change · what the model was
      validated against. The answers are all in this README; they need to be cold.

> **Done when:** the video is recorded and the dry-run has been done on the real machine.

### Buffer and risk

About **43 hours over 33 days**, back-loaded away from Thanksgiving week. Two things could
eat the slack:

- **Deployment** — the one step that depends on someone else's infrastructure. Mitigated by
  the Nov 18 target, and by keeping a locally runnable fallback (`streamlit run app.py`) to
  demo from my laptop if the host is down on Dec 1.
- **The resonance model** — the only piece with genuine scientific uncertainty, since the
  tuning may not reproduce S2 cleanly. It sits in week 3 deliberately, after the Nov 20
  deliverable is safe. If it fails, the honest negative result (a single-resonance model
  cannot do it, and why real harbours need more) is still a legitimate finding. It must not
  be allowed to threaten the app.

If only five things get done, the critical path is **tests and green CI → refactor `main.py`
→ build the app → deploy → record the video.** Everything else is upside.
