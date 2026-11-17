"""The basin resonance (plan of work, task 3.2): the equilibrium amplitudes it is
measured against, the oscillator, its fit to The Battery, and what it predicts."""
import math

import numpy as np
import pytest
from pytest import approx

from analysis import at_the_coast, ranges, spring_neap
from objects import (CARTWRIGHT_EDDEN_H, FIT_ON, MATERIALS, THE_BATTERY, Basin, HarmonicTable,
                     TideSystem, equilibrium_amplitude)


@pytest.fixture(scope="module")
def table():
    return HarmonicTable.load()


@pytest.fixture(scope="module")
def harbour(table):
    return Basin.at_the_battery(table)


def test_equilibrium_amplitudes_are_cartwright_and_eddens():
    # The heights quoted for M2, S2, N2 and K2 at the equator, to the millimetre.
    for name, height in {"M2": 0.244, "S2": 0.114, "N2": 0.047, "K2": 0.031}.items():
        assert equilibrium_amplitude(name, 0.0) == approx(height, abs=0.0005)
    assert equilibrium_amplitude("M2", 90.0) == approx(0)


def test_published_table_agrees_with_this_models_force_ratio():
    # Two independent routes to the lunar/solar ratio: Cartwright and Edden's
    # harmonic expansion, and this simulator's masses and distances.
    ratio = equilibrium_amplitude("M2", 0) / equilibrium_amplitude("S2", 0)
    assert ratio == approx(TideSystem.with_moon("rock").force_ratio, rel=0.015)


def test_model_m2_is_ten_percent_high_because_its_moon_stays_on_the_equator():
    # The real Moon swings up to ~28 degrees either side of the equator, which moves
    # part of its twice-daily tide into once-daily tides: cos^4(23.44/2) of it is left.
    model = 0.75 * TideSystem.with_moon("rock").moon.tide_scale
    assert model / equilibrium_amplitude("M2", 0) == approx(
        1 / math.cos(math.radians(23.44 / 2))**4, rel=0.015)


def test_admittances_are_observed_over_equilibrium(table):
    a = table.admittances()
    assert set(a) == set(CARTWRIGHT_EDDEN_H)
    assert a["M2"] == approx(table.amplitudes["M2"] / equilibrium_amplitude("M2", 40.70))
    assert a["M2"] == approx(4.78, abs=0.005)
    assert a["S2"] == approx(1.96, abs=0.005)


def test_gain_is_one_for_a_steady_pull_and_q_at_resonance():
    basin = Basin(27.0, 8.0)
    assert basin.gain(0.0) == approx(1.0)
    assert basin.lag(0.0) == approx(0.0)
    assert basin.gain(27.0) == approx(8.0)
    assert basin.lag(27.0) == approx(90.0)
    assert basin.lag(200.0) == approx(180.0, abs=1.0)
    assert basin.resonant_period == approx(360 / 27.0)


def test_fit_through_two_points_recovers_the_basin():
    truth = Basin(26.0, 12.0)
    fitted = Basin.through(28.4, float(truth.gain(28.4)), 29.0, float(truth.gain(29.0)))
    assert (fitted.resonant_speed, fitted.q) == approx((26.0, 12.0), rel=1e-9)


def test_fit_refuses_points_no_oscillator_passes_through():
    with pytest.raises(ValueError):
        Basin.through(28.0, 2.0, 29.0, 8.0)       # rising this steeply is out of reach


def test_the_battery_basin_passes_through_m2_and_n2(table, harbour):
    a = table.admittances()
    for name in FIT_ON:
        assert harbour.gain(table.speeds[name]) == approx(a[name], rel=1e-9)
    assert harbour.resonant_period == approx(13.48, abs=0.005)
    assert harbour.q == approx(9.86, abs=0.005)


def test_held_out_tides(table, harbour):
    """The numbers the README quotes: the lunar tides and T2 within about 30%,
    the S2 and K2 well over."""
    a = table.admittances()
    error = {n: harbour.gain(table.speeds[n]) / a[n] - 1 for n in a if n not in FIT_ON}
    assert {n: round(100 * e) for n, e in error.items()} == {
        "2N2": 16, "MU2": 30, "NU2": 11, "L2": -30, "T2": 14, "S2": 79, "K2": 69}


def test_t2_and_s2_are_too_close_for_a_resonance_to_split(table):
    # One cycle a year apart, yet NOAA has T2 amplified 1.59 times as much as S2.
    # Wherever a resonance sits, it needs a Q of about 350 to split them that far,
    # and any that does amplifies both of them more than a hundred times.
    a = table.admittances()
    observed = a["T2"] / a["S2"]
    assert observed == approx(1.59, abs=0.005)
    everywhere = np.linspace(28.0, 32.0, 40001)            # resonant speeds, degrees/hour

    def split(q):
        basin = Basin(everywhere, q)
        t2, s2 = basin.gain(table.speeds["T2"]), basin.gain(table.speeds["S2"])
        return np.maximum(t2 / s2, s2 / t2), np.minimum(t2, s2)

    ratio, _ = split(300.0)
    assert ratio.max() < observed
    ratio, weaker = split(1000.0)
    assert weaker[ratio >= observed].min() > 100


def test_resonance_moves_m2_over_s2_towards_noaas(table, harbour):
    coast = at_the_coast(TideSystem.with_moon("rock"), harbour, table, THE_BATTERY)
    ratio = {model: tides["moon"] / tides["sun"] for model, tides in coast.items()}
    assert ratio["equilibrium"] == approx(2.17, abs=0.005)
    assert ratio["resonance"] == approx(2.97, abs=0.005)
    assert ratio["measured"] == approx(5.24, abs=0.005)


def test_a_stiff_basin_gives_back_the_equilibrium_tide():
    system = TideSystem.with_moon("cheese")
    t = np.arange(0, 72, 0.5)
    stiff = Basin(1e12, 1.0)                      # resonates far above any tide
    assert stiff.tide_at(system, THE_BATTERY, t) == approx(system.tide_at(THE_BATTERY, t), abs=1e-9)


def test_resonant_tide_series_has_the_ranges_the_table_gives(harbour, table):
    # The time series (gain and lag applied to the model's output) and the
    # two-wave sum at_the_coast() reports have to agree.
    system = TideSystem.with_moon("rock")
    t = np.arange(0, 30 * 24, 1 / 12)              # five-minute steps for a month
    series = harbour.tide_at(system, THE_BATTERY, t)
    spring, _ = ranges(at_the_coast(system, harbour, table, THE_BATTERY)["resonance"])
    assert np.ptp(series) == approx(spring, rel=0.002)
    assert spring_neap(series[:len(t) // 288 * 288].reshape(-1, 12).mean(axis=1))[0] == approx(
        spring, rel=0.02)


def test_resonance_delays_the_tide(harbour):
    system = TideSystem.with_moon("rock")
    t = np.arange(0, 13, 0.01)
    first_high = t[np.argmax(system.tide_at(THE_BATTERY, t))]
    later_high = t[np.argmax(harbour.tide_at(system, THE_BATTERY, t))]
    assert later_high - first_high == approx(float(harbour.lag(360 / system.m2_period)) / 28.98, abs=0.4)


@pytest.mark.parametrize("model, share", [("equilibrium", 0.54), ("resonance", 0.50),
                                          ("measured", 0.44)])
def test_cheese_range_shrinks_more_at_the_coast(harbour, table, model, share):
    rows = {name: at_the_coast(TideSystem.with_moon(name), harbour, table, THE_BATTERY)[model]
            for name in ("rock", "cheese")}
    assert ranges(rows["cheese"])[0] / ranges(rows["rock"])[0] == approx(share, abs=0.005)


def test_measured_row_scales_the_lunar_tide_by_mass(harbour, table):
    for name in MATERIALS:
        system = TideSystem.with_moon(name)
        tides = at_the_coast(system, harbour, table, THE_BATTERY)["measured"]
        assert tides["moon"] == approx(table.amplitudes["M2"] * system.moon.mass_fraction)
        assert tides["sun"] == table.amplitudes["S2"]
