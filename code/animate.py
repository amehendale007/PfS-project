"""Animate the equilibrium tide: the real Moon beside a Moon made of something else.

Each panel looks down on the Earth from above the North Pole. The shaded shell is
the ocean along the parallel through the chosen site (The Battery's 40.7°N unless
told otherwise), with the tide exaggerated so it can be seen at all; the red dot is
the site being carried round by the Earth's spin. The Moon is drawn to scale in size
but not in distance.

build_figure() draws the animation, and both this script and app.py call it.
render_gif() turns it into the GIF that the app plays.
draw_time_series() draws the app's other figure: the tide against time for both
Moons, optionally with the chosen Moon's tide split into its lunar and solar parts.
draw_admittance() draws the third: how much New York Harbour amplifies each tide,
against the one-oscillator resonance fitted to it (objects.Basin). main.py also
uses it for docs/figures/resonance.png.

Run, from the repository root:
     python3 code/animate.py            (rock vs cheese, saves docs/figures/tide_cheese.gif)
     python3 code/animate.py iron --days 8
     python3 code/animate.py cheese --show   (watch it live instead of saving)

docs/ANIMATIONS.md shows the rendered results.
"""
import argparse
import math
import os

import matplotlib
import numpy as np

from objects import FIGURES, FIT_ON, MATERIALS, THE_BATTERY, TideSystem

ORBIT_RADIUS = 2.35         # where the Moon is drawn, in Earth radii (not to scale)
SUN_RADIUS = 3.05           # where the Sun glyph sits
OCEAN_SHELL = 0.21          # mean ocean thickness as drawn, in Earth radii
MAX_BULGE = 0.17            # how deep the real Moon's deepest low tide is drawn
LIMIT = 3.35
MOON_DRAW_RADIUS = 0.273    # the Moon really is 0.273 Earth radii across
FIGSIZE = (10, 7.2)         # inches


def latitude_label(latitude):
    """40.7 -> "40.7°N", -33.9 -> "33.9°S"."""
    return f"{abs(latitude):.1f}°{'N' if latitude >= 0 else 'S'}"


def fixed_scale(system):
    """Height exaggeration (Earth radii drawn per metre of tide) that draws this
    system's deepest low tide MAX_BULGE deep.

    The deepest low tide, at a spring tide, 90° from the Moon and the Sun, is the
    same at every latitude, so this scale never changes as the site moves: the
    high-tide bulge then grows toward the equator on screen just as it does in
    reality. At The Battery it matches the scale build_figure fits by default.
    """
    return MAX_BULGE / (0.5 * (system.moon.tide_scale + system.sun.tide_scale))


def panel(ax, system, scale, site):
    """Draw one Earth-Moon-Sun panel and hand back the artists that move."""
    from matplotlib.patches import Circle

    ax.set_xlim(-LIMIT, LIMIT)
    ax.set_ylim(-LIMIT, LIMIT)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title(f"{system.moon.material.label} Moon — {system.moon.mass_fraction:.2f} × mass, "
                 f"lunar/solar force {system.force_ratio:.2f}", fontsize=11, pad=6)

    ax.add_patch(Circle((0, 0), ORBIT_RADIUS, fill=False, ls=":", lw=0.7,
                        ec="#9aa6b2", zorder=0))
    ocean, = ax.fill([], [], color="#2f7fc1", alpha=0.85, zorder=1, ec="#1b4f78", lw=0.8)
    ax.add_patch(Circle((0, 0), 1.0, fc="#3c6e3c", ec="#2b4f2b", lw=0.8, zorder=2))

    weightless = system.moon.mass == 0
    moon = Circle((0, 0), MOON_DRAW_RADIUS, lw=0.9, zorder=3,
                  fc="none" if weightless else system.moon.color,
                  ec=system.moon.color if weightless else "#4a4a4a",
                  ls=":" if weightless else "-")
    ax.add_patch(moon)
    sun, = ax.plot([], [], marker="o", ms=13, color="#f6a700", zorder=3)
    sun_label = ax.text(0, 0, "Sun", fontsize=8, color="#b07800", ha="center", va="center")
    sun_ray, = ax.plot([], [], lw=0.8, ls="--", color="#f6a700", alpha=0.7, zorder=0)
    dot, = ax.plot([], [], marker="o", ms=5, color="#d62728", zorder=4)
    readout = ax.text(0, -LIMIT + 0.25, "", ha="center", va="bottom", fontsize=9,
                      color="#333333")

    return {"system": system, "ocean": ocean, "moon": moon, "sun": sun,
            "sun_label": sun_label, "sun_ray": sun_ray, "dot": dot,
            "readout": readout, "scale": scale, "site": site}


def update_panel(p, t):
    """Move one panel's artists to time t, in hours."""
    system, site = p["system"], p["site"]
    angles, heights = system.ocean.profile(t, latitude=site.latitude)
    radius = 1 + OCEAN_SHELL + p["scale"] * heights
    p["ocean"].set_xy(np.column_stack([radius * np.cos(angles), radius * np.sin(angles)]))

    moon_angle = float(system.moon.angle(t))
    p["moon"].center = (ORBIT_RADIUS * math.cos(moon_angle), ORBIT_RADIUS * math.sin(moon_angle))

    sun_angle = float(system.sun.angle(t))
    sx, sy = SUN_RADIUS * math.cos(sun_angle), SUN_RADIUS * math.sin(sun_angle)
    p["sun"].set_data([sx], [sy])
    p["sun_ray"].set_data([0, sx], [0, sy])
    p["sun_label"].set_position((sx * 1.12, sy * 1.12))

    site_angle = float(system.earth.site_angle(site, t))
    height = float(system.tide_at(site, t))
    r = 1 + OCEAN_SHELL + p["scale"] * height
    p["dot"].set_data([r * math.cos(site_angle)], [r * math.sin(site_angle)])
    p["readout"].set_text(f"tide at {site.name}: {height:+.3f} m")


def build_figure(system_a, system_b, site, days, step=1.0, scale=None, fig=None):
    """Draw system_a and system_b side by side, with the tide at site under both.

    Returns (fig, update, t): t is the time of each frame in hours, and update(i)
    moves everything to frame i.

    scale is the height exaggeration (Earth radii drawn per metre of tide). Both
    panels share it, so a smaller bulge always means a smaller tide. Left out, it
    is fitted so that system_a's largest tide at this site, high or low, is drawn
    MAX_BULGE from the mean (at The Battery that is the low tide, as fixed_scale says).

    fig is an empty Figure to draw into. Left out, it is a new pyplot figure, which
    --show needs. The app passes a plain Figure instead, because pyplot keeps every
    open figure in one global list that everyone using the app would share.
    """
    t = np.arange(0, days * 24, step)
    height_a = system_a.tide_at(site, t)
    height_b = system_b.tide_at(site, t)
    if scale is None:
        scale = MAX_BULGE / np.abs(height_a).max()
    if fig is None:
        import matplotlib.pyplot as plt
        fig = plt.figure(figsize=FIGSIZE)

    gs = fig.add_gridspec(2, 2, height_ratios=[2.0, 1], hspace=0.26, wspace=0.05,
                          left=0.07, right=0.97, top=0.86, bottom=0.09)
    panels = [panel(fig.add_subplot(gs[0, 0]), system_a, scale, site),
              panel(fig.add_subplot(gs[0, 1]), system_b, scale, site)]

    ax = fig.add_subplot(gs[1, :])
    ax.plot(t / 24, height_a, color="#5a5a5a", lw=1.0,
            label=f"{system_a.moon.material.label} Moon")
    ax.plot(t / 24, height_b, color=system_b.moon.color, lw=1.2,
            label=f"{system_b.moon.material.label} Moon")
    ax.set_xlim(0, days)
    ax.set_xlabel("days")
    ax.set_ylabel("tide height (m)")
    ax.legend(loc="upper right", fontsize=9, ncol=2)
    ax.grid(alpha=0.25)
    cursor = ax.axvline(0, color="#d62728", lw=1.0)
    dots, = ax.plot([], [], ls="none", marker="o", ms=5, color="#d62728")

    title = fig.suptitle("", fontsize=13)
    fig.text(0.5, 0.925, f"equilibrium tide along the {latitude_label(site.latitude)} parallel, "
             "height exaggerated; Moon drawn to scale in size, not distance",
             ha="center", fontsize=8.5, color="#666666")

    def update(i):
        now = float(t[i])
        for p in panels:
            update_panel(p, now)
        cursor.set_xdata([now / 24, now / 24])
        dots.set_data([now / 24, now / 24], [height_a[i], height_b[i]])
        title.set_text(f"{system_b.moon.material.headline} — "
                       f"day {now / 24:5.2f}, hour {now % 24:4.1f}")
        return ()

    return fig, update, t


def render_gif(fig, update, frames, fps=20, dpi=75):
    """Draw frames 0 to frames - 1 of build_figure's animation and return it as GIF bytes.

    This is what the app plays. Each frame is cut down to 255 colours as soon as it
    is drawn: the first frame's 255 commonest, so the white background, the ocean
    and the land keep their exact colours, and each anti-aliased edge pixel takes
    the nearest of them. The 256th palette slot stays free for Pillow to mark the
    pixels that haven't changed since the last frame, which keeps the GIF about a
    seventh of the size. PillowWriter, which main() uses, keeps every frame in full
    colour until the end instead, which takes about 900 MB for 15 days. (Pillow's own
    quantize, given this palette, matches colours only roughly and turns white grey.)
    """
    import io

    from matplotlib.backends.backend_agg import FigureCanvasAgg
    from PIL import Image

    fig.set_dpi(dpi)
    canvas = FigureCanvasAgg(fig)

    def codes(i):
        """Frame i's pixels, each one written as the number 0xRRGGBB."""
        update(i)
        canvas.draw()
        rgb = np.asarray(canvas.buffer_rgba())[..., :3].astype(np.int32)
        return (rgb[..., 0] << 16) | (rgb[..., 1] << 8) | rgb[..., 2]

    def split(code):
        return np.stack([code >> 16, (code >> 8) & 255, code & 255], axis=-1)

    values, counts = np.unique(codes(0), return_counts=True)
    colours = split(values[np.argsort(counts)[::-1][:255]])
    lookup = np.full(1 << 24, -1, dtype=np.int16)     # 0xRRGGBB -> palette index, once found

    def frame(i):
        pixels = codes(i)
        new = np.unique(pixels[lookup[pixels] < 0])
        if new.size:
            distance = ((split(new)[:, None, :] - colours[None, :, :]) ** 2).sum(axis=2)
            lookup[new] = distance.argmin(axis=1)
        image = Image.fromarray(lookup[pixels].astype(np.uint8))   # 8-bit grey ("L"), which ...
        image.putpalette(colours.astype(np.uint8).tobytes())        # ... a palette makes "P"
        return image

    # Pillow takes the later frames one at a time from the generator, so only its own
    # copies of them are ever held, not a second full set here.
    gif = io.BytesIO()
    frame(0).save(gif, format="GIF", save_all=True,
                  append_images=(frame(i) for i in range(1, frames)),
                  duration=round(1000 / fps), loop=0)
    return gif.getvalue()


def tide_limits(systems, latitude):
    """(low, high) heights (m) that hold every tide these systems raise at this
    latitude, in total or either part alone, at any time.

    A tide of scale k (one body's, or the Moon's and Sun's together at a spring
    tide) runs from -0.5 k, 90° from the bodies, the same at every latitude, up
    to k (1.5 cos² latitude - 0.5) with them due south. Past about 55° that top
    is below zero, and a *weaker* tide sits higher (less water pulled away to
    the equator), so the top is held at no lower than zero rather than set by
    the strongest system. Neither limit depends on the time window, and neither
    moves as the Moon gets lighter, so an axis set from them stays put.
    """
    k = max(s.moon.tide_scale + s.sun.tide_scale for s in systems)
    top = 1.5 * math.cos(math.radians(latitude))**2 - 0.5
    return -0.5 * k, max(top, 0.0) * k


LUNAR_COLOR, SOLAR_COLOR = "#2a78d6", "#eb6834"
SERIES_FIGSIZE, PARTS_FIGSIZE = (10, 3.2), (10, 5.8)   # inches, without and with the parts


def draw_time_series(system_a, system_b, site, days, parts=False, hour=None, fig=None):
    """Tide height at site against time, system_a beside system_b.

    With parts, a second panel underneath splits system_b's tide into what its
    Moon raises and what the Sun raises (TideSystem.parts_at). The two panels
    share one height axis, fixed by tide_limits, so a curve that looks smaller
    is smaller: as the Moon gets lighter, the lunar curve shrinks below the
    solar one rather than the axis zooming in to hide it.

    hour, if given, is marked with a vertical line, to follow the app's scrubber.
    fig is an empty Figure to draw into (see build_figure); left out, it is a new
    pyplot figure. Returns the figure.
    """
    if fig is None:
        import matplotlib.pyplot as plt
        fig = plt.figure(figsize=PARTS_FIGSIZE if parts else SERIES_FIGSIZE)

    t = np.arange(0, days * 24 + 0.25, 0.25)    # quarter-hourly, so a one-day window is smooth
    total_ax, *rest = fig.subplots(2 if parts else 1, 1, sharex=True, sharey=True, squeeze=False)[:, 0]
    total_ax.plot(t / 24, system_a.tide_at(site, t), color="#5a5a5a", lw=1.2,
                  label=f"{system_a.moon.material.label} Moon")
    total_ax.plot(t / 24, system_b.tide_at(site, t), color=system_b.moon.color, lw=1.5,
                  label=f"{system_b.moon.material.label} Moon")
    total_ax.set_title(f"Total tide at {site.name}", loc="left", fontsize=10)

    if parts:
        parts_ax, = rest
        split = system_b.parts_at(site, t)
        parts_ax.plot(t / 24, split["moon"], color=LUNAR_COLOR, lw=1.5, label="lunar part")
        parts_ax.plot(t / 24, split["sun"], color=SOLAR_COLOR, lw=1.5, label="solar part")
        parts_ax.set_title(f"Lunar and solar parts of the {system_b.moon.material.label} Moon's tide",
                           loc="left", fontsize=10)

    low, high = tide_limits([system_a, system_b], site.latitude)
    pad = 0.08 * (high - low)
    total_ax.set_ylim(low - pad, high + pad)
    total_ax.set_xlim(0, days)
    for ax in fig.axes:
        ax.set_ylabel("tide height (m)")
        ax.grid(alpha=0.25)
        # On the title's line, at the right, so it never covers a curve.
        ax.legend(loc="lower right", bbox_to_anchor=(1, 1), ncol=2, fontsize=9, frameon=False,
                  borderaxespad=0.1, handlelength=1.6)
        if hour is not None:
            ax.axvline(hour / 24, color="#d62728", lw=1.0, label="_hour")
    fig.axes[-1].set_xlabel("days since new Moon")
    fig.tight_layout()
    return fig


ADMITTANCE_FIGSIZE = (5.8, 4.3)     # inches
# Where each constituent's name sits beside its point, in points: some are only
# 0.04 degrees/hour apart.
LABEL_OFFSETS = {"2N2": (-5, 5, "right"), "MU2": (-5, -11, "right"), "N2": (0, 7, "center"),
                 "NU2": (5, -11, "left"), "M2": (0, -14, "center"), "L2": (0, 7, "center"),
                 "T2": (-5, 4, "right"), "S2": (-6, -9, "right"), "K2": (5, 3, "left")}


def speed_to_period(x):
    """Degrees per hour to hours, and back again (it is its own inverse). Matplotlib
    asks for 0 while laying out the period axis, which has no period."""
    x = np.asarray(x, dtype=float)
    with np.errstate(divide="ignore"):
        return 360 / x


def draw_admittance(basin, admittances, speeds, system=None, fig=None):
    """Observed over equilibrium amplitude (the admittance) of each semidiurnal tide
    at The Battery, against speed, with basin's gain curve through them.

    The tides basin was fitted to (objects.FIT_ON) are filled, the held-out ones
    hollow. If system is given, its lunar and solar tides' speeds are marked with
    the gain each one gets. fig is an empty Figure to draw into (see build_figure);
    left out, it is a new pyplot figure. Returns the figure.
    """
    if fig is None:
        import matplotlib.pyplot as plt
        fig = plt.figure(figsize=ADMITTANCE_FIGSIZE)
    ax = fig.subplots()

    w = np.linspace(25.0, 31.0, 600)
    ax.plot(w, basin.gain(w), color="#5a5a5a", lw=1.6,
            label=f"one resonance: {basin.resonant_period:.2f} h, Q = {basin.q:.1f}")
    for name, value in admittances.items():
        fitted = name in FIT_ON
        ax.plot(speeds[name], value, "o", ms=6.5, mec="black", mew=1.2,
                mfc="black" if fitted else "white", zorder=3)
        dx, dy, ha = LABEL_OFFSETS.get(name, (0, 7, "center"))
        ax.annotate(name, (speeds[name], value), xytext=(dx, dy), textcoords="offset points",
                    ha=ha, fontsize=8)
    # Empty plots, for the legend only.
    ax.plot([], [], "o", mec="black", mfc="black", label="NOAA, used for the fit")
    ax.plot([], [], "o", mec="black", mfc="white", label="NOAA, held out as a test")

    if system is not None:
        for speed, color, name, ha in ((360 / system.m2_period, LUNAR_COLOR, "Moon's", "right"),
                                       (360 / system.s2_period, SOLAR_COLOR, "Sun's", "left")):
            ax.axvline(speed, color=color, lw=1.2, ls="--", zorder=1)
            ax.annotate(f"{name} tide\n×{float(basin.gain(speed)):.2f}", (speed, 10.4),
                        xytext=(-4 if ha == "right" else 4, 0), textcoords="offset points",
                        ha=ha, va="top", fontsize=8.5, color=color)

    ax.set_xlim(w[0], w[-1])
    ax.set_ylim(0, 10.8)
    ax.set_xlabel("speed (degrees per hour)")
    ax.set_ylabel("amplification (observed ÷ equilibrium)")
    top = ax.secondary_xaxis("top", functions=(speed_to_period, speed_to_period))
    top.set_xlabel("period (hours)", fontsize=9)
    ax.grid(alpha=0.25)
    ax.legend(loc="lower left", fontsize=8, frameon=False)
    fig.tight_layout()
    return fig


def main():
    """Render the GIF (or one still, or a live window) from the command line."""
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("material", nargs="?", default="cheese",
                    choices=[m for m in MATERIALS if m != "rock"],
                    help="what the second Moon is made of (default: cheese)")
    ap.add_argument("--days", type=float, default=15.0, help="days to animate (default 15)")
    ap.add_argument("--step", type=float, default=1.0, help="hours per frame (default 1)")
    ap.add_argument("--fps", type=int, default=20)
    ap.add_argument("--dpi", type=int, default=75)
    ap.add_argument("--out", help="default: docs/figures/tide_<material>.gif")
    ap.add_argument("--frame", type=float, help="save one still at this hour instead")
    ap.add_argument("--show", action="store_true", help="play on screen instead of saving")
    args = ap.parse_args()

    if not args.show:
        matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.animation import FuncAnimation, PillowWriter

    out = args.out or str(FIGURES / f"tide_{args.material}.gif")
    fig, update, t = build_figure(TideSystem.with_moon("rock"), TideSystem.with_moon(args.material),
                                  THE_BATTERY, args.days, args.step)
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)

    if args.frame is not None:
        if not 0 <= args.frame <= t[-1]:
            ap.error(f"--frame must be between 0 and {t[-1]:g} hours for a {args.days:g}-day window")
        update(int(np.searchsorted(t, args.frame)))
        still = os.path.splitext(out)[0] + "_frame.png"
        fig.savefig(still, dpi=args.dpi)
        print(f"Saved {still}")
        return

    anim = FuncAnimation(fig, update, frames=len(t), interval=1000 / args.fps, blit=False)
    if args.show:
        plt.show()
        return
    anim.save(out, writer=PillowWriter(fps=args.fps), dpi=args.dpi)
    print(f"Saved {out}  ({len(t)} frames, {args.days:g} days at {args.step:g} h/frame)")


if __name__ == "__main__":
    main()
