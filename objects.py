"""Objects for the cheese-Moon tide simulator: the Earth, the bodies that pull on
it, and the ocean surface those pulls raise.

Nothing here draws or prints, so both the analysis scripts and the animation can
import the same physics:

    from objects import TideSystem, THE_BATTERY, MATERIALS

    real   = TideSystem.with_moon("rock")
    cheese = TideSystem.with_moon("cheese")
    t = np.arange(30 * 24, dtype=float)              # hours from the epoch
    height = cheese.tide_at(THE_BATTERY, t)          # metres
"""
import csv
import math
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent                 # data files live next to this file

G = 6.674e-11
EARTH_MASS, EARTH_RADIUS = 5.972e24, 6.371e6            # kg, m
MOON_RADIUS, MOON_DISTANCE = 1.7374e6, 3.844e8          # m, m
MOON_PERIOD_DAYS = 27.3217                              # sidereal month, real Moon
SUN_MASS, SUN_DISTANCE, YEAR_DAYS = 1.989e30, 1.496e11, 365.2564
SIDEREAL_DAY_H = 23.9345

# Validation targets from the proposal, for TideSystem.validate().
TARGETS = {
    "lunar/solar force ratio": 2.2,
    "M2 period (h)": 12.42,
    "spring-neap cycle (d)": 14.77,
    "massless-Moon period (h)": 12.00,
}


@dataclass(frozen=True)
class Material:
    """What a moon is made of. Density sets the mass, and so the tide."""
    name: str
    density: float       # g/cm^3
    color: str
    label: str           # short name for a legend or an axis title
    headline: str        # how to say it in a sentence


MATERIALS = {
    m.name: m for m in (
        Material("rock", 3.34, "#9e9e9e", "rock", "The real Moon"),
        Material("cheese", 1.10, "#f2c14e", "cheese", "If the Moon were made of cheese"),
        Material("ice", 0.92, "#56a7c4", "ice", "If the Moon were made of ice"),
        Material("iron", 7.87, "#8c5a4a", "iron", "If the Moon were made of iron"),
        Material("none", 0.00, "#9467bd", "massless", "If the Moon had no mass at all"),
    )
}


@dataclass(frozen=True)
class Site:
    """A place on Earth where we ask for the tide."""
    name: str
    latitude: float      # degrees N
    longitude: float     # degrees E, only sets the phase of the tide here


THE_BATTERY = Site("The Battery, NY", 40.70, -74.02)


@dataclass
class Body:
    """Anything with mass and a radius: the Earth, a moon, the Sun."""
    name: str
    mass: float          # kg
    radius: float        # m
    color: str = "#9e9e9e"

    @property
    def density(self):
        """Mean density in g/cm^3."""
        return self.mass / (4 / 3 * math.pi * self.radius**3) / 1000

    @property
    def surface_gravity(self):
        """m/s^2."""
        return G * self.mass / self.radius**2

    @property
    def central_pressure(self):
        """Pressure at the centre (Pa) for a uniform sphere: 3GM^2 / (8 pi R^4).

        This is the cheap way to ask whether a cheese Moon could hold itself up.
        """
        return 3 * G * self.mass**2 / (8 * math.pi * self.radius**4)


@dataclass
class Orbiter(Body):
    """A body that goes round the Earth (or appears to) and raises a tide."""
    distance: float = 0.0        # m from Earth's centre
    period_days: float = 1.0     # orbital period as seen from Earth
    phase_deg: float = 0.0       # where it sits at t = 0

    def angle(self, t_hours):
        """Direction of the body from Earth's centre, radians from +x."""
        return math.radians(self.phase_deg) + 2 * math.pi * np.asarray(t_hours) / (self.period_days * 24)

    def position(self, t_hours):
        """(x, y) in metres, Earth's centre at the origin."""
        a = self.angle(t_hours)
        return self.distance * np.cos(a), self.distance * np.sin(a)

    @property
    def tide_scale(self):
        """Equilibrium tide height scale (m): (M / M_earth) * R_earth^4 / d^3."""
        return self.mass / EARTH_MASS * EARTH_RADIUS**4 / self.distance**3

    def tide_height(self, cos_zenith):
        """Equilibrium tide (m) at a point whose angle from the body has this cosine."""
        return self.tide_scale * 1.5 * (np.asarray(cos_zenith)**2 - 1 / 3)


@dataclass
class Moon(Orbiter):
    """A moon of the real Moon's size, made of whatever you like."""
    material: Material = field(default_factory=lambda: MATERIALS["rock"])

    @classmethod
    def of(cls, material):
        """Moon.of("cheese") or Moon.of(MATERIALS["cheese"])."""
        if isinstance(material, str):
            material = MATERIALS[material]
        return cls.from_density(material.density, material=material)

    @classmethod
    def from_density(cls, density_g_cm3, material=None, phase_deg=0.0):
        """Any density in g/cm^3, for the simulator's slider."""
        volume = 4 / 3 * math.pi * MOON_RADIUS**3
        mass = volume * density_g_cm3 * 1000
        real_mass = volume * MATERIALS["rock"].density * 1000
        # Same orbit radius; Kepler's third law gives T^2 ~ 1 / (M_earth + M_moon),
        # so a lighter Moon takes slightly longer to go round.
        period = MOON_PERIOD_DAYS * math.sqrt((EARTH_MASS + real_mass) / (EARTH_MASS + mass))
        if material is None:
            material = Material(f"{density_g_cm3:.2f} g/cm3", density_g_cm3, "#f2c14e",
                                f"{density_g_cm3:.2f} g/cm³",
                                f"If the Moon had a density of {density_g_cm3:.2f} g/cm³")
        return cls(name="moon", mass=mass, radius=MOON_RADIUS,
                   color=material.color, distance=MOON_DISTANCE,
                   period_days=period, phase_deg=phase_deg, material=material)

    @property
    def mass_fraction(self):
        """Mass as a fraction of the real Moon's."""
        return self.density / MATERIALS["rock"].density


@dataclass
class Sun(Orbiter):
    """The Sun, treated as going round the Earth once a year."""

    @classmethod
    def real(cls, phase_deg=0.0):
        return cls(name="sun", mass=SUN_MASS, radius=6.957e8, color="#f6a700",
                   distance=SUN_DISTANCE, period_days=YEAR_DAYS, phase_deg=phase_deg)


@dataclass
class Earth(Body):
    """The Earth, spinning under the tidal bulges."""
    rotation_hours: float = SIDEREAL_DAY_H

    @classmethod
    def real(cls):
        return cls(name="earth", mass=EARTH_MASS, radius=EARTH_RADIUS, color="#3f7fbf")

    def spin_angle(self, t_hours):
        """How far the Earth has turned, radians."""
        return 2 * math.pi * np.asarray(t_hours) / self.rotation_hours

    def site_angle(self, site, t_hours):
        """Where a site has been carried to, radians from +x in a fixed frame."""
        return self.spin_angle(t_hours) + math.radians(site.longitude)


@dataclass
class Ocean:
    """The waves on the planet: the equilibrium tide surface Earth's ocean takes on.

    Heights are metres above mean sea level. The two bulges (one facing each
    pulling body, one on the far side) stay put while the Earth turns under them,
    which is why a site sees two high tides a day.
    """
    earth: Earth
    bodies: list

    def height(self, latitude, angle, t_hours):
        """Tide height (m) at a point at this latitude and fixed-frame angle."""
        return sum(self.contributions(latitude, angle, t_hours).values())

    def contributions(self, latitude, angle, t_hours):
        """Tide height (m) per body, so the lunar and solar parts can be drawn apart."""
        cos_lat = math.cos(math.radians(latitude))
        angle = np.asarray(angle, dtype=float)
        out = {}
        for body in self.bodies:
            cos_zenith = cos_lat * np.cos(angle - body.angle(t_hours))
            out[body.name] = body.tide_height(cos_zenith)
        return out

    def profile(self, t_hours, latitude=0.0, n=361):
        """Tide height all the way round a circle of latitude, for drawing.

        Returns (angles in radians, heights in metres), first point repeated at
        the end so the curve closes.
        """
        angles = np.linspace(0, 2 * math.pi, n)
        return angles, self.height(latitude, angles, t_hours)

    def at_site(self, site, t_hours):
        """Tide height (m) at a site, as it is carried round by Earth's spin."""
        return self.height(site.latitude, self.earth.site_angle(site, t_hours), t_hours)


@dataclass
class TideSystem:
    """Earth, a Moon and the Sun, plus the ocean they pull on."""
    earth: Earth
    moon: Moon
    sun: Sun
    ocean: Ocean = None

    def __post_init__(self):
        if self.ocean is None:
            self.ocean = Ocean(self.earth, [self.moon, self.sun])

    @classmethod
    def with_moon(cls, material="rock", sun_phase_deg=0.0, moon_phase_deg=0.0):
        """TideSystem.with_moon("cheese"), or pass a density in g/cm^3."""
        moon = (Moon.from_density(material, phase_deg=moon_phase_deg)
                if isinstance(material, (int, float))
                else Moon.of(material))
        moon.phase_deg = moon_phase_deg
        return cls(Earth.real(), moon, Sun.real(sun_phase_deg))

    def tide_at(self, site, t_hours):
        """Total tide height (m) at a site."""
        return self.ocean.at_site(site, t_hours)

    def parts_at(self, site, t_hours):
        """{"moon": ..., "sun": ...} tide heights (m) at a site."""
        angle = self.earth.site_angle(site, t_hours)
        return self.ocean.contributions(site.latitude, angle, t_hours)

    @property
    def force_ratio(self):
        """Lunar tidal force over solar. About 2.2 for the real Moon."""
        return self.moon.tide_scale / self.sun.tide_scale

    def semidiurnal_period(self, body):
        """Hours between successive high tides from one body (M2 for the Moon,
        S2 for the Sun): half a day of the Earth turning relative to that body."""
        per_hour = 1 / self.earth.rotation_hours - 1 / (body.period_days * 24)
        return 0.5 / per_hour

    @property
    def m2_period(self):
        return self.semidiurnal_period(self.moon)

    @property
    def s2_period(self):
        return self.semidiurnal_period(self.sun)

    @property
    def synodic_month_days(self):
        """New Moon to new Moon."""
        return 1 / (1 / self.moon.period_days - 1 / self.sun.period_days)

    @property
    def spring_neap_days(self):
        """Spring tide to spring tide: half a synodic month. About 14.77 days."""
        return self.synodic_month_days / 2

    def validate(self):
        """Measured value against each target in TARGETS, all worked out analytically."""
        massless = TideSystem.with_moon("none")
        return {
            "lunar/solar force ratio": self.force_ratio,
            "M2 period (h)": self.m2_period,
            "spring-neap cycle (d)": self.spring_neap_days,
            "massless-Moon period (h)": massless.s2_period,
        }


@dataclass
class Observations:
    """The NOAA hourly water levels at The Battery (metres, mean not removed)."""
    site: Site
    times: np.ndarray            # hours from the first row
    levels: np.ndarray           # m

    @classmethod
    def load(cls, path=HERE / "battery_hourly_2024.csv", site=THE_BATTERY):
        with open(path) as f:
            levels = np.array([float(r["water_level_m"]) for r in csv.DictReader(f)])
        return cls(site, np.arange(len(levels), dtype=float), levels)

    @property
    def anomaly(self):
        """Water level with its mean taken out, to compare with a tide model."""
        return self.levels - self.levels.mean()


@dataclass
class HarmonicTable:
    """NOAA's published harmonic constituents for the station (amplitudes in metres)."""
    amplitudes: dict             # name -> m
    phases_gmt: dict             # name -> degrees
    speeds: dict                 # name -> degrees/hour

    @classmethod
    def load(cls, path=HERE / "battery_harcon.csv"):
        amp, pha, spd = {}, {}, {}
        with open(path) as f:
            for row in csv.DictReader(f):
                amp[row["name"]] = float(row["amplitude_m"])
                pha[row["name"]] = float(row["phase_gmt_deg"])
                spd[row["name"]] = float(row["speed_deg_per_hr"])
        return cls(amp, pha, spd)

    def predict(self, t_hours):
        """h(t) = sum A cos(speed*t - phase), with t in hours UTC from the epoch.

        No node factors or equilibrium arguments, so this is the shape of the
        tide rather than a NOAA-grade prediction.
        """
        t = np.asarray(t_hours, dtype=float)
        out = np.zeros_like(t)
        for name, a in self.amplitudes.items():
            out += a * np.cos(np.radians(self.speeds[name] * t - self.phases_gmt[name]))
        return out
