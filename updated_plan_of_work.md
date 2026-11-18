# Updated plan of work

**Atharv Mehendale — 02-120 Programming for Scientists, Fall 2026**
**Written Tuesday 17 November 2026. Hard finish: Monday 30 November.**

This replaces [the original plan](plan_of_work.md) of 30 October, which is kept as it was
written. It carries forward everything that is not done yet and reschedules it for the
pace the project has actually moved at. The course deadline is Tuesday 1 December, but
**everything, including the video, will be finished by Monday 30 November.** Sunday the 29th
is the working target and the 30th is held empty as a margin.

| Date | What | Status |
|---|---|---|
| Fri 20 Nov | First version of the app live on the web (course deadline) | **Done 17 Nov** |
| Sun 29 Nov | Everything finished and submitted (working target) | — |
| **Mon 30 Nov** | **Hard finish: 100% done** | — |
| Tue 1 Dec | Demo day: final app, code and video due (course deadline) | — |
| Thu 3 Dec | Project assessment, in class | — |

---

## 1. Where the project stands

Weeks 1 to 3 of the original plan are done, apart from task 3.3. The original schedule
had the deploy on 18 November and the resonance model by the 20th. Both were finished on
17 November.

| Original task | What it delivered | Commit |
|---|---|---|
| Week 1 (1.1–1.5) | Tests for the four validation checks, green CI, `main.py` using `objects.py`, `analysis.py`, Streamlit chosen | `2b2f012` |
| 2.1–2.4 | The app: four controls, comparison view, tide over time with lunar and solar parts, readout strip | `9822925` … `ac40f2f` |
| 2.5–2.6 | `JOURNAL.md` (checkpoint 2) and the TA check-in | `decfd39` |
| 3.1 | Deployed to Streamlit Community Cloud | `b76a953` |
| 3.2 | The basin resonance model, tested on held-out tides, and the "At the real coast" section in the app | `1be88b5` |
| (new) | `data/` and `sources/` folders with MLA works cited, and the fixes from a full audit | `2b8daec` |
| (new) | CI renamed to `tests.yml`, running on Python 3.10 and 3.14 | `8977aec` |

All 120 tests pass and lint is clean. The live app is running the latest code.

**Pace.** The build tasks have taken roughly a third to a half of their planned hours. That
pace is used below for everything built in a Claude Code session. Work that has to be done
by hand (writing your own paragraphs, recording, rehearsing) keeps close to its original
estimate, because it doesn't speed up the same way.

**What changed since the original plan:**

- **The resonance model changed the story.** The Sun takes over the equilibrium tide below
  1.54 g/cm³. At The Battery it takes over only below 1.12 g/cm³ with the fitted resonance,
  and below 0.64 g/cm³ on NOAA's measured tides. So in New York Harbour a cheese Moon still
  sets the time of high water. The video script (task 5.1) and the rehearsed answers (5.4)
  are rewritten around this.
- **The original admittance table was wrong.** It used unnormalised Doodson coefficients,
  which made every admittance about six times too small. That table has been re-checked
  against Cartwright and Edden (1973) and corrected.
- **Decisions already made:**
  - The cheese density of 1.10 g/cm³ is a creative choice. You'll write the paragraph on why
    it's realistic (task 4.6).
  - `JOURNAL.md` keeps its checkpoint-2 text as it is.
  - `Orbiter.position` and `HarmonicTable.predict` stay until the end, and get deleted then
    if nothing uses them.
  - The repository stays private (it's shared with the professor).
- **The original plan never had a "record the video" task.** It is added as 5.3.
- **Re-rendering the GIFs smaller is dropped.** Git keeps the old copies in history anyway,
  so the repository wouldn't shrink. The bulk is now `journal/` (about 41 MB, which the
  course requires).
- **The week 3 buffer (3.4) was never needed.**

---

## 2. What is left

| Task | From the original plan | Who | Original estimate | Now |
|---|---|---|---|---|
| 3.3 Datum, time zone, M2 phase | 3.3 | Claude session | 1 h | 0.5 h |
| 4.1 Can a cheese Moon survive? | 4.1 | Claude session | 1.5 h | 0.75 h |
| 4.2 README in the past tense | 4.2 | Claude drafts, you review | 3 h | 1.5 h |
| 4.6 Why 1.10 g/cm³ (your paragraph) | new | you | — | 0.5 h |
| 4.3 Polish | 4.3 | Claude session | 2 h | 0.75 h |
| 5.1 Script the video | 5.1 | you, with a Claude draft | 1 h | 1 h |
| 5.2 Dry run | 5.2 | you | 1 h | 0.75 h |
| 5.3 Record and upload the video | new | you | — | 1.5 h |
| 4.4 Tag `v1.0` | 4.4 | Claude session | 0.5 h | 0.25 h |
| 5.5 Final journal check | new | Claude session | — | 0.5 h |
| 5.4 Rehearse the likely questions | 5.3 | you | 1 h | 1 h |
| 5.6 Submit | 5.4 | you | 0.5 h | 0.25 h |
| **Total** | | | **11.5 h + 3 h buffer** | **about 9.25 h** |

That is under an hour a day for 12 days, with Thanksgiving (26–27 November) and
30 November left empty.

---

## 3. Schedule

| Date | Work | Who | Hours |
|---|---|---|---|
| Wed 18 Nov | 3.3 Datum, time zone, M2 phase | Claude | 0.5 |
| Thu 19 Nov | 4.1 Survivability: model, one line in the app, README, tests | Claude | 0.75 |
| Fri 20 Nov | Course deadline (already met). Make sure the journal is pushed and the app is awake. **Gate A: the science is finished.** | — | — |
| Sat 21 Nov | 4.2 README rewrite (Claude drafts, you review) · 4.6 your cheese paragraph | both | 2 |
| Sun 22 Nov | 5.1 Video script, written from the final README | you + Claude | 1 |
| Mon 23 Nov | 4.3 Polish. **Gate B: code freeze at the end of the day.** | Claude | 0.75 |
| Tue 24 Nov | 5.2 Dry run on the demo machine; fix only what it finds | you | 0.75 |
| Wed 25 Nov | 5.3 Record and upload the video, and link it in the README | you | 1.5 |
| Thu–Fri 26–27 Nov | Thanksgiving: empty on purpose | — | — |
| Sat 28 Nov | 4.4 Tag `v1.0` · 5.5 Final journal check · 5.4 Rehearse | both | 1.75 |
| Sun 29 Nov | 5.6 Submit. **Gate C: every Definition-of-done box ticked.** | you | 0.25 |
| **Mon 30 Nov** | **Hard finish.** Held empty, for anything the 29th turns up. | — | — |
| Tue 1 Dec | Demo day. Wake the app an hour before. | — | — |
| Thu 3 Dec | In-class assessment. Rehearsed answers are in 5.4. | — | — |

> **Gate A (Fri 20 Nov):** the datum and time zone are settled · the M2 phase is compared
> with NOAA's · the survivability verdict is in the app and the README.
>
> **Gate B (Mon 23 Nov):** the README describes a finished project, apart from the video
> link · CI lints strictly and is green · there is a LICENSE · code is frozen.
>
> **Gate C (Sun 29 Nov):** the video is linked · `v1.0` is tagged · the work is submitted
> on Canvas · every box in section 6 is ticked.

---

## 4. Tasks in detail

### Finish the science (18–20 November)

#### 3.3 — Confirm the datum and time zone, then compare the M2 phase (0.5 h)

The download didn't record which datum or time zone it used, and the CSV doesn't say.

1. **Datum.** Fetch the station's datums from the CO-OPS metadata API
   (`…/mdapi/prod/webapi/stations/8518750/datums.json`). The 2024 mean is +0.20 m above
   the file's zero. That points to MSL or NAVD88 rather than MLLW, which would put the mean
   about 0.8 m up. Compare it with each datum's height and record which one it is.
2. **Time zone.** Fetch NOAA's own predicted tide for 2024 at the station (the CO-OPS
   `predictions` product, in GMT and on the datum found in step 1), and fit M2 to both it
   and the observations. In GMT, the two phases should agree to within a few degrees. A
   5-hour error would show up as a 145° gap.
3. **The phase check itself.** The original plan wanted to compare the fitted phase directly
   with NOAA's published 18.2°. That needs M2's astronomical argument (V₀ + u) for
   1 January 2024, which the data doesn't carry. Comparing with NOAA's predicted series
   avoids needing it. Computing it instead (pyTMD has the arguments) would give
   `HarmonicTable.predict` a use. Either way, add an **M2 phase row** to the README's
   comparison with NOAA.
4. Change "probably MSL and GMT" in `CLAUDE.md` and `data/README.md` to whatever the API
   says, and add the API pages to `sources/works_cited.md`.

#### 4.1 — Can a cheese Moon survive its own gravity? (0.75 h)

`Body.central_pressure` already gives 0.51 GPa at the centre of a cheese Moon and 4.71 GPa
for rock.

**Fix the test before building it.** The original plan compared central pressure with each
material's strength and called it a pass or fail. That test fails the real Moon too: 4.71 GPa
is about 20 times the strength of rock (roughly 0.2 GPa). Bodies this size aren't held up by
strength at all. They are held up by pressure, and their material simply gets squeezed. A
fairer version asks two questions:

1. **How far past its strength is each Moon squeezed, compared with the real one?** Cheese
   at 0.51 GPa against about 1 MPa is roughly 500 times its strength. Rock is about 20 times.
2. **What does that pressure do to the material?** Rock at a few GPa is still rock. Cheese
   at half a GPa has its air pressed out and its fat and protein compacted, so the centre
   stops being cheese.

The demo line is then "a cheese Moon wouldn't collapse, but it would crush its own middle
into something that isn't cheese any more". It's honest, and it's a better line than a bare
pass or fail.

> **Re-checked when 4.1 was built (18 November).** Measured strengths changed two numbers
> and the demo line. Cheddar breaks at 34–107 kPa (Ak and Gunasekaran), not about 1 MPa, so
> a cheese Moon is squeezed about **7,300** times past its strength, not 500. Intact basalt is
> 266 MPa (Schultz), which makes the real Moon **18**. And 0.51 GPa is the pressure food is
> pressure-treated at on purpose (400–600 MPa), cheese included, and it comes out as cheese
> with its texture changed. So the centre would still be cheese. The line is now "a cheese
> Moon wouldn't collapse, because nothing that big is held up by its strength, not even the
> real Moon, and its centre would sit at the pressure food factories already put cheese
> through".

To build:
- A `STRENGTHS` table (Pa, order of magnitude), with each value cited in
  `sources/works_cited.md`.
- A method that returns the ratio of central pressure to strength.
- One line in the app under the density slider.
- A short README section.
- Tests, including one that the real Moon's ratio is about 20.

### Write it up and freeze (21–23 November)

#### 4.2 — Rewrite `README.md` in the past tense (1.5 h)

- Past tense throughout, with the final numbers, including the survivability verdict and
  the M2 phase from 3.3.
- Replace "Video demo — not recorded yet" with the link (added after 5.3).
- Collect a **"What the model does not do"** section from what is already there: no
  continents, no friction, orbits in the equatorial plane (so no K1/O1 and an M2 about 10%
  high), circular orbits (so no N2), and one resonance standing in for a whole coastline.
- Set the deliverables table to Done, and replace the "Plan of work" section with a short
  "How it was built" pointing to `JOURNAL.md` and both plans.

#### 4.6 — Why 1.10 g/cm³ (your paragraph, 0.5 h)

Your paragraph on why 1.10 g/cm³ is a realistic density for a cheese Moon, to go in the
README beside the materials table. If you want a reference to point to, Iezzi, Locci and
Mucchetti (2013) measured the density of 22 cheeses. It's optional, since this is a creative
choice.

#### 4.3 — Polish (0.75 h)

- **Strict lint in CI.** The project's code is already flake8-clean, so take `--exit-zero`
  off the second flake8 step in `tests.yml`. Lint warnings will then fail the build instead
  of just being reported.
- **Consistent docstrings** across `objects.py`, `analysis.py`, `animate.py`, `app.py` and
  `main.py`.
- **A `LICENSE`** (MIT, unless you'd rather another).
- **Unused code.** If 3.3 didn't end up using `HarmonicTable.predict`, delete it, along with
  `Orbiter.position`.
- **Re-check the live app.** A push that changes `objects.py`, `analysis.py` or `animate.py`
  can leave Streamlit Cloud running the old modules. Keep a browser tab open on the app while
  pushing, or reboot it from **Manage app**. Then check it in a fresh window.

**Code freeze at the end of Monday 23 November.** After that, only fixes found in the dry
run go in.

### The demo (24–29 November)

#### 5.1 — Script the video (1 h, Sunday 22 November)

Three to four minutes, recorded from the live app rather than from slides:

| Time | Beat |
|---|---|
| 0:00–0:20 | The question. My brother asked it, and it's interesting because tides depend on *mass*, and cheese is light. |
| 0:20–0:50 | The real Moon first: the four checks, all passing. Nothing is allowed to change until they pass. |
| 0:50–1:40 | **Drag the density slider from 3.34 to 1.10.** The lunar curve shrinks under the solar one, the force ratio crosses 1, and the dominant period flips from 12.42 to 12.00 h, with the orange banner. In equilibrium theory, the Sun takes over. |
| 1:40–2:30 | **The twist: at the real coast.** NOAA's tides are about four times bigger, and the harbour boosts the Moon's rhythm more than the Sun's (the admittance figure). With a cheese Moon, The Battery's tide still keeps the Moon's 12.42 h time on the measured tides. The Sun only wins below 0.64 g/cm³. |
| 2:30–3:10 | The second twist from 4.1: what the cheese Moon's own weight does to it. |
| 3:10–3:40 | The limits (one oscillator, an equatorial Moon), and what I would do next. |

Rehearse the slider drag until it's smooth.

#### 5.2 — Dry run (0.75 h, Tuesday 24 November)

- Run it on the demo machine, on the venue's network, with the app woken up first.
- Check the projector's aspect ratio: the wide two-panel layout gets cropped at 4:3.
- Have the local fallback ready: `streamlit run app.py` from a fresh clone, tested offline.

#### 5.3 — Record and upload the video (1.5 h, Wednesday 25 November)

- Record the screen and voice together. On the Mac: ⇧⌘5, then Record Entire Screen or
  Record Selected Portion, with the microphone turned on under Options.
- Upload wherever the course asks for it, or as an unlisted video.
- Put the link in the README's header list and the deliverables table.

Recording before Thanksgiving leaves four days to re-record if something goes wrong.

#### 4.4 — Tag `v1.0` (0.25 h, Saturday 28 November)

Tag it after the video link is in, so the tag marks exactly what was submitted.

#### 5.5 — Final journal check (0.5 h, Saturday 28 November)

- Confirm every session is in `journal/`. The hook misses worktree and home-folder
  sessions, which have to be copied in by hand.
- Optionally, add a closing section to the end of `JOURNAL.md` covering weeks 3–4. The
  checkpoint-2 text stays as it is.

#### 5.4 — Rehearse the likely questions (1 h, Saturday 28 November)

1. **"Why are your amplitudes four times too small?"** Equilibrium theory has no continents
   and an ocean that responds instantly. The real coast resonates. Show the admittance
   curve: the fit through M2 and N2 predicts the other lunar tides to within about 30%.
2. **"So does the Sun take over or not?"** In equilibrium theory, yes, below 1.54 g/cm³. At
   The Battery, no: the harbour favours the Moon's frequency, and on the measured tides the
   Sun only wins below 0.64 g/cm³. Where you stand matters.
3. **"Why does the model get S2 wrong?"** T2 and S2 are one cycle a year apart, yet NOAA has
   T2 amplified 3.1 times and S2 2.0 times. No harbour can split frequencies that close
   (it would take a Q of about 350). So something acting at exactly S2, the radiational
   tide, is holding S2 down.
4. **"Why doesn't the M2 period change when the Moon gets lighter?"** Because 12.42 h is set
   by how fast the Earth turns under the Moon, not by how hard the Moon pulls. What changes
   is which tide is largest.
5. **"How do you know your model is right?"** Four analytic checks and one hand-solvable
   limit (a massless Moon gives exactly 12.00 h). An FFT of the simulated series finds the
   same period, a fit to the series gives the same force ratio, and everything is compared
   against a year of real data. There are 120 automated tests.

#### 5.6 — Submit (0.25 h, Sunday 29 November)

- Final push, with local `main` matching GitHub.
- Make sure the video is linked and the app is awake.
- Confirm the repository link on Canvas.
- Tick the last boxes in section 6.

---

## 5. Risk register

| Risk | Likelihood | Impact | Mitigation | Trigger point |
|---|---|---|---|---|
| The live app runs stale code after a push | Medium (it happened once, on 17 Nov) | **High** in the demo week | Keep a tab open on the app while pushing, or reboot from **Manage app**. Always check in a fresh window. | Any `ImportError` or old text on the live app |
| The app is asleep when the grader opens it | High (free apps sleep when idle) | Medium | Wake it on 29 Nov, 1 Dec and 3 Dec, and mention it in the submission | Before every deadline |
| The recording fails or has to be redone | Medium | **High** (dated deliverable) | Record on 25 Nov, before Thanksgiving, with four days to spare | Not recorded by the end of 25 Nov: record on 28 Nov |
| 4.1 turns into a research project | Medium | Low | Ratio-based verdict, order-of-magnitude strengths, one line in the app | Not done by the end of 19 Nov: ship the ratios and the README section only |
| 3.3's phase comparison doesn't line up | Low | Low | Report the datum and time zone, and write up the phase gap as it is | Over 1 h: stop and write it up |
| Coursework collides, or Thanksgiving | Medium | Medium | 30 Nov is empty, and 26–27 Nov are empty | Two scheduled days slip: move 4.3 and 5.5 to 30 Nov |
| New ideas after the code freeze | Medium | Medium | Anything new goes into "what I would do next" | Any change after 23 Nov that isn't a dry-run fix |

---

## 6. Definition of done

Carried over from the original plan, with the new tasks added. All of it is due by
**Monday 30 November**.

- [x] `pytest -q` passes, and the four proposal checks are among the assertions
- [x] CI is green on `main` (now on Python 3.10 and 3.14)
- [x] The physics exists in exactly one place (`objects.py`), imported by everything else
- [x] The app is live at a public URL, with material picker, density slider, latitude slider
      and time window
- [x] The app shows the lunar and solar parts separately, and the orbital response
- [x] The resonance model is fitted, checked against held-out constituents, and written up
      with its caveats
- [x] Every data file is in `data/`, and every source is cited in MLA in `sources/`
- [x] The datum and time zone are confirmed, and the M2 phase is compared with NOAA's (3.3)
- [x] The cheese Moon's survivability verdict is in the app and the README (4.1)
- [ ] `README.md` is in the past tense, with final numbers, the live URL, the video link and
      the cheese-density paragraph (4.2, 4.6)
- [x] CI lints strictly, and there is a `LICENSE` (4.3)
- [x] `JOURNAL.md` reads as a human account of the build
- [ ] Every session is in `journal/` (5.5)
- [ ] The video is recorded, uploaded and linked (5.3)
- [ ] `v1.0` is tagged (4.4)
- [ ] Submitted, with the repository link confirmed on Canvas (5.6)
