"""Measurements on a tide time series, modelled or observed: the numbers main.py
prints and the app will show as live readouts.

Nothing here draws or prints, and it needs only numpy:

    from analysis import M2_SPEED, dominant_period, fit_constituents

    period = dominant_period(heights)                       # hours
    amplitude, phase = fit_constituents(t, heights, [M2_SPEED])[M2_SPEED]
"""
import numpy as np

M2_SPEED, S2_SPEED = 28.984104, 30.0                    # degrees/hour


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
    convention h(t) = A cos(speed*t - phase) that HarmonicTable.predict uses.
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
