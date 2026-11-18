"""Could a cheese Moon hold itself up? (plan of work, task 4.1): the pressure at each
Moon's centre against the strength of what it is made of."""
import pytest
from pytest import approx

from objects import MATERIALS, Moon


def test_real_moon_is_squeezed_about_twenty_times_past_rocks_strength():
    # The plan's check: the real Moon fails a plain pressure-against-strength test too,
    # which is why the verdict is a ratio rather than a pass or a fail.
    rock = Moon.of("rock")
    assert rock.central_pressure == approx(4.71e9, rel=0.005)
    assert rock.crush_ratio == approx(17.7, abs=0.05)
    assert 10 < rock.crush_ratio < 30


def test_cheese_moon_is_squeezed_thousands_of_times_past_cheeses_strength():
    cheese = Moon.of("cheese")
    assert cheese.central_pressure == approx(0.511e9, rel=0.005)
    assert cheese.crush_ratio == approx(7300, rel=0.01)
    assert cheese.crush_ratio > 400 * Moon.of("rock").crush_ratio


def test_cheese_moons_centre_is_at_food_pressure_treatment_pressure():
    # Food is pressure-treated at about 400-600 MPa (Balasubramaniam et al.), and
    # cheese among it (Nunez et al.): the README's claim about the centre.
    assert 400e6 < Moon.of("cheese").central_pressure < 600e6


@pytest.mark.parametrize("name", ["rock", "cheese", "ice", "iron"])
def test_every_moon_this_size_is_held_up_by_pressure_not_strength(name):
    assert Moon.of(name).crush_ratio > 1


def test_crush_ratios_of_the_other_materials():
    assert Moon.of("ice").crush_ratio == approx(24, abs=0.5)
    assert Moon.of("iron").crush_ratio == approx(154, abs=1)


def test_pressure_grows_as_density_squared():
    # Mass goes as density at a fixed radius, and the pressure as mass squared.
    ratio = Moon.of("iron").central_pressure / Moon.of("cheese").central_pressure
    assert ratio == approx((MATERIALS["iron"].density / MATERIALS["cheese"].density)**2)


def test_no_ratio_without_a_strength():
    assert Moon.from_density(2.0).crush_ratio is None             # a custom density
    assert Moon.of("none").crush_ratio is None
    assert Moon.of("none").central_pressure == 0


def test_every_named_material_with_mass_has_a_strength():
    for material in MATERIALS.values():
        assert (material.strength is None) == (material.density == 0), material.name
