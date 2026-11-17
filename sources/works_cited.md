# Works Cited

Every source this project's data, constants, method and claims rest on, in MLA (9th
edition) style. In-text citations in [README.md](../README.md) point here. Web sources
show the date they were consulted. The NOAA data was downloaded on 6 October 2026, and
everything else was checked on 17 November 2026.

Cartwright, D. E., and A. C. Edden. "Corrected Tables of Tidal Harmonics." *Geophysical
Journal of the Royal Astronomical Society*, vol. 33, no. 3, 1973, pp. 253–64,
https://doi.org/10.1111/j.1365-246X.1973.tb03420.x.

Cartwright, D. E., and R. J. Tayler. "New Computations of the Tide-Generating Potential."
*Geophysical Journal of the Royal Astronomical Society*, vol. 23, no. 1, 1971, pp. 45–73,
https://doi.org/10.1111/j.1365-246X.1971.tb01803.x.

Connell, Jon. *numbers-parser*. Python package, GitHub, github.com/masaccio/numbers-parser.
Accessed 9 Oct. 2026.

Doodson, A. T. "The Harmonic Development of the Tide-Generating Potential." *Proceedings of
the Royal Society of London. Series A, Containing Papers of a Mathematical and Physical
Character*, vol. 100, no. 704, 1921, pp. 305–29, https://doi.org/10.1098/rspa.1921.0088.

Garrett, C. J. R., and W. H. Munk. "The Age of the Tide and the 'Q' of the Oceans." *Deep
Sea Research and Oceanographic Abstracts*, vol. 18, no. 5, 1971, pp. 493–503,
https://doi.org/10.1016/0011-7471(71)90073-8.

"Harmonic Constituents." *Tides & Currents*, National Oceanic and Atmospheric
Administration, Center for Operational Oceanographic Products and Services, station
8518750, The Battery, NY,
api.tidesandcurrents.noaa.gov/mdapi/prod/webapi/stations/8518750/harcon.json. Accessed 6
Oct. 2026.

Harris, Charles R., et al. "Array Programming with NumPy." *Nature*, vol. 585, no. 7825,
2020, pp. 357–62, https://doi.org/10.1038/s41586-020-2649-2.

Hunter, John D. "Matplotlib: A 2D Graphics Environment." *Computing in Science &
Engineering*, vol. 9, no. 3, 2007, pp. 90–95, https://doi.org/10.1109/MCSE.2007.55.

"Ice - Thermal Properties." *The Engineering ToolBox*, 2004,
www.engineeringtoolbox.com/ice-thermal-properties-d_576.html. Accessed 17 Nov. 2026.

"Iron." *PubChem*, National Center for Biotechnology Information, U.S. National Library of
Medicine, pubchem.ncbi.nlm.nih.gov/element/Iron. Accessed 17 Nov. 2026.

Munk, W. H., and D. E. Cartwright. "Tidal Spectroscopy and Prediction." *Philosophical
Transactions of the Royal Society of London. Series A, Mathematical and Physical
Sciences*, vol. 259, no. 1105, 1966, pp. 533–81, https://doi.org/10.1098/rsta.1966.0024.

"Newtonian Constant of Gravitation." *The NIST Reference on Constants, Units, and
Uncertainty*, National Institute of Standards and Technology, 2022 CODATA recommended
values, physics.nist.gov/cgi-bin/cuu/Value?bg. Accessed 17 Nov. 2026.

*Streamlit*. Snowflake Inc., streamlit.io. Accessed 17 Nov. 2026.

Sutterley, Tyler C., et al. "cte1973_tab.txt." *pyTMD*, GitHub, 4 Sept. 2025,
github.com/pyTMD/pyTMD/blob/535dea8dfba6a2a88fbb39bbe254a6c9c2610e5c/pyTMD/data/cte1973_tab.txt.
Accessed 17 Nov. 2026.

---. "pyTMD: Python-Based Tidal Prediction Software." *Journal of Open Source Software*,
vol. 10, no. 116, 2025, p. 8566, https://doi.org/10.21105/joss.08566.

"Tidal Variations - The Influence of Position and Distance." *Tides and Water Levels*,
NOAA's National Ocean Service Education,
oceanservice.noaa.gov/education/tutorial_tides/tides06_variations.html. Accessed 17 Nov.
2026.

"Water Levels." *Tides & Currents*, National Oceanic and Atmospheric Administration,
Center for Operational Oceanographic Products and Services, station 8518750, The Battery,
NY, verified hourly heights, 1 Jan.–31 Dec. 2024,
tidesandcurrents.noaa.gov/waterlevels.html?id=8518750. Accessed 6 Oct. 2026.

"What Causes Tides?" *Tides and Water Levels*, NOAA's National Ocean Service Education,
oceanservice.noaa.gov/education/tutorial_tides/tides02_cause.html. Accessed 17 Nov. 2026.

Williams, David R. "Earth Fact Sheet." *NASA Space Science Data Coordinated Archive*, NASA
Goddard Space Flight Center, 15 Nov. 2024,
nssdc.gsfc.nasa.gov/planetary/factsheet/earthfact.html. Accessed 17 Nov. 2026.

---. "Moon Fact Sheet." *NASA Space Science Data Coordinated Archive*, NASA Goddard Space
Flight Center, 11 Jan. 2024, nssdc.gsfc.nasa.gov/planetary/factsheet/moonfact.html.
Accessed 17 Nov. 2026.

---. "Sun Fact Sheet." *NASA Space Science Data Coordinated Archive*, NASA Goddard Space
Flight Center, 9 May 2024, nssdc.gsfc.nasa.gov/planetary/factsheet/sunfact.html. Accessed
17 Nov. 2026.

Zetler, Bernard D. "Radiational Ocean Tides along the Coasts of the United States."
*Journal of Physical Oceanography*, vol. 1, no. 1, 1971, pp. 34–38,
https://doi.org/10.1175/1520-0485(1971)001<0032:ROTATC>2.0.CO;2.

---

## What each source is used for

| Source (in-text form) | Used for | Where |
|---|---|---|
| "Water Levels" | The 8,784 hourly water levels for 2024 | `data/battery_hourly_2024.csv`, `data/raw/battery_hourly_2024.csv.numbers` |
| "Harmonic Constituents" | NOAA's 37 published constituents for the station (amplitude, phase, speed) | `data/battery_harcon.csv`, `data/raw/battery_harcon.json` |
| Connell | Reading the Apple Numbers download to write the cleaned CSV | `data/battery_hourly_2024.csv` |
| Cartwright and Edden; Sutterley et al., "cte1973_tab.txt" | The equilibrium amplitudes H of the nine semidiurnal tides | `data/cartwright_edden_1973_semidiurnal.csv`, `objects.equilibrium_amplitude` |
| Cartwright and Tayler | The harmonic expansion and normalisation that Cartwright and Edden correct | `objects.equilibrium_amplitude` |
| Sutterley et al., "pyTMD" | The software the coefficient file comes from | `data/README.md` |
| Doodson | The coefficients in the plan's first admittance table (unnormalised, since corrected) | `plan_of_work.md`, README caveats |
| Munk and Cartwright | Admittance and the response method (the "NOAA measured" row), and the radiational tide | README "The harbour's resonance", app expander |
| Zetler | Radiational tides on US coasts, the likely reason S2 is weaker than the fit predicts | README "The harbour's resonance" |
| Garrett and Munk | The "age of the tide", the phase delay one oscillator can't reproduce | README caveats |
| Williams, "Earth Fact Sheet", "Moon Fact Sheet", "Sun Fact Sheet" | Masses, radii, distances, orbital and rotation periods, the Moon's density (3.344 g/cm³) | `objects.py` constants, `MATERIALS["rock"]` |
| "Newtonian Constant of Gravitation" | G | `objects.G` |
| "Iron" | Density of iron, 7.874 g/cm³ (7.87 used) | `MATERIALS["iron"]` |
| "Ice - Thermal Properties" | Density of ice at 0 °C, 0.9162 g/cm³ (0.92 used) | `MATERIALS["ice"]` |
| "What Causes Tides?" | The Sun's tide-raising force is about half the Moon's (the 2.2 validation target) | README "How I know it's right" |
| "Tidal Variations" | Two spring and two neap tides per lunar month (the 14.77-day target) | README "How I know it's right" |
| Harris et al.; Hunter; *Streamlit* | The numerical, plotting and web-app libraries | all code |

**Not yet sourced.** The cheese density, 1.10 g/cm³, is the proposal's working value for a
hard cheese. No source checked so far gives that number directly. Iezzi, Locci and
Mucchetti ("Cheese True Density Prediction by Linear Equations," *Journal of Food Process
Engineering*, 2013) measured the true density of 22 cheeses, but its abstract quotes no
values, so it isn't cited here until its tables have been checked.
