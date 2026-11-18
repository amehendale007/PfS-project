"""When the tide comes (plan of work, task 3.3): the data's time zone, the astronomy that
carries NOAA's published phases to 2024, and M2's timing in the models against NOAA's."""
from datetime import datetime, timezone

import numpy as np
import pytest
from pytest import approx

from analysis import M2_SPEED, S2_SPEED, fit_constituents, hours_after, m2_phases
from objects import (DATA, THE_BATTERY, Basin, HarmonicTable, Observations, TideSystem,
                     m2_node_factor, mean_longitudes)

NEW_YEAR_2024 = datetime(2024, 1, 1, tzinfo=timezone.utc)
ECLIPSE = datetime(2024, 4, 8, 18, 17, tzinfo=timezone.utc)   # total solar eclipse, greatest


def angle_between(a, b):
    """Smallest difference between two angles in degrees, 0 to 180."""
    return abs((a - b + 180) % 360 - 180)


@pytest.fixture(scope="module")
def table():
    return HarmonicTable.load()


@pytest.fixture(scope="module")
def observed():
    return Observations.load()


@pytest.fixture(scope="module")
def predicted():
    return Observations.load(DATA / "battery_predictions_2024.csv", column="prediction_m")


@pytest.fixture(scope="module")
def phases(observed, predicted, table):
    return m2_phases(observed, predicted, table, TideSystem.on(observed.start),
                     Basin.at_the_battery(table))


def fitted(series, speed):
    """(amplitude, phase) of one tide in a year of hourly data."""
    return fit_constituents(np.arange(len(series), dtype=float), series,
                            [M2_SPEED, S2_SPEED])[speed]


# The astronomy, checked against the sky.

def test_mean_moon_and_sun_line_up_at_the_2024_eclipse():
    hour_angle, s, h, node = mean_longitudes(ECLIPSE)
    assert angle_between(s, h) < 2                # new Moon: the Moon in front of the Sun
    assert angle_between(h, node) < 5             # and an eclipse only happens near a node
    sky = TideSystem.on(ECLIPSE)
    assert angle_between(np.degrees(sky.moon.angle(0.0)), np.degrees(sky.sun.angle(0.0))) < 2


def test_m2_node_factor_over_the_18_6_year_cycle():
    f, u = np.array([m2_node_factor(n) for n in np.arange(0, 360, 0.5)]).T
    assert f.mean() == approx(1, abs=0.001)       # H is M2's long-run height
    assert (f.min(), f.max()) == approx((0.963, 1.038), abs=0.001)
    assert m2_node_factor(0) == approx((0.963, 0), abs=0.001)    # orbit tilted most: M2 weakest
    assert abs(u).max() == approx(2.14, abs=0.01)


def test_2024_is_near_the_weakest_m2_of_the_cycle(table, observed):
    # The Moon's orbit was tilted furthest from the equator in 2024-25 (a major
    # lunar standstill), so M2 was 3.6% below its long-run height. That is the gap
    # between NOAA's published 0.671 m and a fit to the 2024 data.
    amplitude, _ = table.expected_fit("M2", observed.start, len(observed.times))
    assert amplitude / table.amplitudes["M2"] == approx(0.964, abs=0.001)
    assert fitted(observed.levels, M2_SPEED)[0] == approx(amplitude, rel=0.005)


# The time zone and the datum.

def test_observations_and_prediction_start_at_midnight_utc(observed, predicted):
    assert observed.start == predicted.start == NEW_YEAR_2024
    assert len(predicted.levels) == len(observed.levels) == 8784


def test_both_series_are_about_mean_sea_level(observed, predicted):
    # NOAA predicts tides about the datum's mean sea level (1983-2001). The data sits
    # 0.20 m higher in 2024, which includes the sea-level rise since then.
    assert predicted.levels.mean() == approx(0, abs=0.01)
    assert observed.levels.mean() == approx(0.20, abs=0.01)


def test_s2_phase_needs_no_astronomy(table, observed):
    # S2's argument is 0 at every midnight UTC, so the fit should simply find NOAA's G.
    # Five hours off (local time) would put it 150 degrees out.
    assert angle_between(fitted(observed.levels, S2_SPEED)[1], table.phases_gmt["S2"]) < 2


def test_an_hour_off_would_show(observed):
    # The check below can tell: one row of shift moves M2's phase by 29 degrees.
    _, from_midnight = fitted(observed.levels, M2_SPEED)
    _, from_one_am = fitted(observed.levels[1:], M2_SPEED)
    assert angle_between(from_midnight - from_one_am, M2_SPEED) < 0.5


# M2's phase, five ways.

def test_noaas_prediction_agrees_with_the_astronomy(phases):
    # Two independent routes to the same number: NOAA's own prediction software,
    # and its published G carried to 2024 by mean_longitudes and m2_node_factor.
    assert angle_between(phases["predicted"], phases["published"]) < 0.3


def test_the_data_agrees_with_noaas_published_phase(phases):
    assert angle_between(phases["observed"], phases["published"]) < 0.5


def test_the_model_on_a_date_puts_m2_where_the_astronomy_does(phases):
    # The equilibrium tide is high when the Moon is overhead, so its phase is the
    # Moon's twice-daily argument at The Battery's longitude, with no lag.
    hour_angle, s, h, _ = mean_longitudes(NEW_YEAR_2024)
    v0 = 2 * hour_angle + 2 * h - 2 * s
    assert angle_between(phases["model"], -(v0 + 2 * THE_BATTERY.longitude)) < 0.5


def test_resonance_delays_m2_by_the_basins_lag(phases, table):
    basin = Basin.at_the_battery(table)
    delay = phases["resonance"] - phases["model"]
    assert angle_between(delay, float(basin.lag(M2_SPEED))) < 0.5


def test_high_water_comes_later_than_any_one_oscillator_can_make_it(phases, table):
    period = 360 / M2_SPEED
    observed = hours_after(phases["observed"], phases["model"], M2_SPEED)
    resonance = hours_after(phases["resonance"], phases["model"], M2_SPEED)
    assert observed == approx(7.95, abs=0.05)
    assert resonance == approx(5.12, abs=0.05)
    # A damped oscillator lags its push by less than half a cycle, 6.21 h at M2.
    lags = Basin.at_the_battery(table).lag(np.linspace(1, 60, 500))
    assert lags.max() < 180 and resonance < period / 2 < observed


def test_hours_after_wraps_round_one_period():
    assert hours_after(10, 350, 20) == approx(1)
    assert hours_after(350, 10, 20) == approx(17)


def test_expected_fit_knows_only_m2_and_s2(table):
    with pytest.raises(ValueError):
        table.expected_fit("N2", NEW_YEAR_2024, 24)
