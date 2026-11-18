"""Equilibrium tides at The Battery, NY, with a Moon made of different materials:
the validation checks, every material compared, the comparison with NOAA's data, the
harbour's resonance fitted and tested (plan of work, task 3.2), and when M2's high water
comes, against NOAA's (task 3.3).

Run, from the repository root:
     python3 code/main.py       (prints all of that, saves docs/figures/tides.png and
                                 docs/figures/resonance.png)
     python3 code/main.py iron  (picks the material plotted against the real Moon;
                                 cheese if left out)
"""
import os
import sys

import matplotlib
matplotlib.use("Agg")       # before pyplot is imported, so the imports below come after it
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

from analysis import (COAST_MODELS, M2_SPEED, S2_SPEED, at_the_coast,  # noqa: E402
                      dominant_period, fit_constituents, fit_m2_s2, hours_after, m2_phases,
                      ranges, readouts)
from animate import draw_admittance  # noqa: E402
from objects import (DATA, FIGURES, FIT_ON, MATERIALS, TARGETS, THE_BATTERY, Basin,  # noqa: E402
                     HarmonicTable, Observations, TideSystem)


def main():
    """Print every comparison in turn and save the two figures (see the module docstring)."""
    choice = sys.argv[1] if len(sys.argv) > 1 else "cheese"
    if choice not in MATERIALS:
        sys.exit(f"Unknown material {choice!r}: choose one of {', '.join(MATERIALS)}")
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
        # Measured over the same month as the app's readouts, so the two agree.
        r = readouts(system, THE_BATTERY)
        spring, neap = r["spring_range"], r["neap_range"]
        print(f"{material.label:8s}  {material.density:7.2f}  {system.moon.mass_fraction:9.2f}  "
              f"{system.force_ratio:11.2f}  {system.moon.period_days:8.3f}  "
              f"{dominant_period(total):9.2f}  {spring:9.3f}  {neap:7.3f}")

    print("\nComparison with NOAA data (The Battery, 2024)")
    observed = Observations.load()
    table = HarmonicTable.load()
    harcon = table.amplitudes
    m2_obs, s2_obs = fit_m2_s2(observed.times, observed.levels)
    m2_mod, s2_mod = fit_m2_s2(t, real_total)
    m2_2024 = table.expected_fit("M2", observed.start, len(observed.times))[0]
    print(f"  dominant period: observed {dominant_period(observed.levels):.2f} h")
    print(f"  M2 amplitude (m): NOAA {harcon['M2']:.3f} ({m2_2024:.3f} in 2024, node factor "
          f"{m2_2024 / harcon['M2']:.3f})  fit to data {m2_obs:.3f}  model {m2_mod:.3f}")
    print(f"  S2 amplitude (m): NOAA {harcon['S2']:.3f}  fit to data {s2_obs:.3f}  model {s2_mod:.3f}")
    print(f"  M2/S2 ratio:      NOAA {harcon['M2'] / harcon['S2']:.2f}  fit to data {m2_obs / s2_obs:.2f}  "
          f"model {m2_mod / s2_mod:.2f}  (equilibrium theory has no coast: the resonance below "
          "closes part of the gap)")

    resonance(real, table)
    timing(observed, table)

    material = MATERIALS[choice]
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
    os.makedirs(FIGURES, exist_ok=True)
    fig.savefig(FIGURES / "tides.png", dpi=120)
    print(f"\nSaved {FIGURES / 'tides.png'}")

    fig = draw_admittance(Basin.at_the_battery(table), table.admittances(), table.speeds, real)
    fig.savefig(FIGURES / "resonance.png", dpi=120)
    print(f"Saved {FIGURES / 'resonance.png'}")


def resonance(real, table):
    """Fit the harbour's resonance to M2 and N2, test it on the other seven
    semidiurnal tides, and run every Moon through it (plan of work, task 3.2)."""
    basin = Basin.at_the_battery(table)
    admittance = table.admittances()
    print(f"\nBasin resonance, fitted to {' and '.join(FIT_ON)} at The Battery")
    print(f"  resonant period {basin.resonant_period:.2f} h "
          f"({basin.resonant_speed:.2f} degrees/h), Q = {basin.q:.2f}")
    print("  tide   speed   observed/equilibrium   resonance   error")
    for name, observed in admittance.items():
        predicted = float(basin.gain(table.speeds[name]))
        role = "fitted" if name in FIT_ON else f"{100 * (predicted / observed - 1):+5.0f}%"
        print(f"  {name:4s}  {table.speeds[name]:6.3f}  {observed:15.2f}  {predicted:15.2f}   {role}")

    coast = at_the_coast(real, basin, table, THE_BATTERY)
    ratio = {model: tides["moon"] / tides["sun"] for model, tides in coast.items()}
    print(f"  M2/S2: equilibrium {ratio['equilibrium']:.2f}, with the resonance "
          f"{ratio['resonance']:.2f}, NOAA {ratio['measured']:.2f}")
    m2, s2, n2 = (table.speeds[n] for n in ("M2", "S2", "N2"))
    for (a, b), (sa, sb) in ((("N2", "M2"), (n2, m2)), (("M2", "S2"), (m2, s2))):
        print(f"  {b} peaks {float(basin.lag(sb) - basin.lag(sa)):.1f} degrees after {a} "
              f"(NOAA: {table.phases_gmt[b] - table.phases_gmt[a]:.1f})")

    print("\nAt The Battery: Moon's tide (M2) / Sun's tide (S2), spring range, share of today's")
    print("Material  " + "".join(f"{model:>30s}" for model in COAST_MODELS))
    today = {model: ranges(tides)[0] for model, tides in coast.items()}
    for material in MATERIALS.values():
        rows = at_the_coast(TideSystem.with_moon(material.name), basin, table, THE_BATTERY)
        cells = [f"{t['moon']:.3f} / {t['sun']:.3f}  {ranges(t)[0]:5.3f} m {ranges(t)[0] / today[m]:4.0%}"
                 for m, t in rows.items()]
        print(f"{material.label:8s}  " + "".join(f"{cell:>30s}" for cell in cells))
    rock = MATERIALS["rock"].density
    print("  the Sun's tide is the bigger one for any Moon less dense than "
          + ", ".join(f"{rock / ratio[m]:.2f} g/cm3 ({m})" for m in COAST_MODELS))


def timing(observed, table):
    """When M2's high water comes at The Battery: its phase in NOAA's constants and
    prediction, in the data, and in the model on the same dates, with and without
    the harbour's resonance (plan of work, task 3.3)."""
    predicted = Observations.load(DATA / "battery_predictions_2024.csv", column="prediction_m")
    phases = m2_phases(observed, predicted, table, TideSystem.on(observed.start),
                       Basin.at_the_battery(table))
    speed = table.speeds["M2"]
    print(f"\nM2 phase on {observed.start:%d %b %Y %H:%M} UTC, and how long after the Moon "
          "crosses the meridian M2's high water comes")
    labels = {"published": f"NOAA published ({table.phases_gmt['M2']} deg Greenwich, + V0 + u)",
              "predicted": "NOAA's own prediction for 2024",
              "observed": "fit to the 2024 data",
              "model": "this model, on the same dates",
              "resonance": "model + fitted resonance"}
    for key, label in labels.items():
        lag = hours_after(phases[key], phases["model"], speed)
        print(f"  {label:45s} {phases[key]:6.1f} deg   {lag:5.2f} h")
    s2_phase = fit_constituents(observed.times, observed.levels, [M2_SPEED, S2_SPEED])[S2_SPEED][1]
    print(f"  S2, which needs no astronomy: NOAA {table.phases_gmt['S2']} deg, "
          f"fit to the data {s2_phase:.1f} deg")


if __name__ == "__main__":
    main()
