"""Tests for build_figure, the drawing code that animate.py and app.py share."""
import numpy as np
from matplotlib.figure import Figure
from matplotlib.patches import Polygon
from pytest import approx

from animate import FIGSIZE, build_figure, fixed_scale, latitude_label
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
