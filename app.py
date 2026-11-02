"""Interactive cheese-Moon tide simulator.

Interface only: widgets in, numbers out, and every number comes from
objects.py. Run it with

    streamlit run app.py

This is the week 1 spike: one density slider and one number.
"""
import streamlit as st

from objects import MATERIALS, TideSystem

st.title("What if the Moon were made of cheese?")

density = st.slider("Moon density (g/cm³)", 0.0, 8.0, MATERIALS["cheese"].density, 0.01,
                    key="density")
system = TideSystem.with_moon(density)

st.metric("Lunar/solar tidal force ratio", f"{system.force_ratio:.2f}")
