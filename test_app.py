"""Run app.py through Streamlit's own test harness, so CI catches a Streamlit
install or version problem as well as a broken app."""
import re

import pytest
from pytest import approx
from streamlit.testing.v1 import AppTest

from analysis import readouts
from objects import MATERIALS, THE_BATTERY, Site, TideSystem

LABELS = ["Moon mass vs real", "Lunar/solar tidal force ratio", "Dominant period",
          "Spring / neap range", "Orbital period", "Surface gravity"]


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


def metric(at, label):
    """The readout whose label says this (the dominant period's label gets coloured)."""
    return next(m for m in at.metric if label in m.label)


def readout(at, label):
    """The first number the readout shows for the chosen Moon."""
    return float(re.findall(r"\d+\.\d+", metric(at, label).value)[0])


def figures(at):
    """The figures st.pyplot drew. AppTest calls them "imgs" in Streamlit 1.58 and
    "image" in 1.65 (the version CI installs), so look for either."""
    return [e for e in at.main if getattr(e, "type", None) in ("imgs", "image")]


def test_app_starts_on_a_cheese_moon_at_the_battery():
    at = run_app()
    assert at.selectbox(key="material").value == "cheese"
    assert at.slider(key="density").value == approx(1.10)
    assert at.slider(key="latitude").value == approx(THE_BATTERY.latitude)
    assert at.slider(key="days").value == 15
    assert readout(at, "Lunar/solar tidal force ratio") == approx(
        TideSystem.with_moon("cheese").force_ratio, abs=0.0005)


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


def test_readout_strip_puts_each_number_beside_the_real_moons():
    at = run_app(material="iron")
    assert [m.label for m in at.metric] == LABELS
    for m in at.metric:
        assert m.proto.delta.startswith("real Moon: ")
    at.selectbox(key="material").set_value("rock").run()
    for m in at.metric:                          # the real Moon against itself
        assert m.proto.delta == f"real Moon: {m.value}"


def test_ranges_shown_match_the_model_at_any_latitude():
    at = run_app(latitude=-33.9)
    numbers = readouts(TideSystem.with_moon("cheese"), Site("", -33.9, THE_BATTERY.longitude))
    assert metric(at, "Spring / neap range").value == (
        f"{numbers['spring_range']:.3f} / {numbers['neap_range']:.3f} m")


def test_tide_range_shrinks_towards_the_pole():
    equator, battery, near_pole = (readout(run_app(latitude=lat), "Spring / neap range")
                                   for lat in (0.0, 40.7, 80.0))
    assert equator > battery > near_pole
    at = run_app(latitude=90.0)
    assert metric(at, "Spring / neap range").value == "0.000 / 0.000 m"
    assert metric(at, "Dominant period").value == "—"       # no tide to time at the pole
    assert not at.warning


def test_readouts_do_not_depend_on_the_time_window():
    one_day, two_months = run_app(days=1), run_app(days=60)
    assert [m.value for m in one_day.metric] == [m.value for m in two_months.metric]


def test_real_moon_keeps_the_moons_time():
    at = run_app(material="rock")
    assert metric(at, "Dominant period").label == "Dominant period"
    assert metric(at, "Dominant period").value == "12.42 h"
    assert not at.warning


def test_dominant_period_flip_is_impossible_to_miss():
    at = run_app()                               # a cheese Moon
    assert metric(at, "Dominant period").label == ":orange[**Dominant period**]"
    assert metric(at, "Dominant period").value == "12.00 h"
    assert metric(at, "Dominant period").proto.delta == "real Moon: 12.42 h"
    banner = at.warning[0].value
    assert banner.startswith("**The Sun has taken over.** Your Moon raises the smaller tide")
    assert "every 12.00 hours" in banner and "every 12.42 hours" in banner
    assert "about 50 minutes later each day" in banner


def test_flip_comes_at_the_crossover_density():
    # 1.536 g/cm³: the same crossover the parts caption gives.
    below, above = run_app(density=1.53), run_app(density=1.54)
    assert metric(below, "Lunar/solar tidal force ratio").value == "0.996"
    assert metric(below, "Dominant period").value == "12.00 h" and below.warning
    assert metric(above, "Lunar/solar tidal force ratio").value == "1.003"
    assert metric(above, "Dominant period").value == "12.42 h" and not above.warning


def test_massless_moon_raises_no_tide_at_all():
    at = run_app(material="none")
    assert "Your Moon raises no tide at all" in at.warning[0].value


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
