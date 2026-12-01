**Live app:** <https://pfs-project-4flf6ku9whjljgmn59vn2y.streamlit.app/>

# What would happen to Earth's tides if the Moon were made of cheese?

**Atharv Mehendale — 02-120 Programming for Scientists, Fall 2026**

[![Tests](https://github.com/amehendale007/PfS-project/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/amehendale007/PfS-project/actions/workflows/tests.yml)

I built an interactive equilibrium-tide simulator. It computes the tide that the Moon and
the Sun raise on Earth, lets you rebuild the Moon out of any material you like, and shows
what that does to the tides at The Battery, New York. Before the Moon was allowed to
change, the real-Moon model had to pass four known results and stand up against a year of
NOAA water-level data.

![Rock Moon against a cheese Moon](docs/figures/tide_cheese.gif)

- **Video demo** — <https://youtu.be/P1VI8lhgzXo>
- **Live web app** — <https://pfs-project-4flf6ku9whjljgmn59vn2y.streamlit.app/>
- **More animations** — [docs/ANIMATIONS.md](docs/ANIMATIONS.md)
- **Original proposal** — [docs/proposal.md](docs/proposal.md)
- **How it was built** — [JOURNAL.md](JOURNAL.md), the [original plan](plan_of_work.md) and the
  [updated plan](updated_plan_of_work.md) ([more below](#how-it-was-built))

## The question

Tides depend on the Moon's *mass*, not on what it is made of. Cheese is about
1.10 g/cm³ against rock's 3.34, so a Moon of the same size made of cheese would have
about a third of the real Moon's mass. I wanted to know what that weaker pull would do to
the balance between the lunar and the solar tide: the dominant tidal period, the strength
of spring and neap tides, and the tidal range over a year.

## The answer

- **In equilibrium theory, the Sun took over.** A cheese Moon pulled less hard than the Sun
  (a lunar-to-solar force ratio of 0.72), and the dominant period at The Battery flipped from
  the Moon's 12.42 h to the Sun's 12.00 h.
- **At the real coast, the Moon most likely still won.** New York Harbour boosts the Moon's
  rhythm more than the Sun's. Scaled from NOAA's measured tides, a cheese Moon's tide at
  The Battery (0.22 m) still beat the Sun's (0.13 m), so high water would keep the Moon's
  time, although the spring range would fall to 44% of today's.
- **It would hold itself up.** Its centre would be squeezed about 7,300 times past what
  cheese can take, but the real Moon's is squeezed 18 times past what rock can take: bodies
  this size are held up by pressure, not strength. And the 0.51 GPa at its centre is about
  the pressure food factories already put cheese through.

### In equilibrium theory

The lunar-to-solar tidal force ratio fell from 2.17 to 0.72, below 1, so the Sun became the
stronger tide-raiser. That changed the *rhythm* of the tides, not just their size: the
dominant period at The Battery flipped from the lunar 12.42 h to the solar 12.00 h, and the
tidal range dropped to 54% of today's.

| Moon | density (g/cm³) | mass vs real | lunar/solar force | tide range (m) | dominant period |
|---|---|---|---|---|---|
| iron | 7.87 | 2.36 | 5.12 | 0.863 | 12.42 h |
| **rock (the real Moon)** | **3.34** | **1.00** | **2.17** | **0.448** | **12.42 h** |
| **cheese** | **1.10** | **0.33** | **0.72** | **0.242** | **12.00 h** |
| ice | 0.92 | 0.28 | 0.60 | 0.226 | 12.00 h |
| no mass at all | 0.00 | 0.00 | 0.00 | 0.141 | 12.00 h |

**Why 1.10 g/cm³.** The cheese density was my choice for the thought experiment, not a
measurement, but it is a realistic one. Cheese is mostly water, milk fat and milk protein.
Fat is lighter than water and protein is heavier, so cheese ends up close to water's
1.00 g/cm³, and a little above it in a firm cheese with plenty of protein. 1.10 stands for a
hard cheese, the kind that holds its shape. A real cheese Moon would also be squeezed denser
towards its centre, which the model leaves out
([What the model does not do](#what-the-model-does-not-do)). The exact number turned out to
matter less than it looks. Any density from 0.64 to 1.54 g/cm³, ice's 0.92 included, gave
the same two headline answers: the Sun took over the equilibrium tide, and on the measured
tides the Moon kept the time of high water at The Battery
([At the real coast](#at-the-real-coast)). Only the fitted resonance cared about the exact
value, because the density below which the Sun wins in that model, 1.12 g/cm³, fell almost
exactly on cheese and made a cheese Moon a near tie there.

M2 itself kept its 12.42 h period whatever the Moon was made of, because that period is set
by how fast the Earth turns under the Moon, not by how hard the Moon pulls. What changed was
which tide was the largest. The spring-neap cycle barely moved either, from 14.77 days to
14.83, because a lighter Moon takes only slightly longer to go round.

### At the real coast

Everything above is the equilibrium tide: an ocean covering the whole Earth that rises the
instant it is pulled. The real tide at The Battery is about four times bigger, and the
harbour amplifies the Moon's 12.42 h tide more than the Sun's 12.00 h one
([The harbour's resonance](#the-harbours-resonance) shows how I measured and fitted this).
I ran each Moon through the coast three ways, from the most idealised to the most
empirical. The table gives each Moon's spring range at The Battery as a share of today's,
and which body raised the bigger tide:

| Moon | Equilibrium tide | Fitted resonance | Scaled from NOAA's measured tides |
|---|---|---|---|
| iron | 193% · Moon | 202% · Moon | 214% · Moon |
| **rock (today)** | **0.45 m · Moon** | **1.96 m · Moon** | **1.60 m · Moon** |
| **cheese** | **54% · Sun** | **50% · Sun** | **44% · Moon** |
| ice | 50% · Sun | 46% · Sun | 39% · Moon |
| no mass at all | 32% · Sun | 25% · Sun | 16% · Sun |
| *the Sun wins below* | *1.54 g/cm³* | *1.12 g/cm³* | *0.64 g/cm³* |

The "measured" column needed no model of the harbour at all. A coast answers each frequency
in proportion to how hard it is pushed (the "response method" of Munk and Cartwright), so a
cheese Moon's M2 at The Battery was NOAA's 0.671 m times the cheese Moon's mass (0.33 of the
real Moon's), 0.221 m, while S2 stayed at NOAA's 0.128 m.

Two things followed.

- **The range shrank further at the coast**, as the plan had predicted: 54% of today's in
  equilibrium theory, 50% with the resonance and 44% on the measured tides. A cheese Moon's
  tide is more the Sun's, and the coast amplifies the Sun's tide least.
- **But the Sun had a harder time taking over.** The density below which the Sun's tide is
  the bigger one fell from 1.54 g/cm³ to 1.12 with the fitted resonance, which made a
  cheese Moon (1.10) a dead heat: 0.24 m against the Sun's 0.25 m, with neap tides all but
  gone. On the measured tides it fell to 0.64 g/cm³, so a cheese Moon still won at
  The Battery, 0.22 m against 0.13 m, and high water kept the Moon's 12.42 h rhythm.

The fitted resonance overestimates S2 ([The harbour's resonance](#the-harbours-resonance)),
so the measured column is the one to believe about which body wins. A cheese Moon would
hand the equilibrium tide to the Sun, but in New York Harbour it would most likely still set
the time of high water.

## How I know it's right

The proposal named four checks, and the model had to pass all of them with the real Moon
before the Moon was allowed to change. It passed them, and `code/main.py` still prints them
on every run.

| Check | Target | Model | Where it comes from |
|---|---|---|---|
| Lunar/solar tidal force ratio | 2.2 | **2.17** | Published value ("What Causes Tides?") |
| Dominant tidal period | 12.42 h | **12.42 h** | The M2 tide |
| Spring-neap cycle | 14.77 d | **14.77 d** | Two spring tides a month ("Tidal Variations"), so half a synodic month of 29.53 d (Williams, "Moon Fact Sheet") |
| Moon mass set to zero | 12.00 h | **12.00 h** | Solvable by hand: only the solar tide is left |

The last one was the hand-solvable special case. With no lunar mass the only tide left is
solar, so a point on Earth passes under the two solar bulges once every half solar day,
exactly 12.00 h. The model returned 12.000 h.

`objects.py` computes all four analytically, from the orbital periods and the inverse-cube
distance law. `main.py` then checked two of them against the simulated time series itself.
An FFT of a year of modelled tide found its strongest cycle at 12.42 h, or at 12.00 h for
the massless Moon, and a least-squares fit of M2 and S2 to the same series gave amplitudes
in the ratio 2.17, the force ratio. So the time series really did contain what the theory
said it should. The spring-neap cycle was checked analytically only. In all, 149 automated
tests check these results, and the rest of the project, on every push.

### Against the NOAA data

I compared one year of observed hourly water levels at The Battery with the model:

| Quantity | NOAA published | Fit to the 2024 data | This model | Model + fitted resonance |
|---|---|---|---|---|
| Dominant period | — | 12.42 h | 12.42 h | 12.42 h |
| M2 amplitude | 0.671 m (0.647 m in 2024) | 0.647 m | 0.154 m | 0.735 m |
| S2 amplitude | 0.128 m | 0.127 m | 0.071 m | 0.247 m |
| M2/S2 ratio | 5.24 | 5.08 | 2.17 | 2.97 |
| M2 phase at 00:00 UTC, 1 Jan 2024 | 130.3° (G = 18.2°) | 130.5° | 259.9° | 48.2° |
| M2 high water, after the Moon crosses the meridian | 7.95 h | 7.96 h | 0.00 h | 5.12 h |

The periods matched exactly, and my harmonic fit reproduced NOAA's published amplitudes to
within 1%, which showed that the data handling was sound. That needed one correction for the
year. NOAA's 0.671 m is M2's long-run height, but the tilt of the Moon's orbit swings round
over 18.6 years, and 2024 was close to a major lunar standstill, when the orbit sits
furthest from the equator and M2 is weakest. M2 was 3.6% below its long-run height that year
(Schureman's node factor, f = 0.964), so NOAA's own figure for 2024 was 0.647 m, which is
what the fit found.

The model's amplitudes came out about four times too small, and that gap is real physics
rather than a bug. Equilibrium theory describes the shape the ocean would take if it could
respond instantly and there were no continents. Real tides at The Battery are amplified
because New York Harbour and the shelf behind it resonate near the semidiurnal period. I
expected that resonance to favour M2 over S2, and so to explain why the observed M2/S2 ratio
was 5.24 against the model's 2.17.

The last column put that to the test. With the harbour's resonance fitted, the model's M2
came within 10% of NOAA's, and that 10% comes from the model keeping the Moon on the
equator ([What the model does not do](#what-the-model-does-not-do)). But the M2/S2 ratio
only moved from 2.17 to 2.97, about a quarter of the way to 5.24. The rest of the gap was
S2, which the resonance overestimated, for reasons that point to the radiational tide rather
than the basin ([The harbour's resonance](#the-harbours-resonance)).

### When high water comes

**The datum and the time zone.** The download hadn't recorded either. All 8,784 rows turned
out to be identical to NOAA's own API download on mean sea level (MSL, the 1983–2001
average) in GMT ("Datums"; "Tide Predictions"). On NAVD88 or mean tide level every row was
off by 0.063 m or 0.030 m, and in local time the rows didn't line up at all. The 2024 mean
sat 0.20 m above that MSL, a figure that includes the sea-level rise since 1983–2001.

**M2's phase.** NOAA publishes M2's phase as G = 18.2°, measured from the equilibrium tide
at Greenwich and averaged over many years. To compare it with a fit to 2024, I carried it to
00:00 UTC on 1 January 2024, using where the Moon and the Sun were on average that night
(their mean longitudes, from Meeus) and the same 18.6-year correction as the amplitude
(Schureman). That gave 130.3°. A fit to the data gave 130.5°, and a fit to NOAA's own
predicted tide for 2024 gave 130.2°. One hour of time-zone error would have moved these by
29°, so the times are GMT. S2 gave a check that needs no astronomy, because its argument is
zero at every midnight UTC: the fit found 44.1° against NOAA's 42.9°.
(`HarmonicTable.expected_fit` does the conversion, and `analysis.m2_phases` makes the
comparison.)

**The model on the same dates.** `TideSystem.on(date)` starts the model's Moon and Sun
where the mean Moon and Sun were, so I could line its tide up with the data hour by hour.
In equilibrium theory, high water comes as the Moon crosses the meridian (overhead, or
underfoot). At The Battery, M2's high water came **7.95 hours later**. NOAA's datum sheet
agreed: its Greenwich high-water interval of 0.84 h puts high water 8.15 h after the Moon
crosses The Battery, for all the tides together rather than M2 alone. The fitted resonance
supplied 5.12 h of that delay, about two thirds, and it can't supply more. A damped
oscillator always lags its push by less than half a cycle, 6.21 h at M2, so no fit of a
single basin could reach 7.95 h. The rest has to come from the ocean outside the harbour.
The tide at The Battery arrives from the open Atlantic as a wave, rather than being raised
where it stands by the Moon overhead, and that travel time is the "age of the tide"
([What the model does not do](#what-the-model-does-not-do)).

## The harbour's resonance

![How much New York Harbour amplifies each semidiurnal tide](docs/figures/resonance.png)

Dividing each tide NOAA measures at The Battery by the height equilibrium theory gives it
there gives that tide's *admittance*, how many times the coast amplifies it (Munk and
Cartwright). If a resonance were responsible, admittance would have to change smoothly with
frequency, and it did: from about 6 for the slower lunar tides to 2 for S2. The equilibrium
heights came from the tables of the tide-generating potential (Cartwright and Edden), kept
in `data/cartwright_edden_1973_semidiurnal.csv`, times cos² 40.7°:

| Tide | Speed (°/h) | NOAA (m) | Equilibrium (m) | Admittance | Resonance predicts | Error |
|---|---|---|---|---|---|---|
| 2N2 | 27.895 | 0.0219 | 0.0036 | 6.16 | 7.16 | +16% |
| MU2 | 27.968 | 0.0229 | 0.0043 | 5.34 | 6.96 | +30% |
| **N2** | 28.440 | 0.1561 | 0.0269 | **5.81** | 5.81 | fitted |
| NU2 | 28.513 | 0.0259 | 0.0051 | 5.08 | 5.66 | +11% |
| **M2** | 28.984 | 0.6709 | 0.1403 | **4.78** | 4.78 | fitted |
| L2 | 29.528 | 0.0229 | 0.0040 | 5.78 | 4.01 | −30% |
| T2 | 29.959 | 0.0119 | 0.0038 | 3.12 | 3.54 | +14% |
| S2 | 30.000 | 0.1280 | 0.0653 | 1.96 | 3.50 | **+79%** |
| K2 | 30.082 | 0.0360 | 0.0178 | 2.03 | 3.42 | **+69%** |

**The model** (`Basin` in `code/objects.py`) is a damped, driven harmonic oscillator for the
harbour and the shelf in front of it,

    gain(ω) = 1 / √( (1 − (ω/ω₀)²)² + (ω / (Q·ω₀))² )

with two free parameters, the resonant frequency ω₀ and the quality factor Q. I fitted it to
the two biggest lunar tides, M2 and N2, and the fit is exact: with two points the equations
reduce to a closed form (`Basin.through`), so no optimiser was involved. The result was a
resonance at **13.48 h** (26.71 °/h) with **Q = 9.86**. The other seven tides were held out
as the test.

**The test passed for the Moon's tides and failed for the Sun's.** The four held-out lunar
tides came within about 30%, and T2 within 14%, but S2 came out 79% too big and K2 69%. The
data itself pointed to the reason. T2 and S2 are one cycle a *year* apart, yet NOAA's S2 is
amplified 2.0 times and T2 3.1 times. Wherever a single resonance sat, it would need a Q of
about 350 to split them that far, and it would then amplify both of them more than a
hundred times rather than two or three (the fitted one has Q = 9.9). So a basin can't be the
reason. Something acting at exactly two cycles per solar day holds S2 down, and the
likeliest cause is the **radiational tide**, the part of S2 raised by the daily heating of
the air and sea rather than by gravity (Munk and Cartwright; Zetler). That is why I fitted
M2 and N2 (purely lunar, purely gravitational), and why the "measured" column in
[At the real coast](#at-the-real-coast), which keeps NOAA's real S2, is the one to believe
about which body wins.

The fair claim is that one resonance explains most of how the lunar tides' amplification
changes with frequency, not that this is how New York Harbour works. Its other limits are
in [What the model does not do](#what-the-model-does-not-do).

## Could a cheese Moon hold itself up?

The proposal's other question was whether a cheese Moon could survive its own gravity.
`Body.central_pressure` gives the pressure at the centre of a uniform sphere,
3GM²/8πR⁴, and `Moon.crush_ratio` divides it by the strength of the Moon's material, the
squeeze from one side that crushes a sample of it in a press:

| Moon | Pressure at the centre | Strength of the material | Pressure / strength |
|---|---|---|---|
| **rock (the real Moon)** | **4.71 GPa** | **266 MPa**, intact basalt (Schultz) | **18** |
| **cheese** | **0.51 GPa** | **70 kPa**, Cheddar, measured at 34–107 kPa (Ak and Gunasekaran) | **7,300** |
| ice | 0.36 GPa | 15 MPa, measured at 5–25 MPa (Petrovic) | 24 |
| iron | 26.1 GPa | 170 MPa, 99.8% pure iron (Obayi et al.) | 150 |
| no mass at all | 0 | — | — |

**Every one of them was squeezed past its strength, the real Moon included**, so "is the
pressure bigger than the strength?" couldn't be the test: the real Moon would have failed
it. Bodies this big aren't held up by their strength at all. A squeeze from every side at
once compresses a material rather than crushing it, so what holds a Moon up is the pressure
of the material beneath each layer. Strength decides only how well a body can hold a shape
against its own gravity, which is why moons are round and small asteroids aren't. By that
measure, a cheese Moon was the real Moon's case about 400 times over (7,300 against 18). It
wouldn't collapse, and it would be round, like the real one.

**What the pressure would do to the cheese.** 0.51 GPa is about the pressure that food
factories use on purpose. High-pressure processing squeezes packaged food at about
400–600 MPa (Balasubramaniam et al.), and cheese is one of the foods treated that way. It
kills most of the bacteria and rearranges the cheese's proteins and fats, which changes its
texture, but what comes out is still cheese (Núñez et al.). So the middle of a cheese Moon
would still be cheese: pressure-treated cheese.

## The model

The tide height from one body is the equilibrium tide,

    h = (3/2) · (M / M_earth) · (R_earth⁴ / d³) · (cos²ψ − 1/3)

where ψ is the angle between the point on Earth and the direction of the body, and the
lunar and solar contributions add. Changing the Moon's material changes `M` through its
density, at fixed radius, which also changes the orbital period slightly through Kepler's
third law.

## What the model does not do

Each of these is stated where it matters above. This is the full list in one place.

- **No continents, no friction, and an ocean that responds instantly.** That is what
  equilibrium theory means, and it is why the modelled amplitudes were about four times too
  small. [The harbour's resonance](#the-harbours-resonance) adds one coast back, for
  The Battery only.
- **The Moon and the Sun move in Earth's equatorial plane.** So there is no daily
  inequality between successive high tides (the once-daily K1 and O1 tides don't appear),
  and the model's M2 is about 10% bigger than Cartwright and Edden's. The real Moon swings
  up to about 28° either side of the equator, which moves part of its twice-daily tide into
  the once-daily tides; about cos⁴(23.4°/2) of it stays twice-daily. The "fitted resonance"
  numbers inherit this 10%. Lunar-to-solar ratios and crossover densities hardly change,
  because the model overstates the Sun's tide by almost as much (8%).
- **The orbits are circular.** So the model raises no N2, or any other tide from the Moon's
  changing distance. (The resonance fit uses NOAA's measured N2, not the model's.)
- **The Moon and the Sun move at steady rates.** `TideSystem.on(date)` places them at their
  *mean* positions. The real Moon runs several degrees ahead of or behind its mean position,
  which shifts single high tides but averages out over a year's fit, the same way NOAA's
  harmonic constants do.
- **One oscillator stands in for a whole coastline.** It overestimates S2 by 79%, most
  likely because of the radiational tide. It also supplies only about a third of the delay
  NOAA measures between the tides' peaks: it has M2 peaking 7.1° after N2 and S2 8.2° after
  M2, where NOAA measures 17.7° and 24.7°. In the same way, it supplies 5.12 h of the 7.95 h
  that M2's high water comes after the Moon crosses the meridian. That delay, the "age of
  the tide", belongs to the whole ocean's response (Garrett and Munk).
- **The "measured" column assumes the harbour answers a weaker tide in the same
  proportion.** Friction in shallow water bends that a little.
- **The strength verdict is good to an order of magnitude.** Each strength is the middle of
  a measured range, for one kind of rock, cheese, ice or iron, tested in a lab over seconds
  or minutes, though the gap between 7,300 and 18 doesn't depend on those details. The
  pressure is for a Moon of uniform density, and squeezed material gets denser, so the true
  pressure at each centre is somewhat higher. And food is pressure-treated for minutes:
  nobody has kept cheese at 0.5 GPa for billions of years.

## How to run it

Needs Python 3 with `numpy`, `matplotlib` and `pillow` (for writing GIFs), plus `pytest` for
the tests and `streamlit` (1.52 or newer) for the app. Install them with pip or with conda:

```sh
pip install -r requirements.txt
# or
conda env create -f code/conda/environment.yml && conda activate pfs-tides
```

Then, from the repository root:

```sh
python3 code/main.py         # run the checks, compare all materials, fit the harbour's
                             # resonance, save docs/figures/tides.png and resonance.png
python3 code/main.py iron    # same, with iron as the material shown against the real Moon

python3 code/animate.py      # animate rock vs cheese, 15 days -> docs/figures/tide_cheese.gif
python3 code/animate.py iron --days 8
python3 code/animate.py cheese --show    # play it live instead of saving to a file

streamlit run app.py         # open the simulator in a browser
pytest                       # run the tests (they are in code/tests/)
```

`animate.py` also takes `--step` (hours per frame), `--fps`, `--dpi`, `--out` and
`--frame N` for a single still. Materials are `cheese`, `ice`, `iron` and `none`.

To use the model directly, from inside `code/`:

```python
import numpy as np
from objects import TideSystem, THE_BATTERY

cheese = TideSystem.with_moon("cheese")      # or any density: TideSystem.with_moon(2.0)
t = np.arange(30 * 24, dtype=float)          # hours since a new Moon
height = cheese.tide_at(THE_BATTERY, t)      # metres

print(cheese.force_ratio, cheese.spring_neap_days)
print(TideSystem.with_moon("rock").validate())
```

## What's in the repository

The repository is in three folders, `code/`, `data/` and `docs/`, with a few files kept at
the top level where the tools that use them look for them.

| File | What it is |
|---|---|
| **Top level** | |
| `README.md` | This page (GitHub shows it on the repository's front page). |
| `app.py` | The Streamlit web app: the controls (with the pressure at the Moon's centre under the density slider), readout strip, comparison view (a still to scrub through time, or an animation), tide over time and the real-coast section. It stays here because Streamlit Community Cloud runs the live app from this path, and it imports the model from `code/`. |
| `requirements.txt` | Dependencies for pip, which Streamlit Community Cloud also installs from here. |
| `LICENSE` | MIT. GitHub only detects a licence at the top level. |
| `JOURNAL.md` | The readable build journal, written for checkpoint 2. |
| `plan_of_work.md` | The original plan (30 Oct): gaps, schedule, risks, definition of done. |
| `updated_plan_of_work.md` | The plan for the last two weeks (17 Nov), which rescheduled what was left to finish by 30 Nov. |
| `CLAUDE.md` | Notes on the project and its data for Claude Code sessions, which read it only from here. |
| `journal/` | Claude Code session logs, collected automatically by the course's hook in `.claude/`. |
| `.github/workflows/tests.yml` | CI: lint strictly and run the tests on Python 3.10 and 3.14 (the live app's version) on every push. |
| **`code/`** | |
| `code/objects.py` | The model. Every object the simulator needs, and no printing or plotting. |
| `code/analysis.py` | Measurements on a tide series: dominant period, spring and neap ranges, constituent fits, the app's readouts, each Moon's tide at the real coast, and M2's phase five ways. |
| `code/main.py` | Runs the four checks, compares the materials, compares against the NOAA data, fits and tests the harbour's resonance, and compares when M2's high water comes. |
| `code/animate.py` | Draws the animations and every figure the app shows. |
| `code/tests/` | The pytest suite (149 tests): the model and its validation targets, the readouts, the resonance, the timing of high water, whether a cheese Moon holds itself up, the figures and the app's animation, and the app run through Streamlit's test harness. `conftest.py` lets the tests import the modules in `code/`. |
| `code/conda/environment.yml` | A conda environment that installs `requirements.txt`. |
| **`data/`** | Every data file the code reads (the NOAA water levels, predicted tide and harmonic constituents, and the Cartwright and Edden coefficients), with `data/raw/` holding the untouched NOAA downloads, the station's datums among them. [data/README.md](data/README.md) describes each file. |
| **`docs/`** | |
| `docs/proposal.md` | The original one-page proposal. |
| `docs/ANIMATIONS.md` | The rendered animations, with a legend for how to read them. |
| `docs/video_script.md` | The script for the demo video: what to show in the app and what to say, beat by beat, then the science behind it and questions to expect. |
| `docs/figures/` | Generated plots and animations. |
| `docs/sources/` | [Works cited](docs/sources/works_cited.md) in MLA style, with what each source is used for, and [citations.md](docs/sources/citations.md): every source, tool and reference used in the project, in MLA style and Times New Roman 12. |

Inside `code/objects.py`:

- `Material` and `MATERIALS` — rock, cheese, ice, iron and a massless Moon, with densities
  and strengths.
- `Body` → `Orbiter` → `Moon` / `Sun`, and `Earth`. A `Moon` is built from a density, keeps
  the real Moon's radius, and gets a Kepler-corrected orbital period. `Body.central_pressure`
  and `Moon.crush_ratio` ask whether it could hold itself up.
- `Ocean` — the tide surface itself: the height all the way round a circle of latitude,
  the height at one site, and the lunar and solar parts separately.
- `TideSystem` — an Earth, a Moon and a Sun together, with `tide_at`, `force_ratio`,
  `m2_period`, `spring_neap_days` and `validate()`. `TideSystem.on(date)` starts the Moon
  and the Sun where the mean Moon and Sun were on that date (`mean_longitudes`).
- `Observations` and `HarmonicTable` — loaders for the NOAA files (observed or predicted
  water levels, and the harmonic constants). `HarmonicTable.admittances()` divides each
  semidiurnal tide by its equilibrium height (`equilibrium_amplitude`, from the Cartwright &
  Edden tables), and `HarmonicTable.expected_fit()` carries M2's or S2's published height
  and phase to a given year (`m2_node_factor` for the 18.6-year cycle).
- `Basin` — a harbour as one damped, driven oscillator: `gain()`, `lag()`, the exact two-point
  fit `through()`, `at_the_battery()`, and `tide_at()` for the tide on that coast.

## Data and sources

NOAA CO-OPS station **8518750, The Battery, New York, NY** ("Water Levels"; "Harmonic
Constituents"):

- Verified hourly water levels for 2024: 8,784 rows, no gaps, 4 rows flagged inferred
  (`data/battery_hourly_2024.csv`).
- The station's 37 published harmonic constituents, from
  `https://api.tidesandcurrents.noaa.gov/mdapi/prod/webapi/stations/8518750/harcon.json`
  (`data/battery_harcon.csv`).
- NOAA's predicted tide for every hour of 2024, on MSL in GMT ("Tide Predictions";
  `data/battery_predictions_2024.csv`), and the station's datums ("Datums";
  `data/raw/battery_datums.json`), both fetched on 18 November 2026 to settle the datum,
  the time zone and M2's phase.

The first two were downloaded and committed before the proposal, and the untouched
downloads are all in `data/raw/`. The observations are in metres and the harmonic table is
published in feet; `data/battery_harcon.csv` carries both. The equilibrium amplitudes for
the resonance fit came from Cartwright and Edden
(`data/cartwright_edden_1973_semidiurnal.csv`), the physical constants from NASA's fact
sheets (Williams) and CODATA ("Newtonian Constant of Gravitation"), the mean longitudes of
the Moon and the Sun from Meeus, and M2's node factor from Schureman.
[data/README.md](data/README.md) describes every data file.

**Every source is cited in MLA style in [docs/sources/works_cited.md](docs/sources/works_cited.md)**,
which the parenthetical citations in this README point to. The one number that is a choice
rather than a citation is the cheese density, 1.10 g/cm³, picked for the thought
experiment.

## How it was built

I built the project in Claude Code sessions between 30 October and 30 November 2026. Every
session's log is in `journal/`, collected automatically by the course's hook, and
[JOURNAL.md](JOURNAL.md) is the readable account of the build. The work
followed [plan_of_work.md](plan_of_work.md), written on 30 October, and, from 17 November,
[updated_plan_of_work.md](updated_plan_of_work.md), which rescheduled what was left so that
everything would be finished by 30 November. Both plans are kept as they were written.

| Date | What was done |
|---|---|
| 6–7 Oct | NOAA data downloaded; proposal submitted |
| 30 Oct | The model, `main.py` and the animation first committed; the original plan written |
| 2 Nov | The four validation checks as tests, CI, and the first app spike (week 1) |
| 6–7 Nov | The app's controls, comparison view, tide over time and readouts; `JOURNAL.md` for checkpoint 2 |
| 17 Nov | The app deployed; the harbour's resonance fitted and tested; data and sources organised; the updated plan |
| 18 Nov | Datum, time zone and M2's phase; whether a cheese Moon could hold itself up; every source in `citations.md`; the repository sorted into folders; polish; this README |
| 20 Nov | The journal checked before it was collected; why the cheese density is 1.10 g/cm³; the [video script](docs/video_script.md) |
| 29–30 Nov | The live app's link on this README's first line; the video script checked against the course's brief; the comparison view plays as an animation; the [video demo](https://youtu.be/P1VI8lhgzXo) recorded |

Two numbers in the plans were wrong, and both were caught by re-checking before relying on
them:

- The plan's first admittance table used Doodson's coefficients (Doodson) without their
  normalisation, which made every admittance about six times too small. The plan said to
  re-check them first, and the numbers in this README are the re-checked ones.
- The plan assumed cheese breaks at about 1 MPa. Measured Cheddar breaks at 34–107 kPa
  (Ak and Gunasekaran), which put a cheese Moon about 7,300 times past its strength rather
  than 500.

## Course deliverables

| Date | What | Status |
|---|---|---|
| Oct 7 | Proposal | Submitted — [docs/proposal.md](docs/proposal.md) |
| Oct 30 | Journal checkpoint 1, repo link due on Canvas | Done — logs in `journal/` |
| Nov 4–13 | TA check-in | Done |
| Nov 10 | Journal checkpoint 2 | Submitted — [JOURNAL.md](JOURNAL.md) |
| Nov 20 | First version of the app live on the web | Done on 17 Nov — [live on Streamlit Community Cloud](https://pfs-project-4flf6ku9whjljgmn59vn2y.streamlit.app/) |
| Dec 1 | Demo day: final app, code and video due | Done on 30 Nov — [video demo](https://youtu.be/P1VI8lhgzXo); app and code done |
| Dec 3 | Project assessment, in class | — |
