"""First draft: equilibrium tides at The Battery, NY, with a Moon made of different materials.

Run: python3 main.py            (compares all materials, saves figures/tides.png)
     python3 main.py cheese     (also picks the material shown against the real Moon)
"""
import csv
import math
import os
import sys
from dataclasses import dataclass

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

G = 6.674e-11
EARTH_MASS, EARTH_RADIUS = 5.972e24, 6.371e6           # kg, m
MOON_RADIUS, MOON_DISTANCE = 1.7374e6, 3.844e8          # m, m
MOON_PERIOD_DAYS = 27.3217                              # sidereal month, real Moon
SUN_MASS, SUN_DISTANCE, YEAR_DAYS = 1.989e30, 1.496e11, 365.2564
SIDEREAL_DAY_H = 23.9345
LATITUDE = 40.70                                        # The Battery, degrees N
DENSITIES = {"rock": 3.34, "cheese": 1.1, "ice": 0.92, "iron": 7.87}  # g/cm^3
M2_SPEED, S2_SPEED = 28.984104, 30.0                    # degrees/hour


@dataclass
class Body:
    name: str
    mass: float          # kg
    distance: float      # m from Earth's centre
    period_days: float   # orbital period as seen from Earth

    def tide_scale(self):
        """Equilibrium tide height scale (m): (M / M_earth) * R^4 / d^3."""
        return self.mass / EARTH_MASS * EARTH_RADIUS**4 / self.distance**3


def make_moon(density_g_cm3, name="moon"):
    mass = 4 / 3 * math.pi * MOON_RADIUS**3 * density_g_cm3 * 1000
    real_mass = 4 / 3 * math.pi * MOON_RADIUS**3 * DENSITIES["rock"] * 1000
    # Same orbit radius, Kepler's third law: T^2 is proportional to 1 / (M_earth + M_moon)
    period = MOON_PERIOD_DAYS * math.sqrt((EARTH_MASS + real_mass) / (EARTH_MASS + mass))
    return Body(name, mass, MOON_DISTANCE, period)


SUN = Body("sun", SUN_MASS, SUN_DISTANCE, YEAR_DAYS)


def body_tide(body, t_hours, lat_deg=LATITUDE):
    """Equilibrium tide (m) from one body orbiting in Earth's equatorial plane."""
    earth_angle = 2 * math.pi * t_hours / SIDEREAL_DAY_H
    body_angle = 2 * math.pi * t_hours / (body.period_days * 24)
    cos_zenith = math.cos(math.radians(lat_deg)) * np.cos(earth_angle - body_angle)
    return body.tide_scale() * 1.5 * (cos_zenith**2 - 1 / 3)


def dominant_period(series):
    power = np.abs(np.fft.rfft(series - series.mean()))**2
    freqs = np.fft.rfftfreq(len(series), d=1.0)        # cycles per hour
    return 1 / freqs[np.argmax(power[1:]) + 1]


def spring_neap(series):
    daily_range = np.ptp(series.reshape(-1, 24), axis=1)
    return daily_range.max(), daily_range.min()


def fit_m2_s2(t_hours, series):
    """Least-squares amplitudes (m) of the M2 and S2 tides in a series."""
    cols = [np.ones_like(t_hours)]
    for speed in (M2_SPEED, S2_SPEED):
        w = np.radians(speed) * t_hours
        cols += [np.cos(w), np.sin(w)]
    c, *_ = np.linalg.lstsq(np.column_stack(cols), series, rcond=None)
    return math.hypot(c[1], c[2]), math.hypot(c[3], c[4])


def load_observed(path="battery_hourly_2024.csv"):
    with open(path) as f:
        return np.array([float(r["water_level_m"]) for r in csv.DictReader(f)])


def load_harcon(path="battery_harcon.csv"):
    with open(path) as f:
        return {r["name"]: float(r["amplitude_m"]) for r in csv.DictReader(f)}


def main():
    choice = sys.argv[1] if len(sys.argv) > 1 else "cheese"
    t = np.arange(366 * 24, dtype=float)               # one year, hourly
    sun_tide = body_tide(SUN, t)

    print("Validation with the real Moon")
    real = make_moon(DENSITIES["rock"], "rock")
    real_total = body_tide(real, t) + sun_tide
    synodic = 1 / (1 / real.period_days - 1 / YEAR_DAYS)
    print(f"  lunar/solar tide ratio  {real.tide_scale() / SUN.tide_scale():6.2f}   (target 2.2)")
    print(f"  dominant period         {dominant_period(real_total):6.2f} h (target 12.42)")
    print(f"  spring-neap cycle       {synodic / 2:6.2f} d (target 14.77)")
    zero = make_moon(0.0, "none")
    print(f"  Moon mass = 0 period    {dominant_period(body_tide(zero, t) + sun_tide):6.2f} h (target 12.00)")

    print("\nMaterial  density  mass/real  lunar/solar  orbit(d)  period(h)  spring(m)  neap(m)")
    for name, rho in DENSITIES.items():
        moon = make_moon(rho, name)
        total = body_tide(moon, t) + sun_tide
        spring, neap = spring_neap(total)
        print(f"{name:8s}  {rho:7.2f}  {moon.mass / real.mass:9.2f}  "
              f"{moon.tide_scale() / SUN.tide_scale():11.2f}  {moon.period_days:8.3f}  "
              f"{dominant_period(total):9.2f}  {spring:9.3f}  {neap:7.3f}")

    print("\nComparison with NOAA data (The Battery, 2024)")
    observed = load_observed()
    harcon = load_harcon()
    t_obs = np.arange(len(observed), dtype=float)
    m2_obs, s2_obs = fit_m2_s2(t_obs, observed)
    m2_mod, s2_mod = fit_m2_s2(t, real_total)
    print(f"  dominant period: observed {dominant_period(observed):.2f} h")
    print(f"  M2 amplitude (m): NOAA {harcon['M2']:.3f}  fit to data {m2_obs:.3f}  model {m2_mod:.3f}")
    print(f"  S2 amplitude (m): NOAA {harcon['S2']:.3f}  fit to data {s2_obs:.3f}  model {s2_mod:.3f}")
    print(f"  M2/S2 ratio:      NOAA {harcon['M2'] / harcon['S2']:.2f}   model {m2_mod / s2_mod:.2f}"
          "  (the gap is basin resonance, which equilibrium theory ignores)")

    other = make_moon(DENSITIES.get(choice, DENSITIES["cheese"]), choice)
    other_total = body_tide(other, t) + sun_tide
    days = t / 24
    month = days < 30
    fig, axes = plt.subplots(3, 1, figsize=(11, 9), sharex=True)
    axes[0].plot(days[month], body_tide(real, t)[month], label="lunar part")
    axes[0].plot(days[month], sun_tide[month], label="solar part")
    axes[0].set_title("Real Moon: lunar and solar parts of the equilibrium tide")
    axes[1].plot(days[month], real_total[month], label="real Moon (rock)")
    axes[1].plot(days[month], other_total[month], label=f"{choice} Moon")
    axes[1].set_title(f"Total equilibrium tide at {LATITUDE}°N: real vs {choice} Moon")
    axes[2].plot(days[month], observed[month] - observed.mean(), color="gray", label="NOAA observed")
    axes[2].set_title("Observed water level at The Battery, January 2024 (mean removed)")
    axes[2].set_xlabel("day")
    for ax in axes:
        ax.set_ylabel("height (m)")
        ax.legend(loc="upper right")
    fig.tight_layout()
    os.makedirs("figures", exist_ok=True)
    fig.savefig("figures/tides.png", dpi=120)
    print("\nSaved figures/tides.png")


if __name__ == "__main__":
    main()
