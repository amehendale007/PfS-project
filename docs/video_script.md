# Video script

**Recorded on 30 November 2026:** <https://youtu.be/P1VI8lhgzXo>

**For the demo video due on 1 December (plan task 5.1).** About 4¾ minutes, recorded from
the app running on your Mac (the same code as the
[live app](https://pfs-project-4flf6ku9whjljgmn59vn2y.streamlit.app/)) with a voice-over.
Each beat says what to do on screen and what to say. The spoken part is about 625 words, a
little over 4 minutes at a steady pace, plus about 40 seconds of pauses for the slider and
the animation. Every number in it is one the app shows, or one from the README.

**Sentences in [square brackets] are the ones to cut first** if a practice run goes over
4:45. Together they come to about 50 words, roughly 20 seconds.

**Read [The science behind it](#the-science-behind-it) before you record.** It explains
spring and neap tides, the harbour's resonance and why the Moon still sets the time of high
water, in more depth than the video has room for. It ends with questions you might be asked.

The course asks for a screen recording of **at most 5 minutes**, narrated in your own
voice, that shows **your question** (beat 1), **your program answering it** (beats 3 to 5)
and **how you know the answer is right** (beats 2 and 4). It must be linked from the README
(the TA confirmed on 30 November that the README is the only place it needs to go).

| Time | Beat | On screen |
|---|---|---|
| 0:00–0:20 | [1. The question](#1-the-question-000020) | The app's title |
| 0:20–1:15 | [2. The real Moon first](#2-the-real-moon-first-020115) | Rock selected: the readouts, then the tide over time |
| 1:15–2:15 | [3. The cheese Moon](#3-the-cheese-moon-115215) | The density slider in stops; the orange flip and banner; the animation |
| 2:15–3:45 | [4. The twist: the real coast](#4-the-twist-the-real-coast-215345) | "At the real coast": the plot, then the table |
| 3:45–4:15 | [5. Could it hold itself up?](#5-could-it-hold-itself-up-345415) | The line under the density slider |
| 4:15–4:45 | [6. The limits, and the answer](#6-the-limits-and-the-answer-415445) | The "How far to trust them" box |

---

## Before you record

- **Start the app on your Mac.** In Terminal, go to the project folder and run
  `streamlit run app.py`. It opens at <http://localhost:8501> and loads in about a second.
  The live app runs the same code, but if it has been asleep it can take a minute or more to
  wake up.
- **Draw the animation once.** The app opens on cheese. Switch on **Play as an animation**,
  wait about 15 seconds while it draws, then switch it off. The app keeps it, so in beat 3
  it plays straight away. It keeps it only while the app is running: if you restart
  `streamlit run app.py`, do this again.
- **Set the sidebar:**
  - Moon material: **rock (3.34 g/cm³)**. The app opens on cheese, so change this after the
    animation step above.
  - Latitude: leave it at **40.7°**, The Battery.
  - Time window: **30 days**, so the tide-over-time plot shows two spring tides and two
    neap tides.
  - Hours since new Moon: **0**.
- **Fit the screen.** Make the browser fill the screen by double-clicking its title bar, not
  with the green full-screen button, which would hide the floating window with your face.
  Then zoom out (⌘−) until the six readouts and the comparison view fit on screen together.
- **Every change redraws the whole page, which takes a moment.** So in beat 3, drag the
  density in stops and let go at each one, rather than in one long drag. The stops also give
  the viewer time to see each number change.
- **Quiet the Mac.** Turn on Do Not Disturb and close other tabs.
- **Record.** Press ⇧⌘5. Choose **Record Entire Screen**, or **Record Selected Portion** with
  the box around both the browser and the window with your face. Under Options, turn on the
  microphone. Record 10 seconds as a test and play it back to check the sound. To stop, click
  ⏹ in the menu bar or press ⌘⌃Esc.
- **Keep this script on a second screen, or printed.**

---

## The script

### 1. The question (0:00–0:20)

**On screen:** the top of the app, "What if the Moon were made of cheese?"

**Say:**
> I'm Atharv Mehendale, and this is my 02-120 project. My younger brother asked me what
> would happen if the Moon were made of cheese. Tides depend on the Moon's *mass*, and a
> cheese Moon the same size as ours would have only a third of it. So I built a simulator to
> find out.

### 2. The real Moon first (0:20–1:15)

**On screen:** rock is selected. Point at **Lunar/solar tidal force ratio (2.174)**, then
at **Dominant period (12.42 h)**. Scroll down to **Tide over time**. Point at a stretch where
the tide swings widest (a spring tide), then at one where it swings least (a neap tide).
There are two of each across the 30 days. Then scroll back to the top.

**Say:**
> First, the model had to get the real Moon right, here at The Battery in New York. The
> Moon pulls on the oceans 2.17 times harder than the Sun; the published value is about 2.2.
> The tide repeats every 12.42 hours, the Moon's main tide. At new and full Moon, the Moon and
> the Sun line up and their tides add into big spring tides, every 14.77 days, as you can see
> here. At half Moon they pull at right angles and partly cancel, into small neap tides. These
> all pass, as part of 149 automated tests. That's how I know the answer is right: cheese
> changes only one input, the Moon's mass, so a model that gets the real Moon right should
> get the cheese Moon right too.

### 3. The cheese Moon (1:15–2:15)

**On screen:** with the readouts in view, drag the **Moon density** slider and let go at
each stop:
1. **2.00.** The force ratio drops to 1.302, and the period is still 12.42 h.
2. **1.60.** The ratio is 1.042, and the Moon is still just ahead.
3. **1.50.** The ratio drops below 1 (0.977). **Dominant period flips to 12.00 h and turns
   orange, and the orange "The Sun has taken over" banner appears.** Pause here.
4. Choose **cheese (1.10 g/cm³)** in the Moon material menu, which lands exactly on 1.10.
   The ratio is 0.716.

Scroll down to **The real Moon against yours** and switch on **Play as an animation**. Let
it play for a few seconds while you talk: the Moons go round, the Earth spins, and the
cheese Moon's bulge on the right stays smaller than the real Moon's. Switch it off before
going on, because with it on, beat 5's switch to rock would set it drawing again.

Then scroll to **Tide over time** and tick **Show lunar and solar parts separately**. The
lower panel now shows the Moon's part of the tide smaller than the Sun's.

**Say:**
> Now let's make it cheese. As the density drops from rock's 3.34, the Moon's pull drops,
> but the Sun's doesn't. At about 1.54 the Sun becomes the stronger pull, and the dominant
> period flips from 12.42 hours to 12.00. The Moon's 12.42-hour tide is still there; it just
> isn't the biggest. So instead of 50 minutes later each day, high tide would come at the
> same times every day, on the Sun's schedule. At cheese's 1.10, the range falls to about
> half, and neap tides nearly vanish: the two tides are now close in size, so they almost
> cancel.

### 4. The twist: the real coast (2:15–3:45)

**On screen**, in this order:
1. Scroll down to **At the real coast**. On the plot, point at the **M2** dot (about 4.8 up)
   and then the **S2** dot (about 2 up).
2. While you explain the swing, trace the grey curve up to its peak on the left, at about
   13.5 hours on the top axis. That peak is the harbour's own rhythm.
3. **Don't point at the "Sun's tide ×3.50" label** by the dashed line. That is the curve's
   guess. The S2 dot, at about 2, is what NOAA measured, and it's the number you say.
4. Move to the table. Point at the **NOAA measured** row: Moon's tide **0.22 m**, Sun's tide
   **0.13 m**. Then point down the **High water every** column: **12.00 h** in the first two
   rows, **12.42 h** in the NOAA measured row.
5. Finish on the sentence under the table, at **0.64 g/cm³**.

**Say:**
> But that's the equilibrium tide, for an ocean covering the whole Earth. NOAA's data here
> shows a tide about four times bigger. [My analysis times the Moon's tide to within half a
> minute of NOAA's, so that's not a data mistake.]
>
> It's resonance. The water in the harbour and on the shelf outside it sloshes like a swing,
> and the closer you push a swing to its own rhythm, the higher it goes. Fitted as one basin,
> the harbour's rhythm is about thirteen and a half hours. The Moon's 12.42-hour tide is
> closer to that than the Sun's, so it gets more of a boost: almost five times in NOAA's
> data, against about twice for the Sun's.
>
> A harbour answers in proportion to how hard it's pushed, so for a cheese Moon I cut NOAA's
> Moon tide to a third and kept the Sun's: 0.22 metres against 0.13. The Moon still wins.
> The harbour changes how big the tides are and how late they come, but not how often; that's
> set by the Earth turning under the Moon. So high water here would still follow the Moon,
> though the range falls to 44% of today's. [The Sun only takes over here for a Moon below
> 0.64, lighter than ice.] Where you stand matters.

### 5. Could it hold itself up? (3:45–4:15)

**On screen:** scroll back to the top, and point at the line under the density slider: **0.51 GPa,
7,300× what cheese can take**. Switch the material to **rock** to show **4.71 GPa, 18×
what rock can take**, then switch back to **cheese**.

**Say:**
> Could a cheese Moon even hold itself up? The pressure at its centre is over seven thousand
> times what cheese can take. But the real Moon's centre is squeezed 18 times past what rock
> can take. Bodies this big are held up by pressure, not strength: an even squeeze from every
> side compresses rather than crushes. [Food factories already pressure-treat cheese about
> this hard, and it comes out as cheese.]

### 6. The limits, and the answer (4:15–4:45)

**On screen:** scroll down and open **How the three rows are worked out, and how far to
trust them**. End on the app's title or the coast table.

**Say:**
> The model has limits: it keeps the Moon and the Sun over the equator, and one sloshing
> basin is a crude stand-in for a whole coastline. But the answer holds: a cheese Moon would
> hand the equilibrium tide to the Sun, but in New York Harbour, the Moon would most likely
> still set the time of high water. Thanks for watching.

---

## The science behind it

This is for you, not for the video. It's what to understand behind each beat, so you can
explain it in your own words and answer questions in the 3 December assessment.

### Why the tide repeats every 12.42 hours, not 12

The Moon raises two bulges of water, one on the side of the Earth facing it and one on the
far side. The Earth turns under them, so each place passes through both: two high tides a
day. But the Moon moves along its orbit in the same direction the Earth turns, so it takes
the Earth **24 h 50 min**, not 24 h, to bring the same place back under the Moon. Two high
tides in 24 h 50 min is one every **12 h 25 min, or 12.42 hours**. That's why high tide
comes about **50 minutes later each day**.

The Sun raises bulges in the same way, but the solar day is exactly 24 h, so the Sun's tide
repeats every **12.00 hours**, at the same clock times every day.

The 12.42 hours depends only on how fast the Earth turns and the Moon orbits, **not on how
heavy the Moon is**. A cheese Moon still makes a 12.42-hour tide, just a smaller one.

### Spring and neap tides

The tide you see is those two waves added together. Because 12.42 h and 12.00 h aren't
equal, the two waves slowly drift in and out of step:

```
SPRING TIDE (new or full Moon)          NEAP TIDE (half Moon)
                                                Moon
Sun ──────── Earth ──────── Moon                 │
                                        Sun ──── Earth
The Moon's high water lands on the      The Moon's high water lands on the
Sun's high water: they add.             Sun's low water: they partly cancel.
range = 2 × (Moon's + Sun's)            range = 2 × (bigger − smaller)
```

- New Moon and full Moon both give spring tides, because each body raises a bulge on both
  sides of the Earth. So springs come twice in each 29.53-day cycle of the Moon's phases,
  every **14.77 days**.
- "Spring" means the tide springs up. It has nothing to do with the season.
- **Real Moon, with no coast:** the Moon's tide is about 0.15 m and the Sun's about 0.07 m.
  Spring range 0.448 m, neap range 0.165 m.
- **Cheese Moon, with no coast:** the Moon's tide falls to about 0.05 m and the Sun's stays at
  0.07 m. Spring range 0.242 m, neap range 0.044 m. The two are now close in size, so at
  neap they almost cancel. The Sun's is the bigger one, so it sets the rhythm.

### The equilibrium tide, and why the real one is bigger

The **equilibrium tide** is the tide of an imaginary Earth covered by one ocean with no
land, which instantly takes the shape the Moon and Sun pull it into. It's the simplest
model, and it's what beats 2 and 3 show. Real oceans have continents and take time to move,
so the tide travels around ocean basins as a wave and piles up on coasts.

At The Battery the real tide is **about four times** bigger than the equilibrium tide. To
be sure that wasn't a bug, I checked the data handling. Fitting the 2024 data gives M2's
timing as 130.5°, and NOAA's published value, carried to 2024, is 130.3°. 0.2° of a
12.42-hour cycle is about 25 seconds. An hour's time-zone mistake would have shown up as a
29° gap, and mixing up feet and metres as a factor of 3.3. So the gap is real physics that
the equilibrium tide leaves out.

### Resonance: the swing

Push a child on a swing. If you push in time with the swing's own rhythm, every push adds
to the last and it goes high. Push at a different rhythm and the pushes partly fight the
swing, so it doesn't go as high. The further your rhythm is from the swing's, the smaller
the motion.

The water in New York Harbour and on the continental shelf outside it behaves like that
swing. It has a rhythm it naturally sloshes at, and the tides keep pushing it. Treating
the whole harbour as one sloshing basin and fitting it to NOAA's two biggest lunar tides
(M2 and N2) gives a natural rhythm of **13.48 hours**:

| Tide | Period | How far from 13.48 h | Boost, from NOAA's data |
|---|---|---|---|
| Moon's (M2) | 12.42 h | 8% | **× 4.8** |
| Sun's (S2) | 12.00 h | 11% | **× 2.0** |

The Moon's tide is closer to the harbour's rhythm, so it gets the bigger boost.

### What the harbour does to the tide

1. **Makes it bigger.** Counting just the Moon's and Sun's main tides, the spring range is
   1.60 m at The Battery against 0.45 m in the equilibrium tide.
2. **Favours the Moon.** The Moon's tide goes from about 2.2 times the Sun's to about 5.2
   times.
3. **Evens out springs and neaps.** Counting just those two tides, the neap range at The
   Battery is 2 × (0.671 − 0.128) = 1.09 m, about two thirds of the spring range (1.60 m). In
   the equilibrium tide the neap range is only about a third of the spring range. The
   Sun's tide is a smaller share of the total here, so it adds and cancels less.
4. **Makes high water late.** A swing lags behind your push. In the equilibrium tide, high
   water comes when the Moon crosses the meridian, when it's highest in the sky, and again
   12.42 hours later, when it crosses on the far side of the Earth. At The Battery,
   M2's high water comes **7.95 hours later** than that. The fitted resonance explains
   **5.12 hours** of the delay. One sloshing basin can never lag by more than half a cycle
   (6.21 hours for M2), so the rest has to come from the time the tide takes to travel in
   from the Atlantic as a wave.

### Why the Moon still sets the time of high water

**The harbour changes how big each tide is and how late it arrives, but not how often it
repeats.**

- **A pushed swing ends up moving at the rhythm of your pushes, not its own.** The harbour's
  own 13.48-hour sloshing dies away through friction. What's left moves at the rhythms of
  the pushes, 12.42 and 12.00 hours. You never see a 13.48-hour tide at The Battery.
- **The rhythm comes from the sky, not the Moon's mass.** A cheese Moon makes a 12.42-hour
  tide like the real Moon, just a third as big before the harbour boosts it.
- **The delay is a fixed offset.** On average, high water comes about 8 hours after the
  Moon crosses the meridian, so it still moves about 50 minutes later each day. A clock that's
  8 hours behind still ticks at the right rate.
- **Whichever tide is bigger after the harbour has boosted both sets the rhythm.** For a
  cheese Moon at The Battery, that's still the Moon's: 0.22 m against the Sun's 0.13 m. The
  smaller tide only nudges each high water earlier or later over the two-week cycle.
- **How big is that nudge?** I worked this out with only the Moon's and Sun's main tides
  added together, by simulating the two waves; the app doesn't show it. Today at The
  Battery, high water strays at most about **24 minutes** from the Moon's schedule. With a
  cheese Moon it would stray up to about **1¼ hours**, because the Sun's tide is a bigger
  share. It still follows the Moon, just more loosely.

### Questions you might be asked

- **"Why 'about four times' in one place and 'almost five times' in another?"** They compare
  NOAA's M2 with two different equilibrium heights. Against this model's M2 (0.154 m),
  NOAA's 0.671 m is 4.4 times bigger. Against the standard tables of Cartwright and Edden
  (0.140 m), it's 4.8 times. The model's M2 is about 10% too big because it keeps the Moon
  over the equator.
- **"The plot says the Sun's tide is boosted ×3.50. Why do you say about twice?"** ×3.50 is
  what the fitted curve predicts. NOAA measured ×2.0 (the S2 dot). Something acting at
  exactly two cycles a day holds S2 down. The likeliest cause is the "radiational tide", a
  part of S2 raised by the daily heating of the air and sea rather than by gravity, and a
  one-basin model can't capture it. That's why the NOAA measured row is the one to trust.
- **"Why does the fitted-resonance row say the Sun wins for cheese?"** Because it
  overestimates the Sun's tide, for the reason above. It makes cheese a near tie: 0.24 m
  against 0.25 m. The measured row has no such problem.
- **"Is it fair to scale NOAA's M2 by the Moon's mass?"** Yes. A harbour responds in
  proportion to how hard it's pushed (Munk and Cartwright's response method), and the push
  is proportional to the Moon's mass. So a third of the mass gives a third of the tide,
  with no model of the harbour needed.
- **"Why does the cheese Moon's orbit take longer (27.43 days against 27.32)?"** A lighter
  Moon at the same distance orbits slightly more slowly (Kepler's third law). That's also
  why the spring-neap cycle stretches very slightly, from 14.77 to 14.83 days.
- **"Wouldn't the pressure crush the cheese?"** Crushing needs an uneven squeeze, like a
  press pushing from one side. Inside a Moon the squeeze comes evenly from every side, so it
  compresses the cheese a little and stops. The real Moon's centre is also squeezed far past
  rock's strength, and it's fine.

---

## After recording

- Watch it through once, and check it is **under 5 minutes**. If one beat goes wrong,
  re-record the whole thing. If a take runs long, cut the sentences in [square brackets].
- Upload it as an unlisted video (YouTube or Google Drive).
- Send Claude the link. It goes in the README's top list and in the 1 December row of the
  deliverables table, and then `v1.0` is tagged.

## If something goes wrong on the day

- **The local app won't start:** use the live app instead. Open it a few minutes early,
  because if it has been asleep it shows a button to wake it up and takes a minute or more
  to start.
- **You lose your place:** the numbers to expect are below.

## Numbers you'll see

| | Real Moon (rock) | Cheese Moon |
|---|---|---|
| Moon mass vs real | 1.00× | 0.33× |
| Lunar/solar tidal force ratio | 2.174 | 0.716 |
| Dominant period | 12.42 h | 12.00 h (orange) |
| Spring / neap range | 0.448 / 0.165 m | 0.242 / 0.044 m |
| Orbital period | 27.322 d | 27.434 d |
| Surface gravity | 1.62 m/s² | 0.53 m/s² |
| Pressure at the centre | 4.71 GPa, 18× what rock can take | 0.51 GPa, 7,300× what cheese can take |
| At The Battery, NOAA measured: Moon's tide / Sun's tide | 0.67 / 0.13 m | 0.22 / 0.13 m |
| At The Battery, NOAA measured: high water every | 12.42 h | 12.42 h |
| Spring range vs today's, NOAA measured | 100% | 44% |

The Sun's tide is the bigger one for any Moon less dense than **1.54 g/cm³** in the
equilibrium tide, **1.12** with the fitted resonance, and **0.64** on NOAA's measured tides.
The harbour's fitted resonance rings at 13.48 hours with Q = 9.9. NOAA's data shows the
Moon's tide boosted 4.8 times there and the Sun's 2.0 times; the fitted curve says ×4.78 and
×3.50.
