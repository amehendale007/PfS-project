"""Interactive cheese-Moon tide simulator.

Interface only: widgets in, figures and numbers out. Every number comes from
objects.py or analysis.py, and every drawing from animate.py. Run it with

    streamlit run app.py

The four controls (plan of work, task 2.1) are in the sidebar. The material
dropdown and the density slider set the same quantity, so they follow one rule:
choosing a material moves the slider to its density, and moving the slider
relabels the Moon as whichever material has that density, or "custom" if none does.
Under the slider, one line (task 4.1) gives the pressure at the Moon's centre and
how many times over that would crush its material.

The comparison view (task 2.2) is animate.py's figure, real Moon on the left and
the chosen one on the right, with a slider to scrub through time. A switch plays
it instead as an animated GIF, an hour a frame like the README's, drawn by
animate.render_gif and cached, since each one takes several seconds to draw.

The time series (task 2.3) plots the tide against time for both Moons. Its
checkbox adds a second panel that splits the chosen Moon's tide into its lunar
and solar parts: with a rock Moon the lunar part is the bigger, and as the
density comes down the two cross over and the Sun's part wins.

The readout strip (task 2.4) sits above both views: six numbers for the chosen
Moon, each with the real Moon's value under it. When the Sun takes over the tide
the dominant period flips from 12.42 h to 12.00 h, its label turns orange and a
banner says what that means.

The last section (task 3.2) takes the tide to the real coast. New York Harbour
resonates, so it amplifies the Moon's twice-daily tide more than the Sun's. A
figure shows that amplification, and a table gives the chosen Moon's tide at
The Battery three ways: equilibrium, through the fitted resonance (objects.Basin),
and scaled from NOAA's measured tides.
"""
import math
import sys
from pathlib import Path

import streamlit as st
from matplotlib.figure import Figure

# This file stays at the top of the repository because Streamlit Community Cloud runs the
# live app from here. The model, the analysis and the drawing live in code/.
sys.path.insert(0, str(Path(__file__).resolve().parent / "code"))

from analysis import at_the_coast, ranges, readouts  # noqa: E402
from animate import (ADMITTANCE_FIGSIZE, FIGSIZE, PARTS_FIGSIZE, SERIES_FIGSIZE,  # noqa: E402
                     build_figure, draw_admittance, draw_time_series, fixed_scale, latitude_label,
                     render_gif)
from objects import FIT_ON, MATERIALS, THE_BATTERY, Basin, HarmonicTable, Site, TideSystem  # noqa: E402

CUSTOM = "custom"
REAL = TideSystem.with_moon("rock")
DOMINANT = "Dominant period"
ANIMATED_DAYS = 15                  # the most the animation plays: one spring-neap cycle


# The rows of the coast table, in at_the_coast()'s order, and how each reads in a sentence.
COAST_ROWS = {
    "equilibrium": ("Equilibrium", "in the equilibrium tide"),
    "resonance": ("Fitted resonance", "with the fitted resonance"),
    "measured": ("NOAA measured", "on NOAA's measured tides"),
}
NBSP = "\u00a0"                     # keeps a number on the same line as its unit


@st.cache_data
def the_battery():
    """NOAA's harmonic constants for The Battery, and the harbour's resonance fitted to them."""
    table = HarmonicTable.load()
    return table, Basin.at_the_battery(table)


@st.cache_data(max_entries=8, show_spinner=False)
def animation(moon, latitude, days):
    """The comparison view as an animated GIF, an hour a frame for this many days.

    moon is a material's name or a density, as TideSystem.with_moon takes it. The
    scale is the same fixed one as the still view's.
    """
    site = Site(latitude_label(latitude), latitude, THE_BATTERY.longitude)
    fig, update, t = build_figure(REAL, TideSystem.with_moon(moon), site, days, step=1.0,
                                  scale=fixed_scale(REAL), fig=Figure(figsize=FIGSIZE))
    return render_gif(fig, update, len(t))


def hours(period):
    """A period in hours, or a dash where the tide doesn't rise and fall at all."""
    return "—" if period is None else f"{period:.2f} h"


# The readout strip: label, how to write the number from analysis.readouts(), tooltip.
READOUTS = [
    ("Moon mass vs real", lambda r: f"{r['mass_fraction']:.2f}×",
     "The Moon keeps its real size, so its mass goes up and down with its density."),
    # Three decimals, so that either side of the crossover (0.996 and 1.003) reads differently.
    ("Lunar/solar tidal force ratio", lambda r: f"{r['force_ratio']:.3f}",
     "How hard the Moon pulls on the oceans compared with the Sun. Below 1, the Sun wins."),
    (DOMINANT, lambda r: hours(r["dominant_period"]),
     "Time between high tides: 12.42 h while the Moon raises the bigger tide, 12.00 h once "
     "the Sun does. Found by fitting both rhythms to a month of modelled tide."),
    ("Spring / neap range", lambda r: f"{r['spring_range']:.3f} / {r['neap_range']:.3f} m",
     "The largest and smallest daily tide range over a month here. Spring tides come when "
     "the Moon and the Sun pull in line, neap tides when they pull at right angles."),
    ("Orbital period", lambda r: f"{r['orbital_period']:.3f} d",
     "Time for the Moon to go once round the Earth. The orbit keeps its size, so by "
     "Kepler's third law a lighter Moon goes round a little more slowly."),
    ("Surface gravity", lambda r: f"{r['surface_gravity']:.2f} m/s²",
     "Gravity at the Moon's surface. Earth's is 9.81 m/s²."),
]


def two_figures(x):
    """A number to two significant figures, with thousands separators: 7,300 or 18."""
    return f"{float(f'{x:.2g}'):,.0f}"


def squeeze(moon):
    """The line under the density slider: how hard the Moon's own weight squeezes its
    centre, against what its material can take (Moon.crush_ratio)."""
    if moon.mass == 0:
        return "Centre: no mass, so no pressure."
    line = f"Centre: **{moon.central_pressure / 1e9:.2f} GPa**"
    if moon.crush_ratio is None:
        return f"{line} (the real Moon's: {REAL.moon.central_pressure / 1e9:.2f} GPa)."
    line += (f", {two_figures(moon.crush_ratio)}× what {moon.material.label} can take. "
             f"Moons this big are held up by pressure, not strength")
    if moon.material.name == "rock":
        return line + "."
    return line + f": the real one's centre is {two_figures(REAL.moon.crush_ratio)}× past rock's."


def describe(name):
    """How a dropdown entry reads, e.g. "cheese (1.10 g/cm³)"."""
    if name == CUSTOM:
        return "custom density"
    material = MATERIALS[name]
    return f"{material.label} ({material.density:.2f} g/cm³)"


def material_chosen():
    """Choosing a material moves the density slider to that material's density."""
    name = st.session_state.material
    if name in MATERIALS:
        st.session_state.density = MATERIALS[name].density


def density_moved():
    """Moving the density slider relabels the Moon to match the new density."""
    density = st.session_state.density
    st.session_state.material = next(
        (m.name for m in MATERIALS.values() if math.isclose(m.density, density, abs_tol=0.005)),
        CUSTOM)


st.set_page_config(page_title="Cheese Moon tides", layout="wide")

# Starting values go through session state rather than each widget's value=,
# so that the two callbacks above can move one widget when the other changes.
st.session_state.setdefault("material", "cheese")
st.session_state.setdefault("density", MATERIALS["cheese"].density)
st.session_state.setdefault("latitude", THE_BATTERY.latitude)
st.session_state.setdefault("days", 15)
st.session_state.setdefault("hour", 0)

with st.sidebar:
    st.header("Controls")
    st.selectbox("Moon material", [*MATERIALS, CUSTOM], format_func=describe,
                 key="material", on_change=material_chosen)
    st.slider("Moon density (g/cm³)", 0.0, 8.0, step=0.01,
              key="density", on_change=density_moved)
    squeeze_line = st.empty()       # filled in once the Moon is built, below
    st.slider("Latitude (° north)", -90.0, 90.0, step=0.1, format="%.1f°", key="latitude",
              help=f"Starts at The Battery, New York ({THE_BATTERY.latitude}°N).")
    days = st.slider("Time window (days)", 1, 60, key="days")
    # The scrubber's range follows the time window, one step per hour, and changing
    # its range makes Streamlit treat it as a new widget that starts again at 0.
    # Writing the value back keeps it where it was, pulled back to the end of the
    # window if the window just got shorter.
    st.session_state.hour = min(st.session_state.hour, days * 24 - 1)
    hour = st.slider("Hours since new Moon", 0, days * 24 - 1, key="hour",
                     help="Moves the comparison view through time, and the red line on the "
                          "tide-over-time plot with it. Hour 0 is a new Moon: "
                          "the Moon and the Sun pull in line, so it is a spring tide.")

material, density, latitude = (st.session_state.material, st.session_state.density,
                               st.session_state.latitude)

# A named material keeps its own label and colour; a custom density gets made up ones.
moon = material if material in MATERIALS else density
system = TideSystem.with_moon(moon)
squeeze_line.caption(squeeze(system.moon))
site = Site(latitude_label(latitude), latitude, THE_BATTERY.longitude)
mine, real = readouts(system, site), readouts(REAL, site)
# readouts() hands back one of the two periods it was given, so this is exact.
sun_leads = mine["dominant_period"] == system.s2_period

st.title("What if the Moon were made of cheese?")
st.subheader(system.moon.material.headline)

for cell, (label, show, tooltip) in zip([*st.columns(3), *st.columns(3)], READOUTS):
    flipped = sun_leads and label == DOMINANT
    cell.metric(f":orange[**{label}**]" if flipped else label, show(mine),
                delta=f"real Moon: {show(real)}", delta_color="off", delta_arrow="off",
                border=True, help=tooltip)
st.caption(f"Equilibrium tide at {site.name}. The ranges and the dominant period are "
           f"measured over a month of it, whatever the time window.")
if sun_leads:
    # Two lunar half-days come to 24.84 h, so with the real Moon each day's high
    # water comes about 50 minutes later than the day before.
    later = (2 * REAL.m2_period - 24) * 60
    smaller = "no tide at all" if system.force_ratio == 0 else "the smaller tide"
    st.warning(f"**The Sun has taken over.** Your Moon raises {smaller}, so high water "
               f"keeps the Sun's time: it comes every {system.s2_period:.2f} hours, at "
               f"roughly the same clock times from day to day, instead of every "
               f"{REAL.m2_period:.2f} hours and about {later:.0f} minutes later each day, "
               f"as with the real Moon.", icon=":material/wb_sunny:")

st.header("The real Moon against yours")
animated = st.toggle("Play as an animation", key="animate",
                     help="Plays the view an hour a frame instead of one moment at a time. Each "
                          "Moon and latitude takes a little while to draw the first time, so "
                          "it's quickest to choose them first and then switch this on.")
if animated:
    shown = min(days, ANIMATED_DAYS)
    with st.spinner(f"Drawing {shown * 24} frames, an hour each…"):
        gif = animation(moon, latitude, shown)
    st.image(gif, width="stretch")
    window = f" of the {days}-day time window" if days > shown else ""
    st.caption(f"The first {shown} days{window}, an hour a frame. The **Hours since new Moon** "
               f"slider still moves the red line in the tide-over-time plot below.")
else:
    st.caption("Scrub through time with the **Hours since new Moon** slider in the sidebar, "
               "or switch on **Play as an animation**.")
    # A plain Figure rather than pyplot (see build_figure), one frame per hour, and a
    # scale that stays fixed as the latitude changes, so a smaller bulge on screen is
    # always a smaller tide.
    fig, update, _ = build_figure(REAL, system, site, days, step=1.0, scale=fixed_scale(REAL),
                                  fig=Figure(figsize=FIGSIZE))
    update(hour)
    st.pyplot(fig)

st.header("Tide over time")
parts = st.checkbox("Show lunar and solar parts separately", key="parts",
                    help="Splits your Moon's tide into the part the Moon raises and the part "
                         "the Sun raises. Both panels share one height scale.")
fig = draw_time_series(REAL, system, site, days, parts=parts, hour=hour,
                       fig=Figure(figsize=PARTS_FIGSIZE if parts else SERIES_FIGSIZE))
st.pyplot(fig)
if parts:
    # The lunar part scales with the Moon's mass and the solar part does not, so
    # they are equal where the force ratio (about 2.2 for rock) has come down to 1.
    crossover = MATERIALS["rock"].density / REAL.force_ratio
    st.caption(f"The Sun's part is the bigger one for any Moon less dense than "
               f"{crossover:.2f} g/cm³. Yours is {density:.2f} g/cm³, so the "
               f"{'Sun' if system.force_ratio < 1 else 'Moon'} wins.")

st.header("At the real coast")
st.markdown("Everything above is the **equilibrium tide**: an ocean that covers the whole Earth "
            "and rises the instant it is pulled. The real tide at The Battery is about four "
            "times bigger, because New York Harbour and the shelf in front of it resonate, and "
            "the resonance boosts the Moon's 12.42-hour rhythm more than the Sun's 12.00-hour "
            "one. That cuts both ways for a lighter Moon: more of its tide is the Sun's, so the "
            "whole tide gains less from the coast, but what the Moon does raise is boosted "
            "more, so the Sun has a harder time taking over.")
st.caption(f"This section is always at {THE_BATTERY.name}, whatever the latitude slider says: "
           f"the resonance and the measured tides belong to this harbour.")

table, harbour = the_battery()
coast = at_the_coast(system, harbour, table, THE_BATTERY)
real_coast = at_the_coast(REAL, harbour, table, THE_BATTERY)

figure_cell, table_cell = st.columns([1, 1.2], gap="medium")
with figure_cell:
    st.pyplot(draw_admittance(harbour, table.admittances(), table.speeds, system,
                              fig=Figure(figsize=ADMITTANCE_FIGSIZE)))
    st.caption(f"Each dot is one of NOAA's tides at The Battery, divided by the equilibrium "
               f"tide's height for it. The curve is one damped oscillator, fitted to "
               f"{' and '.join(FIT_ON)} only and tested on the other seven: it rings at "
               f"{harbour.resonant_period:.2f} hours with Q = {harbour.q:.1f}.")

with table_cell:
    lines = ["| | Moon's tide | Sun's tide | Spring / neap range | Spring range vs today's | "
             "High water every |", "|---|---|---|---|---|---|"]
    for model, (label, _) in COAST_ROWS.items():
        tides = coast[model]
        spring, neap = ranges(tides)
        today, _ = ranges(real_coast[model])
        period = system.m2_period if tides["moon"] > tides["sun"] else system.s2_period
        lines.append(f"| **{label}** | {tides['moon']:.2f}{NBSP}m | {tides['sun']:.2f}{NBSP}m | "
                     f"{spring:.2f}{NBSP}/{NBSP}{neap:.2f}{NBSP}m | {spring / today:.0%} | "
                     f"{period:.2f}{NBSP}h |")
    st.markdown("\n".join(lines))

    # The lunar tide grows in step with the Moon's density and the solar tide doesn't,
    # so the two are equal where the real Moon's lunar-to-solar ratio has come down to 1.
    rock = MATERIALS["rock"].density
    crossover = {model: rock * tides["sun"] / tides["moon"] for model, tides in real_coast.items()}
    st.markdown("The Sun's tide is the bigger one for any Moon less dense than " + ", ".join(
        f"**{crossover[model]:.2f} g/cm³** {phrase}" for model, (_, phrase) in COAST_ROWS.items())
        + ".")
    wins = {phrase: coast[model]["moon"] > coast[model]["sun"]
            for model, (_, phrase) in COAST_ROWS.items()}
    if all(wins.values()):
        verdict = "its tide beats the Sun's every way"
    elif not any(wins.values()):
        verdict = "the Sun's tide is the bigger one every way"
    else:
        verdict = ("its tide beats the Sun's " + " and ".join(p for p, won in wins.items() if won)
                   + ", but loses " + " and ".join(p for p, won in wins.items() if not won))
    st.markdown(f"Yours is {density:.2f} g/cm³, so {verdict}.")

with st.expander("How the three rows are worked out, and how far to trust them"):
    st.markdown(f"""
- **Equilibrium**: this simulator's model, with no coast at all. Each body's
  twice-daily tide is 0.75 k cos² latitude high, k being its tide scale.
- **Fitted resonance**: both of those, amplified by a damped, driven oscillator,
  gain(ω) = 1 / √((1 − (ω/ω₀)²)² + (ω/Qω₀)²). It is fitted exactly to the two biggest lunar
  tides, M2 and N2, giving a resonant period of {harbour.resonant_period:.2f} h and
  Q = {harbour.q:.1f}. The equilibrium heights come from the Cartwright & Edden (1973) tables.
- **NOAA measured**: NOAA's M2 at The Battery times your Moon's mass
  (as a fraction of the real Moon's), and NOAA's S2 as it is. A coast's response to each
  frequency is in proportion to how hard it is pushed, so this needs no model of the harbour
  at all, only that proportion.

**The test.** Seven tides were held out of the fit. The resonance predicts the four lunar
ones to within about 30% and the Sun's T2 to within 14%, but it overshoots the Sun's S2 by
79% and K2 by 69%. Part of the
reason is in the data: T2 and S2 are only one cycle a *year* apart, yet S2 is amplified 2.0
times and T2 3.1 times. A resonance sharp enough to split them that far (a Q of about 350)
would amplify both of them over a hundred times, so no harbour does this. Something acting
at exactly two cycles per solar day holds S2 down. The likeliest cause is the radiational tide,
raised by the daily heating of the air and sea rather than by gravity. That is why the fit
leaves S2 out, and why the measured row is the one to believe for the Sun's tide.

**The limits.** One oscillator is a crude stand-in for a real harbour: it accounts for only
about a third of the delay NOAA measures between the peaks of N2, M2 and S2. The model puts
the Moon and the Sun on the equator, so its equilibrium M2 is about 10% bigger than
Cartwright and Edden's, and the resonance row inherits that. The measured row assumes the
harbour would answer a weaker tide in the same proportion, which friction in shallow water
bends a little.
""")

st.divider()
st.caption("**Data and sources.** Water levels and harmonic constants: NOAA CO-OPS station "
           "8518750, The Battery, NY. Equilibrium amplitudes: Cartwright and Edden (1973). "
           "Physical constants: NASA's Earth, Moon and Sun fact sheets and CODATA 2022. "
           "Strengths: Schultz (1995) for basalt, Ak and Gunasekaran (1992) for Cheddar, "
           "Petrovic (2003) for ice and Obayi et al. (2016) for iron. The "
           "full works cited, in MLA style, is `docs/sources/works_cited.md` in the project "
           "repository, and `data/README.md` describes every data file.")
