# Plan of work

**Atharv Mehendale — 02-120 Programming for Scientists, Fall 2026**
**Written Friday 30 October 2026. 33 days to demo day.**

> **Replaced on 17 November** by [updated_plan_of_work.md](updated_plan_of_work.md), which
> carries forward everything still to do and reschedules it to finish by 30 November. This
> file is kept as the original plan.

This is the working plan for finishing the cheese-Moon tide simulator. It records what is
still missing against [the proposal](docs/proposal.md), what gets built in what order, and how I
will know each piece is done. [README.md](README.md) describes what the project *is*; this
file describes what is *left*.

The two dates everything is paced to:

| Date | Deliverable |
|---|---|
| **Friday 20 November** | First version of the app live on the web |
| **Tuesday 1 December** | Demo day — final app, code and video |

---

## 1. Where the project stands today

**Done, and working.** `python3 main.py` runs clean and prints all four validation checks
passing:

| Check | Target | Model | Status |
|---|---|---|---|
| Lunar/solar tidal force ratio | 2.2 | 2.17 | pass |
| Dominant tidal period | 12.42 h | 12.42 h | pass |
| Spring-neap cycle | 14.77 d | 14.77 d | pass |
| Moon mass = 0 → solar only | 12.00 h | 12.00 h | pass |

The physics layer in `objects.py` is in good shape: `Material`, `Body` → `Orbiter` →
`Moon`/`Sun`, `Earth`, `Ocean`, `TideSystem`, and the two NOAA loaders. It has no printing or
plotting in it, which is why `animate.py` can import it unchanged. The scientific result —
a cheese Moon drops the lunar/solar force ratio from 2.17 to 0.72, flipping the dominant
period from 12.42 h to 12.00 h — is established and reproducible.

**So the remaining work is not physics.** It is the interactive layer the proposal promised,
the engineering around it, and the presentation. That is good news for the schedule: the
risky, could-not-work part is behind me.

---

## 2. What is still missing

### Gap 1 — The interactive simulator does not exist

This is the headline deliverable and the single biggest gap. The proposal says:

> I will build an **interactive** tide simulator ... The user can choose the Moon's material
> (rock, cheese, ice, iron) **or set any density with a slider**, and compare the result side
> by side with the real Moon.

What exists instead is two batch tools: `main.py`, which prints a table and writes
`figures/tides.png`, and `animate.py`, which renders a GIF. Neither takes input while
running, and nothing is on the web.

Three sub-promises sit inside this gap. The encouraging part is that the model already
supports all three — only the interface is missing:

| Promise | Model support | What is missing |
|---|---|---|
| Tide at a **chosen latitude** | `Ocean.height()` (`objects.py:195`) takes `latitude` | Hard-wired to 40.70°N at `main.py:23` and `animate.py:67` |
| Lunar and solar parts **shown separately** | `TideSystem.parts_at()` (`objects.py:248`) | Used in one panel of `main.py`; absent from the animation |
| How the Moon's **orbit responds** | Kepler correction in `Moon.from_density` (`objects.py:134`) | Printed as a table column; never drawn |

### Gap 2 — CI is red, and there are no tests

`.github/workflows/python-package-conda.yml` runs `conda env update --file environment.yml`.
**`environment.yml` does not exist in the repository**, so the step fails and every push has
failed since the workflow was added. There is no `requirements.txt` either, and `pytest` has
no test files to collect, which is itself an error exit (code 5).

Worse, `TideSystem.validate()` (`objects.py:282`) returns the four numbers but nothing
asserts on them. The proposal's own rule —

> Before changing anything, I will run the model with the real Moon and confirm it reproduces
> these known results

— is currently enforced by me reading the terminal and deciding it looks right. That is the
thing automated tests exist to fix, and it is the easiest marks in the project to pick up.

### Gap 3 — `main.py` is a stale fork of `objects.py`

`main.py` still carries its own copies of the physics:

- its own constants: `G` (line 17), `EARTH_MASS, EARTH_RADIUS` (18), `LATITUDE` (23),
  `DENSITIES` (24);
- its own `Body` class (29), `make_moon()` (40), `SUN` (48), `body_tide()` (51).

Its docstring still opens with "First draft". `animate.py` was migrated to import from
`objects.py` and `main.py` never was. Two copies of the same physics will drift apart, and
when they do, the README's numbers and the app's numbers will disagree with nobody noticing.
In a course called Programming for Scientists this is the most visible code-quality problem
in the repository.

### Gap 4 — Both directions named in the proposal are untouched

The proposal ends by naming two follow-ups, and neither has been started:

> First, real coastlines don't follow equilibrium theory exactly, because basins resonate.
> I'd like to add a simple basin model ... Second, I want to ask whether a cheese Moon could
> survive at all, by estimating the pressure at its center from its own gravity.

**Basin resonance** is the more urgent of the two, because the README already leans on it to
explain why the modelled amplitudes come out about 4× too small. Right now that explanation
is an assertion with no model behind it. Task 3.2 in section 5 works out how to build it.

**Survivability** is nearly free: `Body.central_pressure` (`objects.py:87`) is already
implemented and the README quotes 0.51 GPa for cheese against 4.71 GPa for rock. Nothing
compares those numbers to the strength of actual cheese, and they appear in no program
output.

### Gap 5 — The datum and time zone were flagged and never confirmed

`CLAUDE.md` records the problem:

> The datum and time zone are not recorded (probably MSL and GMT, NOAA's defaults). **Confirm
> before comparing phases.**

Because this was never confirmed, every comparison with NOAA so far has been
amplitude-only. Phase is the stronger test — amplitudes can agree by luck, phases much less
so — and confirming the metadata is one API call.

### Gap 6 — Course deliverables

- `journal/` holds four raw `.jsonl` session logs. They are a record, but not one a human
  reads. **Journal checkpoint 2 is due 10 November.**
- The TA check-in window is **4–13 November** and nothing is booked.
- The video is not recorded (**due 1 December**).
- `README.md` still describes an unfinished app in the future tense: "not recorded yet",
  "not deployed yet".

### Gap 7 — Repository hygiene

`.git` is 24 MB. The weight is `figures/tide_cheese.gif` (6.9 MB), `tide_iron.gif` (3.5 MB),
`tide_none.gif` (3.0 MB) and the 1.9 MB `battery_hourly_2024.csv.numbers`. Every re-render
adds another copy to history, because binaries never delta-compress. There is also no
`LICENSE`. Neither is urgent; both are worth half an hour in week 4.

---

## 3. The decision that shapes the rest: how the app gets built

Everything from week 2 onward depends on this, so it gets made in week 1.

### Option A — Streamlit on Streamlit Community Cloud *(recommended)*

Keeps `objects.py` as the single source of truth; the app is Python importing the same model
the tests and the GIF renderer use. A slider is one line:

```python
density = st.slider("Moon density (g/cm³)", 0.0, 8.0, 1.10, 0.01)
system = TideSystem.with_moon(density)      # already supports a bare float
```

Deployment is connecting the GitHub repository and naming the entry file. `requirements.txt`
is picked up automatically.

*Cost:* free apps sleep after inactivity and take roughly 30 seconds to wake. On demo day the
app must be opened five minutes early. *Risk:* a third-party host could be down on 1
December, which is what the local fallback in section 9 is for.

### Option B — GitHub Pages with Pyodide

The same Python, compiled to WebAssembly and run in the browser. No server, nothing to sleep,
no account, and the page is served from the repository that is already being graded. The cost
is setup: packaging the model, loading `numpy` and `matplotlib` into Pyodide (slow first
load, roughly 10–20 MB of wheels), and reading the CSVs over HTTP rather than from disk.

Worth switching to if Streamlit Cloud proves unreliable, but not worth the setup time up
front.

### Option C — Rewrite the physics in JavaScript

**Rejected.** It creates a second copy of the model, which is exactly gap 3 again, and the
copy that users see would be the one with no tests behind it.

### Decision

**Go with A.** Build it so that switching to B later touches only the interface layer: all
computation stays in `objects.py` and `analysis.py`, and the app file holds nothing but
widgets and figure calls.

---

## 4. The schedule at a glance

| Week | Dates | Focus | Hours | Gate |
|---|---|---|---|---|
| 1 | Oct 30 – Nov 6 | Foundation: tests, CI, refactor | ~8 | CI green; `main.py` has no physics |
| 2 | Nov 6 – Nov 13 | Build the app | ~12 | Every control works locally |
| 3 | Nov 13 – Nov 20 | Deploy; the resonance model | ~10 | **URL live (course deadline)** |
| 4 | Nov 20 – Nov 27 | Survivability, polish, write-up | ~8 | `v1.0` tagged |
| 5 | Nov 27 – Dec 1 | The demo | ~5 | **Video recorded (course deadline)** |

**Total: about 43 hours over 33 days**, roughly 9 hours a week, deliberately light over
Thanksgiving (26–27 November).

---

## 5. Week-by-week

### Week 1 — Oct 30 to Nov 6: foundation (~8 h)

By Friday the repository should be honest about what it does, provably correct, and ready to
have an interface bolted on. Nothing here is user-visible, which is exactly why it is first:
it is the week that makes every later week cheaper.

#### 1.1 — Refactor `main.py` to use `objects.py` (2 h)

Delete from `main.py`: `G`, `EARTH_MASS`, `EARTH_RADIUS`, `MOON_RADIUS`, `MOON_DISTANCE`,
`MOON_PERIOD_DAYS`, `SUN_MASS`, `SUN_DISTANCE`, `YEAR_DAYS`, `SIDEREAL_DAY_H`, `LATITUDE`,
`DENSITIES`, `class Body`, `make_moon()`, `SUN`, `body_tide()`. Replace with:

```python
from objects import MATERIALS, THE_BATTERY, HarmonicTable, Observations, TideSystem
```

Rewrite the material loop over `MATERIALS` rather than the local `DENSITIES` dict, so the
app, the animation and the analysis all offer the same five materials from one definition.

**Verification:** `python3 main.py > after.txt` must be byte-identical to the output captured
before the refactor. Capture it first:

```sh
python3 main.py > /tmp/before.txt      # do this BEFORE touching anything
# ... refactor ...
python3 main.py > /tmp/after.txt && diff /tmp/before.txt /tmp/after.txt
```

A clean `diff` is the whole acceptance criterion. If the numbers move, the two copies had
already drifted and the difference needs explaining before going further.

#### 1.2 — Create `analysis.py` (1 h)

Three functions in `main.py` are analysis, not presentation, and the app will need all three
to draw its live readouts. Move them out:

- `dominant_period(series, dt_hours=1.0)` — FFT peak, currently `main.py:57`
- `spring_neap(series)` — max and min daily range, currently `main.py:63`
- `fit_m2_s2(t_hours, series)` — least-squares constituent fit, currently `main.py:68`

Generalise the third while moving it: `fit_constituents(t_hours, series, speeds)` taking any
list of speeds in degrees/hour and returning `{speed: (amplitude, phase)}`. Week 3 needs it
for nine constituents, not two. Keep a thin `fit_m2_s2` wrapper so nothing else changes yet.

`analysis.py` imports `numpy` only — no matplotlib, no printing. Same rule as `objects.py`.

#### 1.3 — `environment.yml` and `requirements.txt` (0.5 h)

`requirements.txt`:

```
numpy>=1.24
matplotlib>=3.7
pillow>=10.0
pytest>=7.4
streamlit>=1.30
```

`environment.yml` mirrors it for conda users, with `name: pfs-tides` and `python=3.10` to
match the CI.

> **Correction:** this step was expected to turn CI green on its own, because the missing
> file was the first thing to fail. It did not. GitHub's `ubuntu-latest` image has no
> `conda`, so the workflow then failed with `conda: command not found`. CI went green at
> `128e111`, once the workflow installed from `requirements.txt` with pip instead.

#### 1.4 — Write `test_objects.py` (3 h)

Not "some tests" — this specific list. Expected values are from the current working run, so
any that disagree means something broke.

**The four proposal checks** (these are the ones that matter):

| Test | Assertion |
|---|---|
| `test_force_ratio_matches_published` | `TideSystem.with_moon("rock").force_ratio == approx(2.2, rel=0.05)` |
| `test_m2_period` | `m2_period == approx(12.42, abs=0.01)` |
| `test_spring_neap_cycle` | `spring_neap_days == approx(14.77, abs=0.01)` |
| `test_massless_moon_gives_solar_day` | massless `s2_period == approx(12.00, abs=0.001)` |

**The physics that makes the cheese result true:**

| Test | Assertion |
|---|---|
| `test_cheese_is_one_third_of_rock` | `Moon.of("cheese").mass_fraction == approx(1.10/3.34, rel=1e-6)` |
| `test_cheese_moon_loses_to_the_sun` | cheese `force_ratio < 1 < ` rock `force_ratio` |
| `test_tide_scales_linearly_with_mass` | doubling density doubles `tide_scale` |
| `test_lighter_moon_orbits_slower` | cheese `period_days > ` rock `period_days` (Kepler) |
| `test_massless_moon_raises_no_tide` | `Moon.of("none").tide_scale == 0` |

**The data loaders:**

| Test | Assertion |
|---|---|
| `test_observations_are_complete` | 8,784 rows, no NaNs, range within −2 m to +2 m |
| `test_observed_dominant_period_is_m2` | FFT of the 2024 data gives `approx(12.42, abs=0.05)` |
| `test_harcon_m2_amplitude` | `HarmonicTable.load().amplitudes["M2"] == approx(0.671, abs=0.001)` |
| `test_harcon_has_37_constituents` | `len(amplitudes) == 37` |

**The shape of the tide:**

| Test | Assertion |
|---|---|
| `test_two_high_tides_per_day` | a 10-day series at The Battery has 19–20 maxima |
| `test_profile_closes` | `Ocean.profile()` returns first height == last height |
| `test_equator_range_exceeds_pole` | tide range at 0°N > range at 80°N |

Run with `pytest -q`. **Target: all green, under 10 seconds.** Load the 8,784-row CSV once
via a module-scoped fixture rather than per test.

#### 1.5 — Decide the route and spike it (1.5 h)

Confirm the section 3 decision, then `pip install streamlit` and get the smallest possible
thing working: one density slider, one number on screen (`force_ratio`), no plot. The point
is to find installation and version problems now, in week 1, rather than on 18 November.

> **Week 1 gate:** CI badge green · `main.py` contains no physics · `pytest -q` all green ·
> one slider moves one number locally.

---

### Week 2 — Nov 6 to Nov 13: build the app (~12 h)

The heavy week, and both mid-course checkpoints land inside it. Build `app.py` as pure
interface: widgets in, figures out, every number from `objects.py` or `analysis.py`.

#### 2.1 — The four controls (2 h)

| Control | Widget | Range | Default |
|---|---|---|---|
| Material | radio / selectbox | rock, cheese, ice, iron, none | cheese |
| Density | slider | 0.0 – 8.0 g/cm³, step 0.01 | follows the material |
| Latitude | slider | −90° to +90°, step 1° | 40.70 (The Battery) |
| Time window | slider | 1 – 60 days | 15 |

The material picker and the density slider control the same underlying quantity, so pick one
rule and stick to it: **selecting a material sets the slider; moving the slider switches the
label to a custom density.** `TideSystem.with_moon()` already accepts either a name or a bare
float, so no model change is needed.

Closing gap 1's latitude promise means `THE_BATTERY` can no longer be hard-coded in the
drawing code. Add `Site("custom", lat, -74.02)` built from the slider, and pass it through.

#### 2.2 — View 1: the comparison animation (4 h)

The two-panel top-down view from `animate.py`, real Moon on the left, chosen Moon on the
right, redrawn as the controls move. Reuse `panel()` (`animate.py:31`) and `update_panel()`
(`animate.py:64`) rather than writing new drawing code.

**Refactor first, then call.** `build()` (`animate.py:87`) currently hard-codes
`THE_BATTERY`, chooses its own time array, and bakes in the exaggeration scale. Split it:

```python
def build_figure(system_a, system_b, site, days, step):   # returns fig, update, t
```

so `animate.py`'s CLI and `app.py` both call it. If instead the app grows its own copy of the
drawing code, that is gap 3 happening a second time — this is the single most important piece
of discipline in week 2.

In the app, either animate with a frame slider (simplest, and lets the user scrub time by
hand) or a play button. A scrub slider is better for the demo: it lets me stop on a spring
tide and talk.

#### 2.3 — View 2: the time series with the parts split out (2 h)

Tide height against time for both Moons, with a checkbox: **show lunar and solar parts
separately**. This is `TideSystem.parts_at()` (`objects.py:248`), already written and
currently used in exactly one static panel.

This view is what makes the central result visible rather than merely stated: with the slider
at rock, the lunar curve dominates; dragging to cheese, the two curves cross over and the
solar one wins. That crossing *is* the project's answer.

#### 2.4 — View 3: the live readout strip (2 h)

Recomputed on every widget change, shown beside the real-Moon values so the change is legible:

| Readout | Source | Rock |
|---|---|---|
| Moon mass vs real | `moon.mass_fraction` | 1.00 |
| Lunar/solar force ratio | `TideSystem.force_ratio` | 2.17 |
| Dominant period | `analysis.dominant_period` | 12.42 h |
| Spring range / neap range | `analysis.spring_neap` | 0.448 / 0.165 m |
| Orbital period | `moon.period_days` | 27.322 d |
| Surface gravity | `Body.surface_gravity` | — |

Highlight the dominant period when it flips from 12.42 to 12.00 — that is the moment the Sun
takes over, and it should be impossible to miss. The orbital period column closes the third
sub-promise of gap 1.

#### 2.5 — Journal checkpoint 2, due Tuesday 10 November (1 h)

Write `JOURNAL.md` for a human reader:

1. The question, and where it came from (my brother).
2. Week by week: what was built, what broke, what changed my mind.
3. **The 4× amplitude surprise** — finding it, suspecting a bug, and the reasoning that
   established it was real physics instead. This is the most interesting thing that has
   happened in the project and it belongs in the journal in full.
4. What I would do differently.
5. A link to the raw `journal/*.jsonl` session logs, rather than expecting anyone to read
   them.

#### 2.6 — TA check-in, book for this week (0.5 h)

Go in week 2, not week 1. By then the app half-works, which makes the conversation concrete,
and the resonance model is still ahead — so the question worth asking ("is a single damped
oscillator defensible for a harbour, or do I need something better?") can still change what I
build.

> **Week 2 gate:** all four controls working locally · all three views live · `JOURNAL.md`
> submitted · TA seen.

---

### Week 3 — Nov 13 to Nov 20: deploy, and the science extension (~10 h)

#### 3.1 — Deploy, target Wednesday 18 November (2 h)

Two days early, deliberately. The failure modes are known and all slow: a dependency that
will not resolve on the host, a file path that worked locally and does not in the container,
or a memory limit hit while rendering.

1. Push `app.py` and `requirements.txt` to `main`.
2. Connect the repository on Streamlit Community Cloud, entry point `app.py`.
3. Check the CSVs load — they are read by relative path (`objects.py` defaults
   `"battery_hourly_2024.csv"`), which works only if the working directory is the repository
   root. **If it breaks, resolve paths relative to `__file__`** rather than the cwd. This is
   the single most likely deployment failure.
4. Check cold-start time and memory with the full 8,784-row load.
5. Cache the expensive calls (`@st.cache_data` on the data loaders).

Then **replace the "not deployed yet" line at the top of `README.md` with the live URL.** It
is the first thing a grader clicks.

#### 3.2 — The basin resonance model (5 h)

The highest-value science left, because it converts the README's 4× hand-wave into a result.
And there is already good evidence in the repository that it will work.

**The evidence.** Divide each observed constituent amplitude in `battery_harcon.csv` by its
equilibrium amplitude. That ratio is the *admittance* — how much the real coast amplifies the
theoretical tide — and if a resonance is responsible, admittance must vary smoothly with
frequency rather than being constant. Using standard Doodson equilibrium coefficients
(M2 0.908, S2 0.423, N2 0.174, K2 0.115 — **re-check these against a reference before
relying on them**):

| Constituent | Speed (°/h) | Period (h) | Observed (m) | Admittance |
|---|---|---|---|---|
| N2 | 28.440 | 12.658 | 0.1561 | **0.897** |
| M2 | 28.984 | 12.421 | 0.6709 | **0.739** |
| S2 | 30.000 | 12.000 | 0.1280 | **0.303** |
| K2 | 30.082 | 11.967 | 0.0360 | **0.313** |

> **Re-checked when 3.2 was built (17 November).** These are Doodson's coefficients without
> their normalisation, so every admittance in this table is about six times too small.
> Against the Cartwright & Edden (1973) tables, N2 is 5.81, M2 4.78, S2 1.96 and K2 2.03.
> The shape, a threefold fall from N2 to S2, holds. The README's "The harbour's resonance"
> section has the corrected table and the results.

Admittance falls by a factor of three across 1.6 °/h. The coast is **not** a flat amplifier —
it strongly prefers the lower semidiurnal frequencies, which is what a resonance at a period
somewhat longer than 12.42 h looks like. This also explains, without any new assumption, why
the observed M2/S2 ratio is 5.24 against equilibrium theory's 2.17: the resonance favours M2
over S2.

**The model.** A damped driven harmonic oscillator for the harbour-plus-shelf system:

```
gain(ω) = 1 / sqrt( (1 − (ω/ω₀)²)² + (ω / (Q·ω₀))² )
```

Two free parameters: the resonant frequency `ω₀` and the quality factor `Q`. Fit both to the
admittance curve by least squares over the well-determined constituents, then apply
`gain(ω)` to the equilibrium model's output.

**What makes this a result and not a fudge:** two parameters fitted against nine
constituents, so it is over-determined, and the predictions are checkable:

1. Fit `ω₀` and `Q` using **M2 and N2 only**.
2. **Predict** S2, K2, 2N2, MU2, NU2, L2 and T2 from that fit and compare with observation.
3. Check that the modelled M2/S2 ratio moves from 2.17 toward the observed 5.24.

**Caveats to state in the write-up, not hide:**

- **S2 is contaminated by the radiational tide.** Part of the observed S2 is driven by daily
  solar heating of the atmosphere and ocean, not by gravity, so some of S2's low admittance
  is not resonance. This is a known effect and naming it is better than having a grader name
  it first.
- The small constituents are noisy: L2 and NU2 have nodal corrections the data does not
  carry, which is why the fit uses M2 and N2 and treats the rest as a check.
- A single oscillator is a crude model of a real harbour. The honest claim is "one resonance
  explains most of the frequency dependence", not "this is how New York Harbour works".

**Then the payoff.** Run the fitted resonance on the cheese Moon. A solar-dominated tide is
driven mainly at 30.0 °/h, which is where the admittance is *lowest*, so the cheese tide
gets suppressed more than the rock tide does. **The cheese-Moon range should fall below the
54% of today's that the README currently quotes.** This is a genuine new prediction, it comes
out of a model fitted to real data, and it is exactly the direction the proposal named.

#### 3.3 — Confirm the datum and time zone, then compare phases (1 h)

Call the CO-OPS metadata API for station 8518750 and record the datum and time zone actually
used for the 2024 download. With that settled, add an **M2 phase** comparison to the
validation table: fit the phase from the 2024 data and compare with NOAA's published
`phase_gmt_deg` of 18.2° for M2. Update the caveat in `CLAUDE.md` from "probably" to
whatever the API says.

#### 3.4 — Buffer (2 h)

Held empty on purpose. If deployment fights back or the resonance fit misbehaves, this is
where it comes from instead of out of week 4.

> **Week 3 gate:** **the URL is live (course deadline, 20 November)** · the results table has
> a resonance-corrected row · the datum question is closed.

---

### Week 4 — Nov 20 to Nov 27: survivability, polish, write-up (~8 h)

#### 4.1 — Can a cheese Moon survive its own gravity? (1.5 h)

`Body.central_pressure` (`objects.py:87`) already gives 3GM²/8πR⁴. Add the comparison:

```python
STRENGTHS = {"cheese": 1e6, "ice": 5e6, "rock": 2e8, "iron": 4e8}   # Pa, order of magnitude
```

and a `Body.survives(strength)` returning the verdict plus the ratio. For cheese that is
0.51 GPa against roughly 1 MPa of yield strength — **it loses by about a factor of 500**. The
honest statement is that a cheese Moon collapses under its own weight and compacts until it
is no longer cheese, which is a far better demo line than a bare pressure number. Surface it
in the app as one line under the density slider.

Caveat worth one sentence: a uniform-sphere central pressure is an upper bound, and the yield
strength of cheese is itself an order-of-magnitude figure. The conclusion survives either
way, because the margin is three orders of magnitude.

#### 4.2 — Rewrite `README.md` in the past tense (3 h)

- Final numbers throughout, including the resonance-corrected amplitudes.
- The live URL where "not deployed yet" currently sits; the video link at "not recorded yet".
- A new section: **what the model does not do** — no continents, no friction, equatorial-plane
  orbits so no K1/O1 diurnal inequality, circular orbits so no N2, one resonance standing in
  for a whole coastline. Most of this is already in "The model, and what it assumes" and needs
  collecting rather than writing.
- Update the course-deliverables table to say Done.

#### 4.3 — Polish (2 h)

- `flake8 --max-line-length=127` passing for real. CI currently runs it at `--exit-zero`,
  which means it reports and then passes regardless; drop that flag once it is clean.
- Consistent docstrings across all five modules.
- Add a `LICENSE` (MIT).
- Re-render the GIFs at `--dpi 60` and fewer frames. `tide_cheese.gif` at 6.9 MB is most of
  the repository's weight.

#### 4.4 — Tag `v1.0` (0.5 h)

A frozen, known-good state before demo week, so that any last-minute change can be reverted
to something that definitely worked.

#### 4.5 — Thanksgiving buffer (1 h nominal)

26–27 November are deliberately empty.

> **Week 4 gate:** `v1.0` tagged · README describes a finished project · flake8 clean.

---

### Week 5 — Nov 27 to Dec 1: the demo (~5 h)

#### 5.1 — Script the video before recording it (1 h)

Three to four minutes, recorded from the live app, not from slides:

| Time | Beat |
|---|---|
| 0:00–0:20 | The question. My brother asked it; the answer turns out to be interesting because tides depend on *mass*, and cheese is light. |
| 0:20–1:00 | The real Moon first. The four checks, all passing. Nothing is allowed to change until these pass — say so out loud. |
| 1:00–1:50 | **Drag the density slider from 3.34 to 1.10.** The lunar curve shrinks under the solar one; the lunar/solar ratio crosses 1; the dominant period flips 12.42 → 12.00 h. This is the whole project in thirty seconds. |
| 1:50–2:40 | Against reality: the NOAA comparison, the 4× gap, and the resonance model that explains it. |
| 2:40–3:20 | The twist: a cheese Moon cannot exist. 0.51 GPa against ~1 MPa, a factor of 500. |
| 3:20–3:40 | Limits, and what I would do next. |

Rehearse the slider drag until it is smooth. It is the one moment the whole project is built
around.

#### 5.2 — Dry run on the real machine (1 h)

On the demo machine, on the venue's network, with the app woken up beforehand. Check the
projector's aspect ratio — the two-panel layout is wide and will be cropped on a 4:3 screen.
**Have the local fallback ready:** `streamlit run app.py` from a clone, tested offline, in
case the host is down or the network is not cooperating.

#### 5.3 — Rehearse the three certain questions (1 h)

For the 3 December assessment:

1. **"Why are your amplitudes 4× too small?"** Equilibrium theory assumes an ocean that
   responds instantly with no continents. The real coast resonates — here is the admittance
   curve, here is the fit, here is the corrected number.
2. **"Why doesn't the M2 period change when the Moon gets lighter?"** Because 12.42 h is set
   by how fast the Earth turns *under* the Moon, not by how hard the Moon pulls. What changes
   is which constituent is largest. This is the subtlest point in the project and the one most
   likely to be probed.
3. **"How do you know your model is right?"** Four analytic checks, one hand-solvable limit
   (massless Moon → exactly 12.00 h), an FFT of the simulated series that agrees with the
   analytic values, and a comparison against a year of real data.

#### 5.4 — Submit (0.5 h)

Final push, video uploaded and linked from the README, repository link confirmed on Canvas.

> **Week 5 gate:** **video recorded and submitted (course deadline, 1 December)** · dry run
> done on the actual machine.

---

## 6. Risk register

| Risk | Likelihood | Impact | Mitigation | Trigger point |
|---|---|---|---|---|
| Streamlit Cloud deployment fails | Medium | **High** — it is a dated deliverable | Deploy 18 Nov, two days early; keep a tested local fallback; Pyodide as plan B | If not live by 19 Nov, switch to the local demo and keep trying |
| Resonance fit does not reproduce S2 | Medium | Low | Report it as a negative result with the radiational-tide explanation; it is still a finding | If the fit is still poor after 3 h, write it up as-is |
| App work overruns into week 3 | Medium | Medium | Views 2 and 3 are independent; ship view 1 plus readouts if time is short | If views 1–2 are not done by 11 Nov, cut the animation to a static frame picker |
| Refactor changes the published numbers | Low | **High** — the README would be wrong | The `diff` check in 1.1 catches it immediately | Any non-empty diff stops work until it is explained |
| Illness, coursework collision | Medium | Medium | ~6 h of buffer in weeks 3–4; Thanksgiving is already empty | Cut 4.3 polish and 3.3 phase comparison first — they are the most expendable |

**The ordering principle:** the dated deliverables are the app being live (20 Nov) and the
video (1 Dec). The resonance model, the phase comparison and the polish are all *upside* and
all sit after a deadline rather than before one. If something has to give, it gives there —
never from the app.

---

## 7. Definition of done

The project is finished when the boxes below are ticked (those met so far were ticked on 17 November):

- [x] `pytest -q` passes, and the four proposal checks are among the assertions
- [x] CI is green on `main`
- [x] The physics exists in exactly one place (`objects.py`), imported by everything else
- [x] The app is live at a public URL, with material picker, density slider, latitude slider
      and time window
- [x] The app shows the lunar and solar parts separately, and the orbital response
- [x] The resonance model is fitted, checked against held-out constituents, and written up
      with its caveats
- [ ] The cheese Moon's survivability verdict is in the app and the README
- [ ] `README.md` is in the past tense, with final numbers, the live URL and the video link
- [x] `JOURNAL.md` reads as a human account of the build
- [ ] `v1.0` is tagged, and the video is recorded, uploaded and linked

**If only five things get done**, the critical path is: **tests and green CI → refactor
`main.py` → build the app → deploy → record the video.** Everything else is upside.
