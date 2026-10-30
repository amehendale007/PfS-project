# Project Proposal

**Atharv Mehendale — 02-120**

## Scientific Question

How would Earth's tides change if the Moon were made of cheese? Tides depend on the Moon's mass, not its composition. A same-size Moon made of cheese (about 1.1 g/cm³ vs. 3.34 g/cm³) would have roughly one third of the real Moon's mass. My question is how that weaker lunar pull changes the balance between lunar and solar tides, including the dominant tidal period, the strength of spring and neap tides, and tidal range over a year.

## Build

I will build an interactive tide simulator based on equilibrium tide theory. It will compute the tidal forces from the Moon and Sun on Earth over one year and show the resulting tide height at a chosen latitude, with the lunar and solar contributions shown separately. The user can choose the Moon's material (rock, cheese, ice, iron) or set any density with a slider, and compare the result side by side with the real Moon. The simulator will also show how the Moon's orbit responds to the mass change, which should change only slightly.

## Check

Before changing anything, I will run the model with the real Moon and confirm it reproduces these known results:

- A lunar-to-solar tidal force ratio of about 2.2.
- A dominant tidal period of 12.42 hours (the M2 tide).
- A spring-neap cycle of 14.77 days.

I will also check a hand-solvable special case: setting the Moon's mass to zero should leave only a 12.00-hour solar tide. Finally, I will compare my real-Moon predictions to one year of NOAA water-level data and to the station's published M2 and S2 tidal amplitudes.

## Data

One year of verified hourly water levels and the harmonic constituent table for The Battery, NY (NOAA station 8518750), downloaded and committed to my data repository.

## Inspiration and Direction

The underlying science is Newton's equilibrium theory of tides, later developed into harmonic tide analysis by George Darwin. The idea came from my younger brother asking, "What would happen if the moon was made of cheese?" After reproducing the real tides, I want to explore two directions. First, real coastlines don't follow equilibrium theory exactly, because basins resonate. I'd like to add a simple basin model to see how resonance changes a solar-dominated tide. Second, I want to ask whether a cheese Moon could survive at all, by estimating the pressure at its center from its own gravity.
