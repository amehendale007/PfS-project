"""Run app.py through Streamlit's own test harness, so CI catches a Streamlit
install or version problem as well as a broken app."""
from pytest import approx
from streamlit.testing.v1 import AppTest

from objects import TideSystem


def run_app(density=None):
    at = AppTest.from_file("app.py")
    at.run()
    if density is not None:
        at.slider(key="density").set_value(density).run()
    assert not at.exception
    return at


def test_app_starts_on_a_cheese_moon():
    at = run_app()
    assert at.slider(key="density").value == approx(1.10)
    assert at.metric[0].value == f"{TideSystem.with_moon('cheese').force_ratio:.2f}"


def test_slider_moves_the_force_ratio():
    cheese = run_app().metric[0].value
    rock = run_app(3.34).metric[0].value
    assert rock == f"{TideSystem.with_moon('rock').force_ratio:.2f}"
    assert float(cheese) < 1 < float(rock)
