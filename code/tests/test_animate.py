"""Tests for build_figure, the drawing code that animate.py and app.py share."""
import io

import numpy as np
import pytest
from matplotlib.figure import Figure
from matplotlib.patches import Polygon
from PIL import Image
from pytest import approx

from animate import FIGSIZE, build_figure, draw_time_series, fixed_scale, latitude_label, render_gif
from objects import THE_BATTERY, Site, TideSystem

REAL = TideSystem.with_moon("rock")


def site_at(latitude):
    return Site(latitude_label(latitude), latitude, THE_BATTERY.longitude)


def draw(moon="cheese", latitude=THE_BATTERY.latitude, hour=0, days=2, scale=None):
    """Real Moon against this one, drawn at one hour; returns (fig, t)."""
    fig, update, t = build_figure(REAL, TideSystem.with_moon(moon), site_at(latitude), days,
                                  scale=scale, fig=Figure(figsize=FIGSIZE))
    update(hour)
    return fig, t


def ocean_reach(fig, panel):
    """How far the drawn ocean sticks out from the Earth's centre, in Earth radii.
    Panel 0 is the real Moon, panel 1 the other one."""
    ocean = next(p for p in fig.axes[panel].patches if isinstance(p, Polygon))
    return np.hypot(*ocean.get_xy().T).max()


def readouts(fig):
    return [text.get_text() for ax in fig.axes[:2] for text in ax.texts
            if text.get_text().startswith("tide at")]


def test_latitude_label():
    assert [latitude_label(x) for x in (40.7, -33.9, 0.0)] == ["40.7°N", "33.9°S", "0.0°N"]


def test_one_frame_per_hour():
    _, t = draw(days=3)
    assert len(t) == 72 and t[0] == 0 and t[-1] == 71


def test_gif_plays_every_frame_on_a_white_background():
    """The app's animation: one GIF frame per hour, looping, at 20 frames a second."""
    fig, update, t = build_figure(REAL, TideSystem.with_moon("cheese"), THE_BATTERY, 1,
                                  fig=Figure(figsize=FIGSIZE))
    gif = Image.open(io.BytesIO(render_gif(fig, update, len(t))))
    assert gif.format == "GIF" and gif.n_frames == len(t) == 24
    assert gif.info["loop"] == 0 and gif.info["duration"] == 50
    assert gif.size == (750, 540)                       # FIGSIZE at 75 dpi
    assert gif.convert("RGB").getpixel((2, 2)) == (255, 255, 255)


def test_readouts_give_the_tide_at_the_chosen_site():
    fig, _ = draw(latitude=-33.9, hour=50, days=3)
    site = site_at(-33.9)
    assert readouts(fig) == [
        f"tide at 33.9°S: {float(REAL.tide_at(site, 50.0)):+.3f} m",
        f"tide at 33.9°S: {float(TideSystem.with_moon('cheese').tide_at(site, 50.0)):+.3f} m"]


def test_both_panels_share_one_scale():
    """A heavier Moon's bulge is drawn bigger than the real one, a lighter Moon's smaller."""
    iron, _ = draw("iron")
    cheese, _ = draw("cheese")
    assert ocean_reach(iron, 1) > ocean_reach(iron, 0) == ocean_reach(cheese, 0) > ocean_reach(cheese, 1)


def test_fixed_scale_shows_the_bulge_growing_toward_the_equator():
    reach = [ocean_reach(draw(latitude=lat, scale=fixed_scale(REAL))[0], 0) for lat in (0.0, 40.7, 80.0)]
    assert reach[0] > reach[1] > reach[2]


def test_fixed_scale_matches_the_fitted_one_at_the_battery():
    """So the app at The Battery looks like the GIFs that animate.py renders."""
    fitted, _ = draw()
    fixed, _ = draw(scale=fixed_scale(REAL))
    assert ocean_reach(fixed, 0) == approx(ocean_reach(fitted, 0), rel=1e-3)


# The time series (app view 2): draw_time_series()

def series(name="cheese", site=THE_BATTERY, days=15, **kwargs):
    return draw_time_series(TideSystem.with_moon("rock"), TideSystem.with_moon(name), site, days,
                            fig=Figure(), **kwargs)


def curves(ax):
    """{legend label: (hours, heights)} for each data line on ax, skipping the hour marker."""
    return {line.get_label(): (np.asarray(line.get_xdata()) * 24, np.asarray(line.get_ydata()))
            for line in ax.get_lines() if not line.get_label().startswith("_")}


def test_time_series_draws_both_moons_tides():
    fig = series("iron", days=3)
    assert len(fig.axes) == 1
    lines = curves(fig.axes[0])
    assert set(lines) == {"rock Moon", "iron Moon"}
    for name in ("rock", "iron"):
        t, height = lines[f"{name} Moon"]
        assert t[0] == 0 and t[-1] == approx(3 * 24)
        assert height == approx(TideSystem.with_moon(name).tide_at(THE_BATTERY, t))


def test_parts_panel_splits_the_chosen_moons_tide():
    fig = series("cheese", parts=True)
    total_ax, parts_ax = fig.axes
    t, total = curves(total_ax)["cheese Moon"]
    split = curves(parts_ax)
    assert set(split) == {"lunar part", "solar part"}
    assert split["lunar part"][1] + split["solar part"][1] == approx(total)
    assert parts_ax.get_ylim() == total_ax.get_ylim()      # one height scale for both


@pytest.mark.parametrize("name, lunar_wins", [("iron", True), ("rock", True),
                                              ("cheese", False), ("ice", False), ("none", False)])
def test_lunar_and_solar_parts_cross_over_as_the_moon_gets_lighter(name, lunar_wins):
    """The project's answer, drawn: the Sun's part wins once the Moon is light enough."""
    split = curves(series(name, parts=True).axes[1])
    lunar, solar = (np.ptp(split[f"{part} part"][1]) for part in ("lunar", "solar"))
    assert (lunar > solar) == lunar_wins


def test_hour_is_marked_on_every_panel():
    fig = series(parts=True, hour=30)
    for ax in fig.axes:
        markers = [line for line in ax.get_lines() if line.get_label() == "_hour"]
        assert len(markers) == 1
        assert list(markers[0].get_xdata()) == approx([30 / 24, 30 / 24])
    assert not any(line.get_label() == "_hour" for line in series().axes[0].get_lines())


def test_height_axis_stays_put_as_the_moon_gets_lighter():
    """A smaller curve is a smaller tide: the axis does not zoom in on a cheese Moon."""
    limits = {name: series(name, days=d, parts=True).axes[0].get_ylim()
              for name, d in [("rock", 15), ("cheese", 3), ("ice", 30), ("none", 15)]}
    assert len(set(limits.values())) == 1
    assert series("iron").axes[0].get_ylim()[1] > limits["rock"][1]   # but grows for a heavier one


@pytest.mark.parametrize("latitude", [-60.0, 0.0, 40.7, 55.0, 70.0, 85.0, 90.0])
@pytest.mark.parametrize("name", ["iron", "rock", "cheese", "none"])
def test_every_curve_fits_on_the_axis(name, latitude):
    """Past about 55° a weaker tide sits *higher*, which an axis fitted to the
    strongest tide alone would cut off."""
    site = Site("", latitude, THE_BATTERY.longitude)
    for ax in series(name, site=site, days=30, parts=True).axes:
        low, high = ax.get_ylim()
        for _, height in curves(ax).values():
            assert low < height.min() and height.max() < high
