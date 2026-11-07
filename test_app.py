"""Run app.py through Streamlit's own test harness, so CI catches a Streamlit
install or version problem as well as a broken app."""
import numpy as np
import pytest
from pytest import approx
from streamlit.testing.v1 import AppTest

from analysis import spring_neap
from objects import MATERIALS, THE_BATTERY, Site, TideSystem


def run_app(material=None, **sliders):
    """Start the app, pick a material if given, then move sliders by key."""
    at = AppTest.from_file("app.py")
    at.run()
    if material is not None:
        at.selectbox(key="material").set_value(material).run()
    for key, value in sliders.items():
        at.slider(key=key).set_value(value).run()
    assert not at.exception
    return at


def readout(at, label):
    """The number shown in the metric with this label."""
    value = next(m.value for m in at.metric if m.label == label)
    return float(value.split()[0])


def figures(at):
    """The figures st.pyplot drew. AppTest calls them "imgs" in Streamlit 1.58 and
    "image" in 1.65 (the version CI installs), so look for either."""
    return [e for e in at.main if getattr(e, "type", None) in ("imgs", "image")]


def daily_ranges(at):
    return readout(at, "Largest daily tide range"), readout(at, "Smallest daily tide range")


def test_app_starts_on_a_cheese_moon_at_the_battery():
    at = run_app()
    assert at.selectbox(key="material").value == "cheese"
    assert at.slider(key="density").value == approx(1.10)
    assert at.slider(key="latitude").value == approx(THE_BATTERY.latitude)
    assert at.slider(key="days").value == 15
    assert readout(at, "Lunar/solar tidal force ratio") == approx(
        TideSystem.with_moon("cheese").force_ratio, abs=0.005)


def test_slider_moves_the_force_ratio():
    cheese = readout(run_app(), "Lunar/solar tidal force ratio")
    rock = readout(run_app(density=3.34), "Lunar/solar tidal force ratio")
    assert rock == approx(TideSystem.with_moon("rock").force_ratio, abs=0.005)
    assert cheese < 1 < rock


@pytest.mark.parametrize("name", list(MATERIALS))
def test_choosing_a_material_sets_the_density_slider(name):
    at = run_app(material=name)
    assert at.slider(key="density").value == approx(MATERIALS[name].density)
    assert readout(at, "Lunar/solar tidal force ratio") == approx(
        TideSystem.with_moon(name).force_ratio, abs=0.005)


def test_moving_the_density_slider_makes_the_moon_custom():
    at = run_app(density=2.00)
    assert at.selectbox(key="material").value == "custom"
    assert "2.00 g/cm³" in at.subheader[0].value


def test_density_slider_landing_on_a_material_takes_its_name():
    at = run_app(material="iron", density=3.34)
    assert at.selectbox(key="material").value == "rock"


def test_choosing_custom_leaves_the_density_alone():
    at = run_app(density=2.50)
    at.selectbox(key="material").set_value("custom").run()
    assert at.slider(key="density").value == approx(2.50)


def test_range_shown_matches_the_model_at_any_latitude():
    at = run_app(latitude=-33.9, days=20)
    site = Site("", -33.9, THE_BATTERY.longitude)
    tide = TideSystem.with_moon("cheese").tide_at(site, np.arange(20 * 24, dtype=float))
    assert daily_ranges(at) == approx(spring_neap(tide), abs=0.0005)


def test_tide_range_shrinks_towards_the_pole():
    equator, battery, near_pole = (daily_ranges(run_app(latitude=lat))[0] for lat in (0.0, 40.7, 80.0))
    assert equator > battery > near_pole
    assert daily_ranges(run_app(latitude=90.0)) == (0.0, 0.0)


def test_time_window_reaches_the_neap_tide():
    one_day = daily_ranges(run_app(days=1))
    two_weeks = daily_ranges(run_app(days=15))
    assert one_day[0] == one_day[1]
    assert two_weeks[1] < two_weeks[0]


def test_comparison_view_is_drawn():
    at = run_app(material="iron", latitude=0.0, hour=200)
    assert len(figures(at)) == 2                # it, then the time series
    assert at.header[0].value == "The real Moon against yours"


def test_scrubber_covers_the_time_window_hour_by_hour():
    at = run_app()
    assert at.slider(key="hour").value == 0
    assert at.slider(key="hour").max == 15 * 24 - 1


def test_scrubber_keeps_its_place_when_the_time_window_changes():
    at = run_app(hour=300, days=5)
    assert at.slider(key="hour").value == 5 * 24 - 1        # pulled back to the new end
    at.slider(key="days").set_value(30).run()
    assert at.slider(key="hour").value == 5 * 24 - 1        # and not reset when it grows
    assert at.slider(key="hour").max == 30 * 24 - 1


def crossover_caption(at):
    """The caption under the parts panel, or None while the parts are hidden."""
    return next((c.value for c in at.caption if "Sun's part is the bigger" in c.value), None)


def test_time_series_starts_without_the_parts():
    at = run_app()
    assert at.header[1].value == "Tide over time"
    assert at.checkbox(key="parts").value is False
    assert len(figures(at)) == 2
    assert crossover_caption(at) is None


def test_parts_caption_says_which_body_wins():
    at = run_app(density=3.34)
    at.checkbox(key="parts").check().run()
    assert not at.exception
    assert len(figures(at)) == 2                # the parts are a second panel, not a third figure
    crossover = MATERIALS["rock"].density / TideSystem.with_moon("rock").force_ratio
    assert f"less dense than {crossover:.2f} g/cm³" in crossover_caption(at)
    assert crossover_caption(at).endswith("3.34 g/cm³, so the Moon wins.")

    at.selectbox(key="material").set_value("cheese").run()
    assert at.checkbox(key="parts").value is True    # still ticked after the Moon changes
    assert crossover_caption(at).endswith("1.10 g/cm³, so the Sun wins.")
