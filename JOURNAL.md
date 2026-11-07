# Build journal

**Atharv Mehendale — 02-120 Programming for Scientists, Fall 2026**
**Checkpoint 2, written 7 November 2026**

This is the readable version of the project's history: what I set out to do, what got built
each week, what broke, and what changed my mind along the way. The raw Claude Code session
logs are in [`journal/`](journal/), with a readable copy of each in
[`journal/readable/`](journal/readable/). There is a table of every session
[at the end](#the-raw-session-logs).

**How the work was done.** I built this with Claude Code. Most of the code was written by
Claude at my direction. I worked through [the plan of work](plan_of_work.md) one task at a
time, looked over each change, and only then said to commit and push it. The logs show every
one of those exchanges.

---

## 1. The question

My younger brother asked me, "What would happen if the moon was made of cheese?" It sounds
like a joke, but it has a real answer. Tides depend on the Moon's mass, not on what it is
made of. A Moon the same size but made of cheese (about 1.10 g/cm³ instead of 3.34 g/cm³)
would have about a third of the real Moon's mass, and so about a third of its tidal pull.

The proposal asked what that does to the balance between lunar and solar tides: the dominant
tidal period, the strength of spring and neap tides, and the tidal range. The answer turned
out to be more interesting than "the tides get smaller" (see week 1).

The data is one year (2024) of hourly water levels and NOAA's table of harmonic constituents
for The Battery, New York (station 8518750).

---

## 2. Week by week

### Before week 1 — 9 October: data and a first model

- **The data needed cleaning before anything else.** NOAA's hourly file had downloaded as an
  Apple Numbers file with a `.csv` name, so nothing could read it. It was converted to a real
  CSV: 8,784 rows (2024 is a leap year), no gaps. The harmonic table was converted from JSON
  to CSV.
- **The two files use different units.** The water levels are in metres (that was inferred
  from their size, because the file doesn't say), and the harmonic table is in feet. An
  `amplitude_m` column was added so the two can be compared. The datum and time zone of the
  observations aren't recorded either. They're assumed to be NOAA's defaults (MSL, GMT), and
  that assumption is written into the README.
- **The first model, `main.py`, passed all four checks from the proposal:** lunar/solar
  force ratio 2.17 (target 2.2), dominant period 12.42 h, spring-neap cycle 14.77 days, and
  a massless Moon giving a pure 12.00 h tide. The 4× amplitude gap showed up in the same
  session (section 3).

### Week 1 — 30 October to 6 November: foundation

**30 October: setup, the object library, and the real result.**
- Set up the course's build journal, made the folder a git repository, and pushed it to a
  private GitHub repo.
- Split the physics out into `objects.py`: `Body`, `Moon`, `Sun`, `Earth`, `Ocean` and
  `TideSystem`, with no printing or plotting, so that any front end can use it. Then
  `animate.py` used it to draw the rock and cheese Moons side by side over a full spring-neap
  cycle, and `ANIMATIONS.md` made the GIFs viewable on GitHub.
- **What changed my mind:** the first version of `ANIMATIONS.md` said the dominant period
  stays at 12.42 h for any Moon that has mass. That's wrong. It was committed and pushed,
  then caught a few minutes later while the README's results section was being written. The M2 tide always keeps its 12.42 h period, but once the
  lunar pull falls below the solar pull, the Sun's 12.00 h tide becomes the biggest one, and
  the dominant period flips. A cheese Moon (force ratio 0.72) is past that line, and the
  crossover is at **1.536 g/cm³**. So the answer to my brother's question isn't just
  "smaller tides". With a cheese Moon, **the Sun takes over the rhythm of the tides.** That
  became the headline of the README.
- Also found: with a cheese Moon, neap tides shrink almost fourfold (0.165 m → 0.044 m),
  while spring tides only halve (0.448 m → 0.242 m). At neap the two pulls work against each
  other, and a cheese Moon's pull is close to the Sun's, so they nearly cancel.
- Wrote `plan_of_work.md`: the gaps against the proposal, a five-week schedule, a risk
  register, and how I'd know each task was done. The first version I asked for came out too
  condensed, so I asked for the detailed one again. Its tasks add up to 41 hours, over the
  33 days to demo day.

**1 November: tasks 1.1–1.4.**
- Removed the duplicated physics from `main.py` so that it imports from `objects.py` (150
  lines down to 97, same output), and moved the series measurements into `analysis.py`.
- Added `requirements.txt` and `environment.yml`.
- Wrote `test_objects.py`, with the 16 tests listed in the plan. To check that the tests can
  actually catch mistakes, the physics was broken on purpose in five ways in a scratch copy:
  tide falling as 1/d² instead of 1/d³, no Kepler correction, a 24 h day instead of 23.93 h,
  latitude ignored, and cheese's density typed as 1.01. Every break made at least one test
  fail.
- **What broke:** CI had failed on every push since I added a GitHub workflow template on
  30 October. The plan said adding `environment.yml` would fix it, but it didn't. The
  template installs packages with conda, and GitHub's Linux machines no longer come with
  conda, so every run stopped at `conda: command not found`. Switching the workflow to pip
  gave the first green run (`128e111`).

**2 November: journal fixes and the Streamlit spike.**
- The journal script only picks up sessions started from the project folder. Three earlier
  sessions had been started from my home folder or from a worktree, so they were added by
  hand.
- Fixed four loose ends: added a CI badge to the README, corrected the plan where it said
  `environment.yml` alone would turn CI green, added `.Rhistory` to `.gitignore`, and
  updated the GitHub Actions versions to clear a deprecation warning.
- Task 1.5, the spike: one density slider and one number on screen in Streamlit. I chose
  Streamlit (option A in the plan) because all the physics stays in Python, in `objects.py`
  and `analysis.py`, and the app file holds only widgets and figures. The point of the spike
  was to hit any installation or version problems in week 1 rather than the week of the
  deadline.

At the end of week 1 every item in the week 1 gate was met: CI green, no physics left in
`main.py`, all tests passing, and the spike working.

### Week 2 — 6 to 13 November: building the app

- **2.1, the controls:** a material dropdown, plus sliders for density, latitude and the time
  window. The dropdown and the density slider set the same thing, so they follow one rule:
  picking a material moves the slider, and moving the slider relabels the Moon (or calls it
  "custom"). I made the latitude step 0.1° instead of the plan's 1°, so that The Battery's
  40.7°N can be set exactly.
- **2.2, the comparison view:** the real Moon and the chosen one side by side, drawn on a
  fixed scale so that a smaller bulge on screen always means a smaller tide, with a slider to
  scrub through time. **What broke:** Streamlit's test tool names images differently in
  version 1.58 (mine) and 1.65 (the version CI installs), so a test that passed on my laptop
  would have failed on CI. This was caught by also running the tests against 1.65 before
  pushing.
- **2.3, tide over time:** the tide plotted against time for both Moons, with an option to
  split the chosen Moon's tide into its lunar and solar parts. **What broke:** past about
  55° latitude a *weaker* tide sits *higher*, because of the permanent tide. The real Moon
  pulls water towards the equator, so at high latitudes the water level sits lower with a
  stronger Moon. The first version of the axis limits cut off the cheese curve at 85°N. It's
  fixed, and a test now guards it. The test was run against the old formula to confirm it
  would have caught the bug.
- **2.4, the readout strip:** six numbers (mass, force ratio, dominant period, spring and
  neap ranges, orbital period, surface gravity), each shown beside the real Moon's value.
  When the Sun takes over, the dominant-period label turns orange and a banner explains what
  that means: high water comes every 12.00 h, at roughly the same clock times each day,
  instead of every 12.42 h and about 50 minutes later each day.
  **What changed my mind:** the plan said to measure the dominant period with an FFT. Very
  close to the crossover, the FFT picks the wrong side: at 1.53 g/cm³ the Sun's tide is
  slightly bigger, but the FFT still reported 12.42 h, because neighbouring frequency bins
  leak into each other. That would have contradicted the force ratio at exactly the moment
  the app is meant to make obvious. A least-squares fit of the two tides doesn't have that
  problem, and it agrees with the force ratio at every position of the density slider.
- **TA check-in:** done this week. She was happy with the progress so far.

The suite grew from 18 tests at the end of week 1 to 94 now, and CI is green on every push.
All four controls work and all three views are live, so the only week 2 item left is this
journal.

---

## 3. The 4× amplitude surprise

When the model is compared with the NOAA data, the periods match exactly but the heights
don't:

| Quantity | NOAA published | My fit to the 2024 data | Equilibrium model |
|---|---|---|---|
| Dominant period | — | 12.42 h | 12.42 h |
| M2 amplitude | 0.671 m | 0.647 m | 0.154 m |
| S2 amplitude | 0.128 m | 0.127 m | 0.071 m |
| M2/S2 ratio | 5.24 | 5.09 | 2.17 |

The model's main tide is about four times too small. This wasn't a total surprise: on
9 October, before any code existed, Claude estimated that equilibrium theory would give an
M2 of about 0.5 ft at The Battery against NOAA's 2.2 ft. But "we expected it" isn't the same
as "it's not a bug", so here is why I'm confident it's physics.

**The obvious suspect was units.** The observations are in metres and the harmonic table is
in feet, and 1 m = 3.28 ft is uncomfortably close to a factor of 4. Three things rule it out:

1. **The data handling checks out on its own.** My own least-squares fit to the 2024
   observations gives an M2 of 0.647 m against NOAA's published 0.671 m, and S2 is 0.127 m
   against 0.128 m. Both agree within 4%, so the data is being loaded and read in the right
   units.
2. **A units bug would scale everything by the same factor, but the gap isn't uniform.** The
   observed M2 is 4.4 times the model's, while the observed S2 is only 1.8 times it. That's
   why the observed M2/S2 ratio is 5.24 against the model's 2.17. No single conversion factor
   can do that.
3. **The gap changes smoothly with frequency.** Dividing each observed constituent by its
   equilibrium value gives the *admittance*, which measures how much the real coast
   amplifies the theoretical tide. It falls from 0.897 at N2 (12.66 h) to 0.739 at M2
   (12.42 h) to 0.303 at S2 (12.00 h), a factor of three across a narrow band. That's what a
   resonance tuned somewhat longer than 12.42 h looks like: New York Harbour and the shelf
   behind it amplify tides near that period, and amplify M2 much more than S2.

So the gap is real physics. Equilibrium theory describes the shape the ocean would take if
it responded instantly and there were no continents. Real coastlines resonate, and that's
the basin-resonance direction from my proposal.

Two caveats I want to keep in view. The equilibrium coefficients used for the admittance
(Doodson's M2 0.908, S2 0.423, N2 0.174, K2 0.115) still need checking against a published
reference. And part of the observed S2 is driven by the Sun heating the atmosphere rather
than by gravity, so not all of S2's low admittance is resonance.

**Where it goes next:** task 3.2 fits a damped, driven oscillator to the admittance using
only M2 and N2, then *predicts* the other constituents and checks them against the data. If
that works, the "four times too small" line in the README becomes a result instead of an
explanation, and I can run the cheese Moon through the same resonance. A tide dominated by
the Sun's 12.00 h period, sent through a harbour tuned near the Moon's 12.42 h, should be
held back even further.

---

## 4. What I would do differently

- **Start every session from the project folder.** The journal only collects sessions that
  started there. Three of mine started in my home folder or in a worktree and had to be
  added by hand. One of those was a parallel session that drafted a second README nobody
  used.
- **Write tests from the start, not in week 1.** The wrong claim about the dominant period
  got as far as GitHub. A one-line test saying "a cheese Moon's dominant period is 12.00 h"
  would have stopped it. Since the tests went in, every bug found has gained a test that
  guards it (the high-latitude axis limits, the version difference in Streamlit, the FFT
  near-tie).
- **Check a template before adding it.** The GitHub workflow template I added on 30 October
  failed on every push for two days, for a reason that had nothing to do with my code.
- **Say exactly what I mean.** "Commit" got me a local commit that never reached GitHub,
  and "a plan of work" first got me a summary when I wanted the detail. Now "commit" means
  commit and push, and I say how much detail I want.

---

## The raw session logs

Each row links to the readable copy. The `.jsonl` file with the same name in
[`journal/`](journal/) is the full raw log.

| Date | Session | What happened |
|---|---|---|
| 9 Oct | [`7069a554`](journal/readable/7069a554-619d-4e87-bd85-5102ff7e6856.md) | Data cleaned into CSVs, proposal saved, first model; all four checks pass and the 4× gap appears |
| 11 Oct | [`74e855e6`](journal/readable/74e855e6-2532-4678-a63c-dd1fa0fcaabb.md) | A short check, started from the home folder |
| 30 Oct | [`beedc724`](journal/readable/beedc724-bee3-458d-99d1-fa9ac22f3de2.md) | Build journal and git set up (started from the home folder) |
| 30 Oct | [`6e2a9c75`](journal/readable/6e2a9c75-eeb4-4dc9-be2b-e7b339c64a21.md) | Journal setup checked, private GitHub repo created and pushed |
| 30 Oct | [`cd23ab44`](journal/readable/cd23ab44-8ffc-47e5-9450-ab67391374a3.md) | `objects.py`, `animate.py`, `ANIMATIONS.md`, README; the dominant-period correction |
| 30 Oct | [`e9975dd6`](journal/readable/e9975dd6-aaf4-4f66-bae5-bd8c17e9219d.md) | A parallel session that drafted a second README in a worktree (not used) |
| 30 Oct | [`494fad9c`](journal/readable/494fad9c-bf59-4fab-89cc-f5a56d42f6a2.md) | Plan of work, the admittance analysis, time estimate |
| 1 Nov | [`03462cd5`](journal/readable/03462cd5-5921-49e8-828f-5c07724e4915.md) | Tasks 1.1–1.4: refactor, `analysis.py`, requirements, 16 tests, CI green |
| 2 Nov | [`f482b731`](journal/readable/f482b731-5db0-4245-b4ff-26174c56def2.md) | Journal script updated, missed sessions added |
| 2 Nov | [`a4e4f4c6`](journal/readable/a4e4f4c6-a2b5-4f56-9e46-61b0384478f8.md) | Week 1 audit and fixes; the Streamlit spike (1.5) |
| 6 Nov | [`2919f6e1`](journal/readable/2919f6e1-f76d-40ff-b46b-f44d367f0014.md) | A short folder check |
| 6 Nov | [`d5c00cc8`](journal/readable/d5c00cc8-9885-4a2f-91e1-01f38409b50e.md) | 2.1 the controls, 2.2 the comparison view |
| 7 Nov | [`fac5a91c`](journal/readable/fac5a91c-2eee-4464-bd56-c4961af20326.md) | 2.3 tide over time |
| 7 Nov | [`64ff8234`](journal/readable/64ff8234-6f98-457a-9add-5863d1888216.md) | 2.4 the readout strip; this journal |
