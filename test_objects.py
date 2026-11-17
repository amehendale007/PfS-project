"""Tests for the tide model, the data loaders and the shape of the tide.

Expected values come from the working real-Moon run and the proposal's validation
targets, so a failure here means the physics or the data has changed.

Run: pytest -q
"""
from pathlib import Path

import numpy as np
import pytest
from pytest import approx

from analysis import dominant_period
from objects import THE_BATTERY, HarmonicTable, Moon, Observations, Site, TideSystem

HERE = Path(__file__).parent


@pytest.fixture(scope="module")
def observations():
    return Observations.load(HERE / "data" / "battery_hourly_2024.csv")


@pytest.fixture(scope="module")
def harcon():
    return HarmonicTable.load(HERE / "data" / "battery_harcon.csv")


def tide_range(system, site, hours=30 * 24):
    """Highest minus lowest tide (m) at a site over a span of hours."""
    h = system.tide_at(site, np.arange(hours, dtype=float))
    return h.max() - h.min()


# The four proposal checks

def test_force_ratio_matches_published():
    assert TideSystem.with_moon("rock").force_ratio == approx(2.2, rel=0.05)


def test_m2_period():
    assert TideSystem.with_moon("rock").m2_period == approx(12.42, abs=0.01)


def test_spring_neap_cycle():
    assert TideSystem.with_moon("rock").spring_neap_days == approx(14.77, abs=0.01)


def test_massless_moon_gives_solar_day():
    assert TideSystem.with_moon("none").s2_period == approx(12.00, abs=0.001)


# The physics that makes the cheese result true

def test_cheese_is_one_third_of_rock():
    assert Moon.of("cheese").mass_fraction == approx(1.10 / 3.34, rel=1e-6)


def test_cheese_moon_loses_to_the_sun():
    assert TideSystem.with_moon("cheese").force_ratio < 1 < TideSystem.with_moon("rock").force_ratio


def test_tide_scales_linearly_with_mass():
    assert Moon.from_density(2.0).tide_scale == approx(2 * Moon.from_density(1.0).tide_scale)


def test_lighter_moon_orbits_slower():
    assert Moon.of("cheese").period_days > Moon.of("rock").period_days


def test_massless_moon_raises_no_tide():
    assert Moon.of("none").tide_scale == 0


# The data loaders

def test_observations_are_complete(observations):
    levels = observations.levels
    assert len(levels) == 8784
    assert not np.isnan(levels).any()
    assert -2 < levels.min() and levels.max() < 2


def test_observed_dominant_period_is_m2(observations):
    assert dominant_period(observations.levels) == approx(12.42, abs=0.05)


def test_harcon_m2_amplitude(harcon):
    assert harcon.amplitudes["M2"] == approx(0.671, abs=0.001)


def test_harcon_has_37_constituents(harcon):
    assert len(harcon.amplitudes) == 37


# The shape of the tide

def test_two_high_tides_per_day():
    h = TideSystem.with_moon("rock").tide_at(THE_BATTERY, np.arange(10 * 24, dtype=float))
    maxima = np.sum((h[1:-1] > h[:-2]) & (h[1:-1] >= h[2:]))
    assert 19 <= maxima <= 20


def test_profile_closes():
    _, heights = TideSystem.with_moon("rock").ocean.profile(t_hours=0.0)
    assert heights[0] == approx(heights[-1])


def test_equator_range_exceeds_pole():
    rock = TideSystem.with_moon("rock")
    assert tide_range(rock, Site("equator", 0.0, 0.0)) > tide_range(rock, Site("pole", 80.0, 0.0))
