"""First draft: equilibrium tides at The Battery, NY, with a Moon made of different materials.

Run: python3 main.py            (compares all materials, saves figures/tides.png)
     python3 main.py cheese     (also picks the material shown against the real Moon)
"""
import math
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from objects import MATERIALS, TARGETS, THE_BATTERY, HarmonicTable, Observations, TideSystem

M2_SPEED, S2_SPEED = 28.984104, 30.0                    # degrees/hour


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


def main():
    choice = sys.argv[1] if len(sys.argv) > 1 else "cheese"
    t = np.arange(366 * 24, dtype=float)               # one year, hourly

    print("Validation with the real Moon")
    real = TideSystem.with_moon("rock")
    real_total = real.tide_at(THE_BATTERY, t)
    for key, value in real.validate().items():
        print(f"  {key:25s} {value:6.2f}   (target {TARGETS[key]:.2f})")

    print("\nMaterial  density  mass/real  lunar/solar  orbit(d)  period(h)  spring(m)  neap(m)")
    for material in MATERIALS.values():
        system = TideSystem.with_moon(material.name)
        total = system.tide_at(THE_BATTERY, t)
        spring, neap = spring_neap(total)
        print(f"{material.label:8s}  {material.density:7.2f}  {system.moon.mass_fraction:9.2f}  "
              f"{system.force_ratio:11.2f}  {system.moon.period_days:8.3f}  "
              f"{dominant_period(total):9.2f}  {spring:9.3f}  {neap:7.3f}")

    print("\nComparison with NOAA data (The Battery, 2024)")
    observed = Observations.load()
    harcon = HarmonicTable.load().amplitudes
    m2_obs, s2_obs = fit_m2_s2(observed.times, observed.levels)
    m2_mod, s2_mod = fit_m2_s2(t, real_total)
    print(f"  dominant period: observed {dominant_period(observed.levels):.2f} h")
    print(f"  M2 amplitude (m): NOAA {harcon['M2']:.3f}  fit to data {m2_obs:.3f}  model {m2_mod:.3f}")
    print(f"  S2 amplitude (m): NOAA {harcon['S2']:.3f}  fit to data {s2_obs:.3f}  model {s2_mod:.3f}")
    print(f"  M2/S2 ratio:      NOAA {harcon['M2'] / harcon['S2']:.2f}   model {m2_mod / s2_mod:.2f}"
          "  (the gap is basin resonance, which equilibrium theory ignores)")

    material = MATERIALS.get(choice, MATERIALS["cheese"])
    other_total = TideSystem.with_moon(material.name).tide_at(THE_BATTERY, t)
    parts = real.parts_at(THE_BATTERY, t)
    days = t / 24
    month = days < 30
    fig, axes = plt.subplots(3, 1, figsize=(11, 9), sharex=True)
    axes[0].plot(days[month], parts["moon"][month], label="lunar part")
    axes[0].plot(days[month], parts["sun"][month], label="solar part")
    axes[0].set_title("Real Moon: lunar and solar parts of the equilibrium tide")
    axes[1].plot(days[month], real_total[month], label="real Moon (rock)")
    axes[1].plot(days[month], other_total[month], label=f"{material.label} Moon")
    axes[1].set_title(f"Total equilibrium tide at {THE_BATTERY.latitude}°N: "
                      f"real vs {material.label} Moon")
    axes[2].plot(days[month], observed.anomaly[month], color="gray", label="NOAA observed")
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
