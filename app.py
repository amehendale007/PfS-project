"""Interactive cheese-Moon tide simulator.

Interface only: widgets in, figures and numbers out. Every number comes from
objects.py or analysis.py, and every drawing from animate.py. Run it with

    streamlit run app.py

The four controls (plan of work, task 2.1) are in the sidebar. The material
dropdown and the density slider set the same quantity, so they follow one rule:
choosing a material moves the slider to its density, and moving the slider
relabels the Moon as whichever material has that density, or "custom" if none does.

The comparison view (task 2.2) is animate.py's figure, real Moon on the left and
the chosen one on the right, with a slider to scrub through time.

The time series (task 2.3) plots the tide against time for both Moons. Its
checkbox adds a second panel that splits the chosen Moon's tide into its lunar
and solar parts: with a rock Moon the lunar part is the bigger, and as the
density comes down the two cross over and the Sun's part wins.
"""
import math

import numpy as np
import streamlit as st
from matplotlib.figure import Figure

from analysis import spring_neap
from animate import (FIGSIZE, PARTS_FIGSIZE, SERIES_FIGSIZE, build_figure, draw_time_series,
                     fixed_scale, latitude_label)
from objects import MATERIALS, THE_BATTERY, Site, TideSystem

CUSTOM = "custom"
REAL = TideSystem.with_moon("rock")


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
system = TideSystem.with_moon(material if material in MATERIALS else density)
site = Site(latitude_label(latitude), latitude, THE_BATTERY.longitude)
t = np.arange(days * 24, dtype=float)
largest, smallest = spring_neap(system.tide_at(site, t))

st.title("What if the Moon were made of cheese?")
st.subheader(system.moon.material.headline)

force, high, low = st.columns(3)
force.metric("Lunar/solar tidal force ratio", f"{system.force_ratio:.2f}")
high.metric("Largest daily tide range", f"{largest:.3f} m")
low.metric("Smallest daily tide range", f"{smallest:.3f} m")
st.caption(f"Equilibrium tide at {site.name}, over the first {days} "
           f"day{'s' if days > 1 else ''}.")

st.header("The real Moon against yours")
st.caption("Scrub through time with the **Hours since new Moon** slider in the sidebar.")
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
