"""Animate the equilibrium tide: the real Moon beside a Moon made of something else.

Each panel looks down on the Earth from above the North Pole. The shaded shell is
the ocean along the parallel through the chosen site (The Battery's 40.7°N unless
told otherwise), with the tide exaggerated so it can be seen at all; the red dot is
the site being carried round by the Earth's spin. The Moon is drawn to scale in size
but not in distance.

build_figure() does all the drawing, and both this script and app.py call it.

Run: python3 animate.py                 (rock vs cheese, saves figures/tide_cheese.gif)
     python3 animate.py iron --days 8
     python3 animate.py cheese --show   (watch it live instead of saving)

ANIMATIONS.md shows the rendered results.
"""
import argparse
import math
import os

import matplotlib
import numpy as np

from objects import MATERIALS, THE_BATTERY, TideSystem

ORBIT_RADIUS = 2.35         # where the Moon is drawn, in Earth radii (not to scale)
SUN_RADIUS = 3.05           # where the Sun glyph sits
OCEAN_SHELL = 0.21          # mean ocean thickness as drawn, in Earth radii
MAX_BULGE = 0.17            # how far the real Moon's biggest tide sticks out, drawn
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
    is fitted so that system_a's largest tide at this site sticks out MAX_BULGE.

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


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("material", nargs="?", default="cheese",
                    choices=[m for m in MATERIALS if m != "rock"],
                    help="what the second Moon is made of (default: cheese)")
    ap.add_argument("--days", type=float, default=15.0, help="days to animate (default 15)")
    ap.add_argument("--step", type=float, default=1.0, help="hours per frame (default 1)")
    ap.add_argument("--fps", type=int, default=20)
    ap.add_argument("--dpi", type=int, default=75)
    ap.add_argument("--out", help="default: figures/tide_<material>.gif")
    ap.add_argument("--frame", type=float, help="save one still at this hour instead")
    ap.add_argument("--show", action="store_true", help="play on screen instead of saving")
    args = ap.parse_args()

    if not args.show:
        matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.animation import FuncAnimation, PillowWriter

    out = args.out or f"figures/tide_{args.material}.gif"
    fig, update, t = build_figure(TideSystem.with_moon("rock"), TideSystem.with_moon(args.material),
                                  THE_BATTERY, args.days, args.step)
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)

    if args.frame is not None:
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
