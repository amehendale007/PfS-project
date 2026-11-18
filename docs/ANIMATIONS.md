# Animations

What the equilibrium tide at The Battery, NY looks like when the Moon is made of
something other than rock. Everything here comes out of [`animate.py`](../code/animate.py),
which gets its physics from [`objects.py`](../code/objects.py).

## How to read a panel

![One frame of the animation](figures/tide_cheese_frame.png)

Each panel looks down on the Earth from above the North Pole, at the same moment in time.

- **Green disc** — the solid Earth, turning once every 23.93 h.
- **Blue shell** — the ocean along the 40.7°N parallel that runs through The Battery.
  Its thickness is the equilibrium tide height, hugely exaggerated so it can be seen
  at all. The two bulges stay pointed at the Moon and the Sun while the Earth turns
  underneath them, which is why the station gets two high tides a day.
- **Red dot** — The Battery, carried round by the Earth's spin. The number below each
  panel is the tide height there, in real metres.
- **Grey / coloured circle** — the Moon, drawn to scale in size (0.273 Earth radii)
  but not in distance; it really sits 60 Earth radii away.
- **Yellow dot and dashed line** — the direction of the Sun.
- **Bottom plot** — the tide at The Battery for both Moons, with a cursor at the
  current moment. Both panels use the *same* exaggeration, so a smaller bulge really
  does mean a smaller tide.

In the frame above the Moon and the Sun are lined up on the same side, pulling
together: a spring tide. Half a spring-neap cycle later they are at right angles and
the bulge goes nearly round.

## Cheese — the question the project asks

Cheese is about 1.10 g/cm³ against rock's 3.34, so a same-size cheese Moon has a
third of the mass. 15 days, which covers one full spring-neap cycle of 14.77 days.

![Rock Moon against a cheese Moon](figures/tide_cheese.gif)

The lunar pull drops below the solar one (force ratio 0.72, down from 2.17), so the
Sun starts running the show: the spring-neap beat gets shallower and the tide at
The Battery loses nearly half its range.

## Iron — the other direction

Iron at 7.87 g/cm³ gives a Moon 2.36 times the real mass. 8 days.

![Rock Moon against an iron Moon](figures/tide_iron.gif)

The bulge is visibly fatter and the range nearly doubles.

## No Moon at all — the hand-solvable check

Setting the Moon's mass to zero should leave nothing but the solar tide, on a clean
12.00 h period with no spring-neap beat at all. 8 days.

![Rock Moon against no Moon](figures/tide_none.gif)

The right-hand panel's Moon is drawn as a dotted outline to show it is still there but
weighs nothing. Its bulge no longer swings with the Moon; it just follows the Sun, and
the trace below shows a clean two-peaks-a-day rhythm with no beat.
This is one of the four validation targets in [`proposal.md`](proposal.md), and the
model passes it exactly.

## The numbers behind the pictures

Tide range is peak-to-peak at The Battery over 15 days, from the equilibrium model.

| Moon | density (g/cm³) | mass vs real | lunar/solar force | tide range (m) | vs rock | dominant period |
|---|---|---|---|---|---|---|
| iron | 7.87 | 2.36 | 5.12 | 0.863 | 1.93× | 12.42 h |
| **rock (real)** | **3.34** | **1.00** | **2.17** | **0.448** | **1.00×** | **12.42 h** |
| **cheese** | **1.10** | **0.33** | **0.72** | **0.242** | **0.54×** | **12.00 h** |
| ice | 0.92 | 0.28 | 0.60 | 0.226 | 0.50× | 12.00 h |
| none (massless) | 0.00 | 0.00 | 0.00 | 0.141 | 0.32× | 12.00 h |

The M2 *constituent* keeps its 12.42 h period whatever the Moon is made of, because
that period is set by how fast the Earth turns under the Moon and not by how hard the
Moon pulls. What changes is which constituent wins. Once the lunar/solar force ratio
drops below 1, the solar S2 tide becomes the largest term and the *dominant* period at
The Battery flips from 12.42 h to 12.00 h. Cheese is already past that line at 0.72, so
a cheese Moon would hand the rhythm of the tides over to the Sun. The spring-neap cycle
itself barely moves, from 14.77 days to 14.83, because a lighter Moon takes only
slightly longer to go round.

## Render your own

```sh
python3 code/animate.py                   # rock vs cheese, 15 days -> docs/figures/tide_cheese.gif
python3 code/animate.py iron --days 8     # any of cheese, ice, iron, none
python3 code/animate.py cheese --show     # play it live instead of saving
python3 code/animate.py cheese --frame 0  # save a single still at hour 0
```

`--days`, `--step` (hours per frame), `--fps`, `--dpi` and `--out` are all adjustable.

## What this is not

This is equilibrium tide theory: the shape the ocean would take if it could respond
instantly and the Earth had no continents. Real tides at The Battery are larger and
later than this, because New York Harbour and the shelf behind it resonate. That gap
is the point of the comparison with the NOAA data in [`main.py`](../code/main.py), not a bug
in the animation.
