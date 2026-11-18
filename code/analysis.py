"""Measurements on a tide time series, modelled or observed: the numbers main.py
prints and the app shows as live readouts.

Nothing here draws or prints, and it needs only numpy:

    from analysis import (M2_SPEED, at_the_coast, dominant_period, fit_constituents,
                          m2_phases, readouts)
    from objects import DATA, THE_BATTERY, Basin, HarmonicTable, Observations, TideSystem

    period = dominant_period(heights)                       # hours
    amplitude, phase = fit_constituents(t, heights, [M2_SPEED])[M2_SPEED]
    cheese = TideSystem.with_moon("cheese")
    numbers = readouts(cheese, THE_BATTERY)
    coast = at_the_coast(cheese, Basin.at_the_battery(), HarmonicTable.load(), THE_BATTERY)
    observed = Observations.load()
    predicted = Observations.load(DATA / "battery_predictions_2024.csv", column="prediction_m")
    table = HarmonicTable.load()
    phases = m2_phases(observed, predicted, table, TideSystem.on(observed.start),
                       Basin.at_the_battery(table))
"""
import numpy as np

M2_SPEED, S2_SPEED = 28.984104, 30.0                    # degrees/hour

# The readouts are measured over 29.5 days, the real Moon's synodic month, whatever
# the app's time window is set to. That always takes in a spring tide and a neap tide:
# even the slowest Moon (a massless one) gets round to a spring tide again in 14.9 days.
MONTH_HOURS = 708


def dominant_period(series, dt_hours=1.0):
    """Period (hours) of the strongest cycle in an evenly sampled series."""
    series = np.asarray(series, dtype=float)
    power = np.abs(np.fft.rfft(series - series.mean()))**2
    freqs = np.fft.rfftfreq(len(series), d=dt_hours)    # cycles per hour
    return 1 / freqs[np.argmax(power[1:]) + 1]


def spring_neap(series):
    """Largest and smallest daily range (m) in an hourly series of whole days."""
    daily_range = np.ptp(np.asarray(series).reshape(-1, 24), axis=1)
    return daily_range.max(), daily_range.min()


def fit_constituents(t_hours, series, speeds):
    """Least-squares fit of a mean plus one cosine per speed (degrees/hour).

    Returns {speed: (amplitude in m, phase in degrees)}, phase in [0, 360), in the
    convention h(t) = A cos(speed*t - phase), the same as NOAA's harmonic constants
    (HarmonicTable.expected_fit gives the phase a fit should find for M2 and S2).
    """
    t = np.asarray(t_hours, dtype=float)
    cols = [np.ones_like(t)]
    for speed in speeds:
        w = np.radians(speed) * t
        cols += [np.cos(w), np.sin(w)]
    c, *_ = np.linalg.lstsq(np.column_stack(cols), series, rcond=None)
    return {speed: (float(np.hypot(a, b)), float(np.degrees(np.arctan2(b, a)) % 360))
            for speed, a, b in zip(speeds, c[1::2], c[2::2])}


def fit_m2_s2(t_hours, series):
    """Least-squares amplitudes (m) of the M2 and S2 tides in a series."""
    fits = fit_constituents(t_hours, series, [M2_SPEED, S2_SPEED])
    return fits[M2_SPEED][0], fits[S2_SPEED][0]


def stronger_period(t_hours, series, periods):
    """Whichever of these periods (hours) the series swings with most strongly.

    This is dominant_period for when the candidates are known. The fit takes all
    the periods at once, so it still picks the right one when two cycles are
    within a fraction of a percent of each other. An FFT does not: neighbouring
    bins leak into each other and can tip a near-tie the wrong way. Returns None
    for a series that doesn't move, such as the tide at a pole in this model.
    """
    if np.ptp(series) < 1e-9:
        return None
    speeds = [360 / p for p in periods]
    fits = fit_constituents(t_hours, series, speeds)
    return periods[int(np.argmax([fits[s][0] for s in speeds]))]


def readouts(system, site):
    """The numbers in the app's readout strip, for one TideSystem at one Site.

    The ranges and the dominant period are measured from a month of modelled
    hourly heights at the site. The rest are properties of the Moon and of the system.
    """
    t = np.arange(MONTH_HOURS, dtype=float)
    heights = system.tide_at(site, t)
    spring, neap = spring_neap(heights[:MONTH_HOURS // 24 * 24])
    return {
        "mass_fraction": system.moon.mass_fraction,
        "force_ratio": system.force_ratio,
        "dominant_period": stronger_period(t, heights, [system.m2_period, system.s2_period]),
        "spring_range": spring,
        "neap_range": neap,
        "orbital_period": system.moon.period_days,
        "surface_gravity": system.moon.surface_gravity,
    }


# Three ways from the Moon and the Sun to the tide at The Battery, from the most
# idealised to the most empirical. See at_the_coast().
COAST_MODELS = ("equilibrium", "resonance", "measured")


def at_the_coast(system, basin, table, site):
    """Heights (m) of this system's lunar (M2) and solar (S2) tides at a site, three ways.

    basin and table must belong to the site: objects.Basin.at_the_battery() and
    the HarmonicTable for The Battery.

    - "equilibrium": the model alone, 0.75 k cos² latitude for each body's tide_scale k.
    - "resonance": those two amplified by the basin's gain at each one's speed.
    - "measured": NOAA's observed M2 and S2 here. A coast responds to each
      frequency in proportion to how hard it is pushed, so the lunar tide is
      scaled by the Moon's mass and the solar tide is kept as it is. This keeps
      whatever the observed S2 has that the basin model doesn't, the radiational tide included.

    Returns {model: {"moon": m, "sun": s}} for each model in COAST_MODELS.
    """
    cos2 = float(np.cos(np.radians(site.latitude))**2)
    moon, sun = (0.75 * body.tide_scale * cos2 for body in (system.moon, system.sun))
    return {
        "equilibrium": {"moon": moon, "sun": sun},
        "resonance": {"moon": moon * float(basin.gain(360 / system.m2_period)),
                      "sun": sun * float(basin.gain(360 / system.s2_period))},
        "measured": {"moon": table.amplitudes["M2"] * system.moon.mass_fraction,
                     "sun": table.amplitudes["S2"]},
    }


def m2_phases(observed, predicted, table, real, basin):
    """M2's phase (degrees, fit_constituents' convention, t = 0 at observed.start) at
    the observations' site, five ways:

    - "published": NOAA's harmonic constant G, carried to the record's dates by
      HarmonicTable.expected_fit (the astronomical argument and node factor).
    - "predicted": fitted to NOAA's own predicted tide for the same hours.
    - "observed": fitted to the observations.
    - "model": fitted to the equilibrium tide of real, a TideSystem.on(observed.start).
    - "resonance": the same, through the basin.

    The first two test the astronomy and the time zone against each other, the third
    is the data, and the last two are what this project's models say.
    """
    t = observed.times
    site = observed.site

    def phase(series):
        return fit_constituents(t, series, [M2_SPEED, S2_SPEED])[M2_SPEED][1]

    return {
        "published": table.expected_fit("M2", observed.start, len(t))[1],
        "predicted": phase(predicted.levels),
        "observed": phase(observed.levels),
        "model": phase(real.tide_at(site, t)),
        "resonance": phase(basin.tide_at(real, site, t)),
    }


def hours_after(phase, reference, speed):
    """How many hours after a tide of the reference phase one of this phase peaks,
    from 0 up to one period. Phases in degrees, speed in degrees/hour."""
    return (phase - reference) % 360 / speed


def ranges(tides):
    """(spring, neap) range (m) of a tide made of a lunar and a solar wave of these
    heights: they add at a spring tide and pull against each other at a neap."""
    return 2 * (tides["moon"] + tides["sun"]), 2 * abs(tides["moon"] - tides["sun"])
