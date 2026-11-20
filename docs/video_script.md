# Video script

**For the demo video due on 1 December (plan task 5.1).** About 4 minutes, recorded from
the [live app](https://pfs-project-4flf6ku9whjljgmn59vn2y.streamlit.app/) with a voice-over.
Each beat says what to do on screen and what to say. The spoken part is about 530 words,
which takes about 3½ minutes at a steady pace, plus pauses for the slider. Every number in it is one the app
shows, or one from the README.

| Time | Beat | On screen |
|---|---|---|
| 0:00–0:20 | [1. The question](#1-the-question-000020) | The app's title |
| 0:20–0:55 | [2. The real Moon first](#2-the-real-moon-first-020055) | Rock selected: the readouts, then the tide over time |
| 0:55–1:50 | [3. The cheese Moon](#3-the-cheese-moon-055150) | The density slider in stops; the orange flip and banner |
| 1:50–2:45 | [4. The twist: the real coast](#4-the-twist-the-real-coast-150245) | "At the real coast": the plot and the table |
| 2:45–3:20 | [5. Could it hold itself up?](#5-could-it-hold-itself-up-245320) | The line under the density slider |
| 3:20–3:55 | [6. The limits, and the answer](#6-the-limits-and-the-answer-320355) | The "How far to trust them" box |

---

## Before you record

- **Wake the app.** Open the live URL a few minutes early. If it has been asleep, it shows a
  button to wake it up, and it takes a minute or so to start.
- **Set the sidebar:**
  - Moon material: **rock (3.34 g/cm³)**. The app opens on cheese, so change this first.
  - Latitude: leave it at **40.7°**, The Battery.
  - Time window: **30 days**, so the tide-over-time plot shows two spring tides and two
    neap tides.
  - Hours since new Moon: **0**.
- **Fit the screen.** Make the browser full screen and zoom out (⌘−) until the six readouts
  and the comparison view fit on screen together.
- **Every change redraws the whole page, which takes a moment.** So in beat 3, drag the
  density in stops and let go at each one, rather than in one long drag. The stops also give
  the viewer time to see each number change.
- **Quiet the Mac.** Turn on Do Not Disturb and close other tabs.
- **Record.** Press ⇧⌘5 and choose Record Selected Portion around the browser window. Under
  Options, turn on the microphone. Record 10 seconds as a test and play it back to check the
  sound.
- **Keep this script on a second screen, or printed.**

---

## The script

### 1. The question (0:00–0:20)

**On screen:** the top of the app, "What if the Moon were made of cheese?"

**Say:**
> My younger brother asked me what would happen if the Moon were made of cheese. It's a
> better question than it sounds: tides depend on the Moon's *mass*, and a cheese Moon the
> same size as ours would have only a third of it. So I built a simulator to find out.

### 2. The real Moon first (0:20–0:55)

**On screen:** rock is selected. Point at **Lunar/solar tidal force ratio (2.174)**, then
at **Dominant period (12.42 h)**. Scroll down to **Tide over time**: the tide swells and
shrinks twice across the 30 days. Then scroll back to the top.

**Say:**
> First, the model had to get the real Moon right. Here it is at The Battery in New York.
> The Moon pulls on the oceans 2.17 times harder than the Sun, and the published value is
> about 2.2. The tide repeats every 12.42 hours, the Moon's main tide. Spring tides come
> back every 14.77 days, which you can see here. And with no Moon at all, only the Sun's
> 12-hour tide is left. All four checks pass, as part of 147 automated tests.

### 3. The cheese Moon (0:55–1:50)

**On screen:** with the readouts in view, drag the **Moon density** slider and let go at
each stop:
1. **2.00.** The force ratio drops to 1.302, and the period is still 12.42 h.
2. **1.60.** The ratio is 1.042, and the Moon is still just ahead.
3. **1.50.** The ratio drops below 1 (0.977). **Dominant period flips to 12.00 h and turns
   orange, and the orange "The Sun has taken over" banner appears.** Pause here.
4. Choose **cheese (1.10 g/cm³)** in the Moon material menu, which lands exactly on 1.10.
   The ratio is 0.716.

Then scroll to **Tide over time** and tick **Show lunar and solar parts separately**. The
lower panel now shows the Moon's part of the tide smaller than the Sun's.

**Say:**
> Now let's make it cheese. As I bring the density down from rock's 3.34, the Moon's pull
> drops, but the Sun's doesn't. At about 1.54, the force ratio crosses 1, and the Sun
> becomes the stronger pull. Watch the dominant period: it flips from 12.42 hours to 12.00.
> With the real Moon, high tide comes about 50 minutes later every day. With a cheese Moon,
> it would come at the same clock times every day, on the Sun's schedule. At cheese's 1.10,
> the tidal range falls to about half, and neap tides nearly vanish, because the Moon and
> the Sun almost cancel out when they pull at right angles.

### 4. The twist: the real coast (1:50–2:45)

**On screen:** scroll down to **At the real coast**. Point at the **M2** dot on the plot,
then at the **S2** dot. Move to the table and point at the **NOAA measured** row: Moon's
tide **0.22 m**, Sun's tide **0.13 m**. Finish on the sentence underneath, at **0.64 g/cm³**.

**Say:**
> But that's the equilibrium tide, for an ocean covering the whole Earth. Against a full
> year of NOAA data at The Battery, the real tide is about four times bigger. New York
> Harbour resonates, and it boosts the Moon's main tide almost five times but the Sun's only
> about twice. So I took NOAA's measured tides, scaled the Moon's by the cheese Moon's mass,
> and kept the Sun's. The cheese Moon's tide comes out at 0.22 metres, and the Sun's at
> 0.13. So at the real coast, the Moon still wins, and high water keeps the Moon's rhythm,
> even though the range falls to 44% of today's. Here, the Sun only takes over below 0.64,
> which is lighter than ice. Where you stand matters.

### 5. Could it hold itself up? (2:45–3:20)

**On screen:** scroll back to the top, and point at the line under the density slider: **0.51 GPa,
7,300× what cheese can take**. Switch the material to **rock** to show **4.71 GPa, 18×
what rock can take**, then switch back to **cheese**.

**Say:**
> Could a cheese Moon even hold itself up? The pressure at its centre is about half a
> gigapascal, over seven thousand times what cheese can take. That sounds fatal, but the
> real Moon's centre is squeezed 18 times past what rock can take. Bodies this big are held
> up by pressure, not strength, so a cheese Moon would hold together just like ours. And
> half a gigapascal is about what food factories already use to pressure-treat cheese. It
> comes out as cheese.

### 6. The limits, and the answer (3:20–3:55)

**On screen:** scroll down and open **How the three rows are worked out, and how far to
trust them**. End on the app's title or the coast table.

**Say:**
> The model has limits. It keeps the Moon and the Sun over the equator, and one resonance is
> a crude stand-in for a whole coastline, so it overshoots the Sun's tide. Next, I'd give
> the Moon its real, tilted orbit and model the coast properly. But the answer holds: a
> cheese Moon would hand the equilibrium tide to the Sun, but in New York Harbour, the Moon
> would most likely still set the time of high water. Thanks for watching.

---

## After recording

- Watch it through once. If one beat goes wrong, re-record the whole thing. There's time
  until 28 November.
- Upload it wherever the course asks, or as an unlisted video.
- Send Claude the link. It goes in the README's top list and in the 1 December row of the
  deliverables table, and then `v1.0` is tagged.

## If something goes wrong on the day

- **The app won't wake, or the network is down:** run the same app locally with
  `streamlit run app.py` from the repository folder.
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
| Spring range vs today's, NOAA measured | 100% | 44% |

The Sun's tide is the bigger one for any Moon less dense than **1.54 g/cm³** in the
equilibrium tide, **1.12** with the fitted resonance, and **0.64** on NOAA's measured tides.
The harbour's fitted resonance rings at 13.48 hours with Q = 9.9.
