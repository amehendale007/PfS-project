"""The readout numbers from analysis.py, checked against the model they measure."""
import numpy as np
import pytest
from pytest import approx

from analysis import MONTH_HOURS, dominant_period, readouts, stronger_period
from objects import MATERIALS, THE_BATTERY, Site, TideSystem


def test_real_moon_readouts_at_the_battery():
    r = readouts(TideSystem.with_moon("rock"), THE_BATTERY)
    assert r["mass_fraction"] == approx(1.0)
    assert r["force_ratio"] == approx(2.17, abs=0.005)
    assert r["dominant_period"] == approx(12.42, abs=0.005)
    assert (r["spring_range"], r["neap_range"]) == approx((0.448, 0.165), abs=0.0005)
    assert r["orbital_period"] == approx(27.322, abs=0.0005)
    assert r["surface_gravity"] == approx(1.62, abs=0.005)


def test_cheese_moon_tide_keeps_the_suns_time():
    cheese = readouts(TideSystem.with_moon("cheese"), THE_BATTERY)
    rock = readouts(TideSystem.with_moon("rock"), THE_BATTERY)
    assert cheese["dominant_period"] == approx(12.00, abs=0.001)
    assert cheese["orbital_period"] > rock["orbital_period"]     # Kepler: lighter, slower
    assert cheese["spring_range"] < rock["spring_range"]


def test_massless_moon_leaves_only_the_solar_tide():
    r = readouts(TideSystem.with_moon("none"), THE_BATTERY)
    assert r["dominant_period"] == approx(12.00, abs=0.001)
    assert r["spring_range"] == approx(r["neap_range"], abs=1e-5)   # no spring-neap cycle
    assert r["surface_gravity"] == 0


def test_dominant_period_flips_exactly_where_the_sun_takes_over():
    # Every stop on the app's density slider. An FFT of the same month gets 1.53 wrong.
    for density in np.round(np.arange(0, 8.001, 0.01), 2):
        system = TideSystem.with_moon(float(density))
        sun_leads = readouts(system, THE_BATTERY)["dominant_period"] == system.s2_period
        assert sun_leads == (system.force_ratio < 1), density


@pytest.mark.parametrize("name", list(MATERIALS))
def test_fit_agrees_with_the_fft_away_from_the_crossover(name):
    system = TideSystem.with_moon(name)
    t = np.arange(MONTH_HOURS, dtype=float)
    heights = system.tide_at(THE_BATTERY, t)
    assert stronger_period(t, heights, [system.m2_period, system.s2_period]) == approx(
        dominant_period(heights), abs=0.01)


def test_ranges_shrink_towards_the_pole_but_the_period_stays():
    system = TideSystem.with_moon("rock")
    r = [readouts(system, Site("", lat, THE_BATTERY.longitude)) for lat in (0.0, 40.7, 80.0)]
    assert r[0]["spring_range"] > r[1]["spring_range"] > r[2]["spring_range"]
    assert r[0]["dominant_period"] == r[1]["dominant_period"] == r[2]["dominant_period"]


def test_no_dominant_period_at_the_pole():
    # Every body sits on the equator in this model, so the tide at a pole never moves.
    r = readouts(TideSystem.with_moon("rock"), Site("North Pole", 90.0, 0.0))
    assert r["dominant_period"] is None
    assert r["spring_range"] == approx(0) and r["neap_range"] == approx(0)


def test_month_takes_in_a_spring_and_a_neap_tide_for_any_moon():
    slowest = TideSystem.with_moon("none")              # lighter Moons orbit more slowly
    assert (MONTH_HOURS // 24) > slowest.spring_neap_days
