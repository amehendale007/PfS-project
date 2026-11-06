"""Interactive cheese-Moon tide simulator.

Interface only: widgets in, numbers out, and every number comes from
objects.py or analysis.py. Run it with

    streamlit run app.py

The four controls (plan of work, task 2.1) are in the sidebar. The material
dropdown and the density slider set the same quantity, so they follow one rule:
choosing a material moves the slider to its density, and moving the slider
relabels the Moon as whichever material has that density, or "custom" if none does.
"""
import math

import numpy as np
import streamlit as st

from analysis import spring_neap
from objects import MATERIALS, THE_BATTERY, Site, TideSystem

CUSTOM = "custom"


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


def latitude_label(latitude):
    """40.7 -> "40.7°N", -33.9 -> "33.9°S"."""
    return f"{abs(latitude):.1f}°{'N' if latitude >= 0 else 'S'}"


# Starting values go through session state rather than each widget's value=,
# so that the two callbacks above can move one widget when the other changes.
st.session_state.setdefault("material", "cheese")
st.session_state.setdefault("density", MATERIALS["cheese"].density)
st.session_state.setdefault("latitude", THE_BATTERY.latitude)
st.session_state.setdefault("days", 15)

with st.sidebar:
    st.header("Controls")
    st.selectbox("Moon material", [*MATERIALS, CUSTOM], format_func=describe,
                 key="material", on_change=material_chosen)
    st.slider("Moon density (g/cm³)", 0.0, 8.0, step=0.01,
              key="density", on_change=density_moved)
    st.slider("Latitude (° north)", -90.0, 90.0, step=0.1, format="%.1f°", key="latitude",
              help=f"Starts at The Battery, New York ({THE_BATTERY.latitude}°N).")
    st.slider("Time window (days)", 1, 60, key="days")

material, density = st.session_state.material, st.session_state.density
latitude, days = st.session_state.latitude, st.session_state.days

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
