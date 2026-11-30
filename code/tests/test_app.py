"""Run app.py through Streamlit's own test harness, so CI catches a Streamlit
install or version problem as well as a broken app."""
import re

import pytest
from pytest import approx
from streamlit.testing.v1 import AppTest

from analysis import at_the_coast, ranges, readouts
from objects import MATERIALS, ROOT, THE_BATTERY, Basin, HarmonicTable, Site, TideSystem

LABELS = ["Moon mass vs real", "Lunar/solar tidal force ratio", "Dominant period",
          "Spring / neap range", "Orbital period", "Surface gravity"]


def run_app(material=None, **sliders):
    """Start the app, pick a material if given, then move sliders by key."""
    at = AppTest.from_file(str(ROOT / "app.py"))      # app.py stays at the top of the repo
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


def squeeze_line(at):
    """The line under the density slider (task 4.1)."""
    return next(c.value for c in at.sidebar.caption if c.value.startswith("Centre:"))


def test_squeeze_line_compares_the_centre_with_the_materials_strength():
    cheese = squeeze_line(run_app())
    assert cheese.startswith("Centre: **0.51 GPa**, 7,300× what cheese can take.")
    assert cheese.endswith("the real one's centre is 18× past rock's.")
    assert squeeze_line(run_app(material="rock")) == (
        "Centre: **4.71 GPa**, 18× what rock can take. "
        "Moons this big are held up by pressure, not strength.")


def test_squeeze_line_follows_the_density_slider():
    assert squeeze_line(run_app(density=2.00)) == (
        "Centre: **1.69 GPa** (the real Moon's: 4.71 GPa).")       # custom: no strength known
    assert squeeze_line(run_app(material="none")) == "Centre: no mass, so no pressure."
    assert "150× what iron can take" in squeeze_line(run_app(material="iron"))


def test_comparison_view_is_drawn():
    at = run_app(material="iron", latitude=0.0, hour=200)
    assert len(figures(at)) == 3                # it, the time series, the coast's resonance
    assert at.header[0].value == "The real Moon against yours"


def test_comparison_view_can_play_as_an_animation():
    at = run_app(days=2)
    assert at.toggle(key="animate").value is False          # off, so the page loads fast
    at.toggle(key="animate").set_value(True).run(timeout=60)  # drawing 48 frames beats the 3 s default on CI
    assert not at.exception
    assert len(figures(at)) == 3                # the GIF takes the still figure's place
    assert any(c.value.startswith("The first 2 days, an hour a frame.") for c in at.caption)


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
    assert len(figures(at)) == 3
    assert crossover_caption(at) is None


def test_parts_caption_says_which_body_wins():
    at = run_app(density=3.34)
    at.checkbox(key="parts").check().run()
    assert not at.exception
    assert len(figures(at)) == 3                # the parts are a second panel, not another figure
    crossover = MATERIALS["rock"].density / TideSystem.with_moon("rock").force_ratio
    assert f"less dense than {crossover:.2f} g/cm³" in crossover_caption(at)
    assert crossover_caption(at).endswith("3.34 g/cm³, so the Moon wins.")

    at.selectbox(key="material").set_value("cheese").run()
    assert at.checkbox(key="parts").value is True    # still ticked after the Moon changes
    assert crossover_caption(at).endswith("1.10 g/cm³, so the Sun wins.")


def coast_table(at):
    """The rows of the at-the-coast table, as lists of cells, header row left out."""
    text = next(m.value for m in at.markdown if m.value.startswith("| | Moon's tide"))
    rows = [line.strip("|").split("|") for line in text.replace("\u00a0", " ").splitlines()[2:]]
    return [[cell.strip() for cell in row] for row in rows]


def coast_verdict(at):
    return next(m.value for m in at.markdown if m.value.startswith("Yours is"))


def test_coast_table_gives_the_chosen_moons_tide_three_ways():
    at = run_app()
    assert at.header[2].value == "At the real coast"
    cheese = at_the_coast(TideSystem.with_moon("cheese"), Basin.at_the_battery(),
                          HarmonicTable.load(), THE_BATTERY)
    rows = coast_table(at)
    assert [row[0] for row in rows] == ["**Equilibrium**", "**Fitted resonance**", "**NOAA measured**"]
    for row, tides in zip(rows, cheese.values()):
        assert row[1:3] == [f"{tides['moon']:.2f} m", f"{tides['sun']:.2f} m"]
        assert row[3] == "{:.2f} / {:.2f} m".format(*ranges(tides))
    # The plan's prediction: the resonance shrinks a cheese Moon's range below the
    # equilibrium tide's 54% of today's, and the measured tides shrink it further.
    assert [row[4] for row in rows] == ["54%", "50%", "44%"]


def test_a_cheese_moon_only_loses_to_the_sun_without_the_harbour():
    at = run_app()
    assert [row[5] for row in coast_table(at)] == ["12.00 h", "12.00 h", "12.42 h"]
    assert coast_verdict(at) == ("Yours is 1.10 g/cm³, so its tide beats the Sun's on NOAA's "
                                 "measured tides, but loses in the equilibrium tide and with "
                                 "the fitted resonance.")


@pytest.mark.parametrize("name, verdict", [
    ("rock", "its tide beats the Sun's every way"),
    ("none", "the Sun's tide is the bigger one every way"),
])
def test_coast_verdict_when_every_row_agrees(name, verdict):
    at = run_app(material=name)
    assert coast_verdict(at).endswith(verdict + ".")


def test_real_moon_is_all_of_todays_range_at_the_coast():
    assert [row[4] for row in coast_table(run_app(material="rock"))] == ["100%"] * 3


def test_coast_section_stays_at_the_battery_whatever_the_latitude():
    assert coast_table(run_app(latitude=0.0)) == coast_table(run_app())


def test_coast_crossover_densities():
    text = next(m.value for m in run_app().markdown if m.value.startswith("The Sun's tide is"))
    assert "**1.54 g/cm³** in the equilibrium tide" in text      # same as the parts caption's
    assert "**1.12 g/cm³** with the fitted resonance" in text
    assert "**0.64 g/cm³** on NOAA's measured tides" in text


def test_app_names_its_sources():
    footer = next(c.value for c in run_app().caption if c.value.startswith("**Data and sources.**"))
    assert "NOAA CO-OPS station 8518750" in footer and "docs/sources/works_cited.md" in footer
