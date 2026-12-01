# Build journal

**Atharv Mehendale — 02-120 Programming for Scientists, Fall 2026**
**Checkpoint 2, written 7 November 2026. Section 5 and the sessions after checkpoint 2 in the table were added on 18 November and brought up to date on 30 November.**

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

## 5. After checkpoint 2: 13 to 30 November

*Added on 18 November and brought up to date on 30 November. Sections 1–4 are kept as they
were written for checkpoint 2, so some of what they say turned out differently. This section
says how.*

### 13 November: understanding it, and a broken CI

- I asked Claude to explain everything built so far in enough detail to present it in
  class, then to quiz me on it: three rounds of ten multiple-choice questions, until I had
  it straight.
- **What broke:** I had moved the test files into a `test/` folder on GitHub's website.
  Every CI run after that failed with `ModuleNotFoundError: No module named 'analysis'`,
  because the tests could no longer find the modules they import. Moving them back made CI
  green again.

### 17 November: the app goes live, and the harbour's resonance

- **3.1, the deploy.** The app went live on Streamlit Community Cloud, a day before the
  plan's date and three days before the course deadline. The repository is private, so
  Streamlit needed access to it, and then the app itself had to be made public. **What
  broke:** the first deploy sat at "Solving environment" for more than eight minutes.
  Streamlit Cloud prefers an `environment.yml` at the top of the repository over
  `requirements.txt`, and its conda install hung. Moving `environment.yml` into its own
  folder made it install with pip instead, and the app came up.
- **3.2, the resonance, which was the follow-up to section 3.** **What changed my mind:**
  the admittances in section 3 (0.897, 0.739 and 0.303) were about six times too small. The
  Doodson coefficients the plan used were missing their normalisation, which is the caveat
  section 3 flagged. Against the Cartwright and Edden (1973) tables they are 5.81 for N2,
  4.78 for M2 and 1.96 for S2, but the shape held: a threefold fall from N2 to S2. A damped
  oscillator fitted exactly to M2 and N2 rang at 13.48 h with Q = 9.86 and predicted the
  four held-out lunar tides to within about 30%. It overshot S2 by 79%, which points to the
  radiational tide section 3 already worried about. T2 and S2 are only one cycle a year
  apart, yet S2 is amplified much less, and no harbour can split two frequencies that close.
- **The answer changed.** Section 3 guessed the harbour would hold a cheese Moon's tide back
  even further. It did shrink the range further, to 44% of today's on the measured tides,
  but it also made the Sun's job harder. In equilibrium theory the Sun wins below
  1.54 g/cm³, but on NOAA's measured tides only below 0.64 g/cm³, so at The Battery a cheese
  Moon still sets the time of high water.
- **What broke:** right after that push, the live app showed an `ImportError`, even though
  CI was green. Streamlit Cloud had run the new `app.py` with the old `analysis.py` still
  loaded. Rebooting the app fixed it. Since then, a browser stays open on the app during
  every push that changes the code, which makes it reload cleanly.
- The data went into `data/`, and every source into an MLA works cited. An independent check
  of the whole repository found real errors, which were fixed: a wrong claim about the FFT
  in the README, a 5.09 that should have been 5.08 (the same ratio as in section 3's table),
  and a crash in `animate.py --frame`. CI moved to Python 3.10 and 3.14. I decided the cheese
  density, 1.10 g/cm³, is a creative choice rather than something to cite, and that I'd
  write my own paragraph on why it's realistic.
- I wrote `updated_plan_of_work.md`: everything still left, rescheduled so that the whole
  project, video included, is finished by 30 November.

### 18 November: the science finished, and the polish

- **3.3, datum, time zone and phase.** All 8,784 rows of my data turned out to be identical
  to NOAA's own download on mean sea level in GMT, so the assumption from 9 October was
  right. Carried to 1 January 2024, NOAA's published M2 phase is 130.3°, and my fit to the
  data gives 130.5°. **What changed my mind:** the "within 4%" in section 3 wasn't
  scatter. The tilt of the Moon's orbit swings back and forth over 18.6 years, and 2024 was
  near a major lunar standstill, when M2 is at its weakest. NOAA's own figure for 2024 is
  0.647 m, exactly my fit. The model also showed *when* high water comes: 7.95 hours after
  the Moon crosses overhead. The resonance accounts for 5.12 h of that, and a single
  oscillator can never lag by more than 6.21 h, so the rest is the tide travelling in from
  the Atlantic.
- **4.1, could a cheese Moon hold itself up?** **What changed my mind, twice:** first, the
  plan's test failed the real Moon too. Its centre is squeezed 18 times past what rock can
  take, because bodies that big are held up by pressure, not strength. Second, measured
  Cheddar breaks at about 70 kPa, not the plan's 1 MPa, so a cheese Moon is squeezed about
  7,300 times past its strength. But the plan's line that "the centre stops being cheese"
  was wrong. 0.51 GPa is the pressure food factories use to pressure-treat cheese, and what
  comes out is still cheese.
- Every source, tool and reference went into one `citations.md`. The repository was sorted
  into `code/`, `data/` and `docs/`. This time the tests' imports moved with them (the
  lesson from 13 November), and `app.py` stayed at the top so the live app kept its address.
- **4.3, the polish:** CI now fails on any lint warning, the project has an MIT licence,
  and two unused functions were deleted. A second independent read-through found no bugs in
  the code, but it did find a dead link and a few claims that went further than the results.
- **4.2:** the README was rewritten in the past tense, with every caveat collected into one
  "What the model does not do" section.

### 20 November: the journal, and the cheese density

- Before the course collected the journal, I checked that every session was on GitHub. All
  19 sessions up to 18 November were there, in both the raw and the readable form, including
  the three the course's hook can't see (two started from my home folder and one in a
  worktree), which were copied in by hand earlier. The only thing missing was the end of the
  18 November session, because a session's last reply is written to its log after its last
  commit. It went in with this session.
- **4.6, the cheese density.** I'd planned to write the paragraph on why 1.10 g/cm³ myself,
  but I had Claude draft it for me to edit. It argues from what cheese is made of, and it
  points out that the exact number matters less than it looks: anything from 0.64 to
  1.54 g/cm³ gives the same two headline answers, and only the fitted resonance, whose
  crossover is 1.12, is sensitive to it.
- **5.1, the video script**, in [`docs/video_script.md`](docs/video_script.md): six beats
  in about four minutes, each with what to do in the live app and what to say. The plan
  said to drag the density slider smoothly from rock to cheese, but every change redraws
  the whole page, so the script moves it in stops instead: 1.60, where the Moon is still
  just ahead, then 1.50, where the period flips to 12.00 h. A first draft ran to
  almost 670 words, about five minutes, so it was cut to about 530.
- **Why a cheese Moon holds up, in my own words.** I wanted to be able to explain 4.1
  without notes, so I asked Claude why a cheese Moon doesn't collapse under half a
  gigapascal at its centre. **What changed my mind:** I first put it down to Newton's third
  law, but it's mostly the first. Each chunk of cheese is pulled in by gravity and pushed in
  by the layers above, and the layers below push it back out just as hard, so it doesn't
  move. The third law is how the layers pass the weight down to the centre, but its pairs of
  forces act on different objects, so they never cancel each other. The pressure isn't a
  threat to the Moon; it's what holds it up. Things get crushed when the squeeze is uneven:
  harder from one side, like cheese in a press, or harder outside than inside, like an empty
  can on the sea floor. A solid cheese Moon has neither, so it compresses a little and
  stops. Only holes, like a Swiss cheese's, would be squeezed nearly shut.

### 29 and 30 November: getting ready to record

- **The live app was slow to load**, so I asked Claude to run it on my own machine. It
  loaded in about a second and a half there, which showed the slowness wasn't in my code:
  Streamlit Community Cloud puts an app to sleep when nobody has used it for a while, and the
  next visitor waits while it starts up again. I decided to record the video from the local
  copy, at `localhost:8501`, with the live app as the fallback.
- **Checking the script against the brief.** I pasted the course's description of the final
  app and video and asked what the video needed that the script didn't have. That added
  three things: my name at the start, a sentence in beat 2 that says outright how I know the
  answer is right, and the M2 timing check (130.5° against NOAA's 130.3°) in beat 4. The
  brief also says the live app's link goes on the README's first line, so it moved above the
  title. The brief said to link the video from "your website" too. The TA told me at office
  hours that the README is enough, so the script says that now.
- **The comparison view now plays as an animation.** The README's GIFs move, but the app's
  comparison view was a still picture you scrub through by hand. A new **Play as an
  animation** switch above it plays the first 15 days at an hour a frame. It's off when the
  page opens, because each new Moon takes about 14 seconds to draw the first time. The
  method that made the README's GIFs needed about 900 MB of memory, too much for the free
  cloud server, so Claude wrote a leaner one that needs about 390 MB.
- **What went wrong:** that push broke CI. The new test passed on my Mac in just under
  3 seconds, but Streamlit's test harness gives up after 3 seconds, and the GitHub runner on
  Python 3.10 was slower. The app itself was fine. The test now allows a minute, and CI is
  green again. Before recording, I had Claude check that every session so far is on GitHub
  and in the table below.
- **A practice run, and a clearer beat 4.** After a practice recording, I asked Claude to
  explain beat 4 again, along with spring and neap tides and how the harbour can shape the
  tide while the Moon still sets its timing. What made it click was a swing. It goes highest
  when it's pushed near its own rhythm, and the harbour's rhythm is about 13½ hours, so the
  Moon's 12.42-hour tide is boosted almost five times and the Sun's 12-hour one only about
  twice. But a pushed swing moves at the rhythm of the pushes, not its own, so the harbour
  changes how big the tides are and how late they come, never how often. Beat 4 now says
  that. The script also has a new section, "The science behind it", with questions I might be
  asked in the assessment. It was cut back to about 625 spoken words to stay under five
  minutes, and every number in it was checked against the code again. One number from the
  chat changed on the way: simulating the two tides showed that high water strays from the
  Moon's schedule by up to about 24 minutes today and about 1¼ hours with a cheese Moon, a
  little more than the quick formula had given.

The test suite grew from 94 at checkpoint 2 to 149. I recorded the video on 30 November
([youtu.be/P1VI8lhgzXo](https://youtu.be/P1VI8lhgzXo)). It's linked from the README, and the
repository is tagged `v1.0`. What's left is submitting, the demo on 1 December and the
assessment on 3 December.

### What I'd add to section 4

- **Check what depends on where a file is before moving it.** The 13 November CI failure
  came from moving files without their imports. The 18 November reorganisation moved 22
  files and broke nothing, because every path was fixed in the same commit and checked in a
  fresh copy of the repository.
- **Re-check every number taken from a plan before building on it.** Both big corrections in
  this stretch, the admittance normalisation and the cheese strength, were numbers the plan
  had stated confidently.
- **Watch the live app, not just CI.** A green CI run didn't mean the live app worked.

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
| 13 Nov | [`5fa01787`](journal/readable/5fa01787-1f8b-4e11-8faa-8507020adaf4.md) | Progress check, an explanation for class and three practice quizzes; CI fixed after the tests were moved into `test/` and back |
| 17 Nov | [`6a4add48`](journal/readable/6a4add48-91cf-42cc-9c9f-7c2104226fd9.md) | 3.1 the app deployed on Streamlit Community Cloud |
| 17 Nov | [`d6b6155c`](journal/readable/d6b6155c-ad83-480c-8fac-4e543264d56a.md) | An estimate of the work left |
| 17 Nov | [`6702c3d5`](journal/readable/6702c3d5-b25a-4257-9617-ba4a42abd41f.md) | 3.2 the harbour's resonance; data and sources folders with MLA citations; an independent audit; CI on Python 3.10 and 3.14; the updated plan |
| 18 Nov | [`24a9d5fe`](journal/readable/24a9d5fe-45c8-404e-883e-cb638457c7ea.md) | 3.3 datum, time zone and M2 phase; 4.1 could a cheese Moon hold itself up; `citations.md`; the repository sorted into folders; 4.3 polish; 4.2 the README in the past tense; section 5 of this journal |
| 20 Nov | [`e85c856b`](journal/readable/e85c856b-3f99-4d07-a3d7-fd06538b8ab3.md) | Every session checked on GitHub before the journal was collected; this journal brought up to date; 4.6 why the cheese density is 1.10 g/cm³; 5.1 the video script |
| 20 Nov | [`66280334`](journal/readable/66280334-bfb1-4a45-92ce-729b2b079b6c.md) | Why a cheese Moon holds up under its own pressure: balanced forces (Newton's first law more than the third), and why an even squeeze doesn't crush |
| 29 Nov | [`fb36ae28`](journal/readable/fb36ae28-7c19-4624-ad4f-cbabbda0b36d.md) | The plan for the last steps: record, then the video link, the `v1.0` tag and the journal check |
| 29–30 Nov | [`b874c656`](journal/readable/b874c656-96ba-48e8-a444-e272cb9748a7.md) | The app run locally; the video script checked against the course's brief; the live link on the README's first line; how to record and upload; the comparison view as an animation |
| 30 Nov | [`89ec32a7`](journal/readable/89ec32a7-4bff-40ef-aa10-b802d9a5d984.md) | Every session checked before recording; the CI failure from the animation's test fixed; this journal brought up to 30 November; how to record; spring and neap tides and the harbour's resonance explained; beat 4 of the video script rewritten, with the science behind it; the video recorded and linked; `v1.0` |
