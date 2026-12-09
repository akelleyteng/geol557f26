"""Writes GEOL557A_Final_ColoradoRiver_WaterStress_v4.ipynb (v4: peer-review revisions on the v3 structure).

Run from final_project_solo/:  python scripts/make_notebook_v4.py
The v1 notebook and its builder (scripts/make_notebook.py) are kept unchanged for comparison.
"""
import nbformat as nbf

cells = []
md = lambda s: cells.append(nbf.v4.new_markdown_cell(s.strip("\n")))
code = lambda s: cells.append(nbf.v4.new_code_cell(s.strip("\n")))

# ==============================================================================================
md(r"""
# Does a basin-level water stress score see a shared, over-allocated river?

**Amanda Kelley-Teng** · GEOL 557A Earth Resource Data Science · Colorado School of Mines · Fall 2026 · Solo final project (draft for peer review)

---

### Abstract

Water stress screens such as WRI Aqueduct compare demand with supply inside each sub-basin, so they cannot see a shared river that has been promised more water than it carries. This study tests that gap on the Colorado River with Reclamation natural-flow and consumptive-use records, GRACE/GRACE-FO storage, three GLDAS land-surface models, reservoir gauges and records of deliveries to Mexico. Aqueduct places 93% of the Upper Basin at Low or Low-Medium depletion, but counting the 7.5 MAF the Upper Basin must deliver at Lees Ferry raises its depletion to 0.96 of natural flow for 2000 to 2024, which is Extremely High. From 2002 to 2020 the mainstem deficit of 0.83 to 1.12 MAF a year was paid from reservoir storage, and the Lower Basin lost 1.25 to 1.31 km³ of groundwater a year across all three land-surface models. Water passed Morelos Dam into the delta in volume only when supply exceeded use and Lake Mead and Lake Powell were nearly full (a median of 7.2 MAF in those eight years, all before 2000, against about 63,000 acre-feet in all other years). The score registers stress where water is used and misses the source the promises draw on, so a screen for a site on a shared river needs the source's allocation ratio and storage trend beside the local score.

### Hypothesis

A basin-level water stress score understates the risk of a shared, over-allocated river, because it compares physical demand with supply inside each sub-basin and never compares the water a river has been promised with the water it carries. The score therefore registers stress where the water is used and misses the source that the promises draw on. When promises exceed supply, the shortfall has to come from somewhere. On the Colorado River, it should come out of reservoirs and soil in the Upper Basin headwaters, out of groundwater in the Lower Basin aquifers, and out of the flow that once reached the delta in Mexico, while the Upper Basin that supplies the river scores as barely used.

If the hypothesis is right, the Colorado River Basin should show three things.

1. **Over-allocation that the score does not see.** Legal allocations exceed natural flow by a growing margin, while Aqueduct scores the source region (the Upper Basin) and a major importing city (Las Vegas) as low stress.
2. **A shortfall paid from storage.** Reservoirs and groundwater lose water at a rate comparable to the gap between actual consumptive use (plus reservoir evaporation) and natural flow, and the steepest loss is in groundwater, the part of storage that recovers slowest.
3. **A shortfall paid by the river itself.** Water reaches the Colorado River Delta in volume only in years when the river carries more than it has been promised, so in an over-allocated river the delta receives almost nothing and its riparian ecosystem depends on rare surplus years.

""")

# ==============================================================================================
md(r"""
## 1. Introduction

Site screens for water-intensive infrastructure such as AI data centers usually start with the WRI Aqueduct baseline water stress score. The score is the ratio of water demand to available renewable supply in the sub-basin around a site, averaged over 1979 to 2019. Demand in the score is modeled water use by sector in each sub-basin (Kuzma et al., 2023), so a legal commitment to deliver water downstream is not part of it.

The Colorado River is an obvious example of where those gaps are visible. The 1922 Compact and the 1944 treaty with Mexico allocate 16.5 million acre-feet (MAF) a year (7.5 MAF to each basin and 1.5 MAF to Mexico). Natural flow at Lees Ferry averaged about 14.6 MAF from 1906 to 2024 and about 12.4 MAF from 2000 to 2024 (Congressional Research Service, 2026). The river also supplies cities outside its basin. Las Vegas takes about 90% of its water from Lake Mead, Phoenix about 40% through the Central Arizona Project, Southern California about 20 to 25% through the Colorado River Aqueduct, and Denver about 50% from West Slope tributaries.

GRACE and GRACE-FO measure changes in the mass of water stored on land, so they show where a shortfall is being paid from storage. Subtracting reservoir storage (Reclamation gauges) and soil moisture plus snow (the GLDAS land-surface model) from total storage leaves an estimate of groundwater change. Flow at the Mexican border shows how much of the river is left for the delta.

These three records, together with the Aqueduct scores for the same basin, test the hypothesis above.
""")

# ==============================================================================================
md(r"""
## 2. Methods

### 2.1 Data

| # | Dataset | What it gives | Period |
|---|---|---|---|
| 1 | NASA JPL GRACE and GRACE-FO Mascon RL06.3Mv04 | Monthly terrestrial water storage (TWS) anomaly, 3° mascons on a 0.5° grid | Apr 2002 to Sep 2026 |
| 2 | NASA GLDAS v2.1 monthly: Noah 0.25° (main analysis), VIC and CLSM 1.0° (model check) | Soil moisture over the full model column, snow water equivalent, canopy water | Mar 2002 to Aug 2026 |
| 3 | Bureau of Reclamation RISE | Daily storage at nine reservoirs (Mead, Powell, Flaming Gorge, Navajo, Blue Mesa, Fontenelle, Morrow Point, Mohave, Havasu); 1 January storage at Mead and Powell | 2000 to 2026; 1971 to 2026 |
| 4 | Bureau of Reclamation natural flow data | Annual natural flow (the flow the river would carry without dams and diversions) at Lees Ferry by water year, and above Imperial Dam by calendar year through 2020 | 1906 to 2024 |
| 5 | Reclamation Lower Colorado consumptive uses and losses data release (Mexico sheet) and IBWC annual Colorado River salinity reports | Deliveries to Mexico, including water passing Morelos Dam in excess of the treaty (the water left for the channel below the last diversion) and the 2014 pulse flow | 1971 to 2024 |
| 6 | WRI Aqueduct 4.0 baseline annual | Baseline water stress (BWS), baseline water depletion (BWD) and groundwater table decline (GTD) by sub-basin, in the U.S. and Mexico | 1979 to 2019 average |
| 7 | USGS Watershed Boundary Dataset, HU2 regions 14 and 15 | Upper and Lower Colorado Basin boundaries | Current |
| 8 | Bureau of Reclamation consumptive uses and losses (Upper Basin recalculated release and Lower Basin data release, both 1971 to 2024) | Annual consumptive use by basin, state and tributary, reservoir evaporation, and deliveries to Mexico | 1971 to 2024 (2021 to 2024 provisional) |

The notebook downloads a processed bundle from GitHub, so it runs in Colab with no login.
""")

code(r"""
import importlib, subprocess, sys

# Colab ships pandas, numpy, matplotlib, scikit-learn and statsmodels; geopandas, pyogrio and a
# netCDF reader are installed only if the running environment lacks them.
for module, pip_name in [("geopandas", "geopandas"), ("pyogrio", "pyogrio"), ("netCDF4", "netCDF4"),
                         ("statsmodels", "statsmodels"), ("sklearn", "scikit-learn")]:
    try:
        importlib.import_module(module)
    except ImportError:
        subprocess.run([sys.executable, "-m", "pip", "install", "-q", pip_name], check=True)

import urllib.request
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
import xarray as xr
import geopandas as gpd
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
import matplotlib.ticker as mticker
from matplotlib.patches import FancyArrowPatch, Patch
from matplotlib.lines import Line2D
import statsmodels.api as sm
from scipy import stats
from shapely.geometry import box
from IPython.display import display, Markdown
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import GroupKFold, cross_val_predict
from sklearn.metrics import mean_absolute_error, r2_score

warnings.filterwarnings("ignore", category=RuntimeWarning)   # pyogrio notes about multi-part polygons
warnings.filterwarnings("ignore", category=FutureWarning)
pd.set_option("display.width", 140)
RNG = 557                                                     # fixed seed for the random forest and bootstrap

# Data location. A clone of the repo already has data/; Colab downloads it from GitHub.
BRANCH = "final-project-solo"
REPO_RAW = f"https://raw.githubusercontent.com/akelleyteng/geol557f26/{BRANCH}/final_project_solo/data/"
DATA, OUT, FIG = Path("data"), Path("output"), Path("figures")
for p in (DATA, OUT, FIG):
    p.mkdir(exist_ok=True)
FILES = {
    "grace": "grace_jpl_mascon_rl063v4_west.nc",
    "gldas": "gldas_noah025_m21_colorado_subset_200203_202608.csv.gz",
    "wbd": "wbd_huc2_14_15_colorado.geojson",
    "rise": "rise_colorado_reservoirs_storage_daily_2000_2026.csv",
    "aqueduct": "aqueduct40_baseline_west.gpkg",
    "states": "states_west.geojson",
    "nf_lf": "usbr_natural_flow_lees_ferry_wy_1906_2024.csv",
    "nf_cy": "usbr_natural_flow_cy_leesferry_imperial_1906_2020.csv",
    "cul": "cul_annual_summary.csv",
    "cul_long": "cul_annual_long.csv",
    "mexico": "mexico_deliveries_1971_2024.csv",
    "border": "border_flow_annual.csv",
    "gldas_ens": "gldas_vic_clsm10_basin_km3_200203_202608.csv",
    "use": "cul_system_use_1971_2024.csv",
    "storage": "rise_mead_powell_jan1_storage_1971_2026.csv",
}
for name in FILES.values():
    if not (DATA / name).exists():
        print("downloading", name)
        urllib.request.urlretrieve(REPO_RAW + name, DATA / name)

# Figure style: thin marks, recessive grid, text in neutral inks, fixed categorical colours per entity.
INK, INK2, GRID, MUTED = "#191919", "#666666", "#e7e7e7", "#c2c2c2"
C = {"TWS": INK, "GW": "#257de0", "SM": "#f47230", "RES": "#00b894", "SWE": "#f2a600"}
UCOL = {"Upper Basin use": "#6a4ce2", "Lower Basin mainstem use": "#ee7fac", "Deliveries to Mexico": "#008a17",
        "Reservoir evaporation": "#f2a600"}
plt.rcParams.update({"figure.dpi": 110, "axes.edgecolor": MUTED, "axes.labelcolor": INK2, "xtick.color": INK2,
                     "ytick.color": INK2, "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6,
                     "axes.titlelocation": "left", "axes.titlesize": 10, "axes.titleweight": "bold", "font.size": 9,
                     "axes.spines.top": False, "axes.spines.right": False, "legend.frameon": False})
EA = "EPSG:5070"                 # CONUS Albers equal-area, for every area calculation
KM3_PER_AF = 1233.48184e-9       # 1 acre-foot = 1,233.48 m^3
KM3_PER_MAF = KM3_PER_AF * 1e6
ALLOC = 16.5                     # MAF a year: 7.5 Upper + 7.5 Lower (Compact) + 1.5 Mexico (1944 treaty)
print({m.__name__: m.__version__ for m in [np, pd, xr, gpd, sm]})
""")

md(r"""
**Import.** GRACE `lwe_thickness` is the TWS anomaly in cm about the 2004 to 2009 mean. The GLDAS OPeNDAP export stores one row per month, variable and latitude row, followed by 68 values from west to east, with `-9999` for ocean and missing cells. The Reclamation and IBWC tables are annual.
""")

code(r"""
grace = xr.open_dataset(DATA / FILES["grace"])
months = pd.PeriodIndex(pd.to_datetime(grace.time.values), freq="M")
missing = pd.period_range(months.min(), months.max(), freq="M").difference(months)
print(f"GRACE: {grace.sizes['time']} months, {months.min()} to {months.max()}; reference period {grace.attrs['time_mean_removed']}; "
      f"{len(missing)} months missing (longest gap Jul 2017 to May 2018)")

gldas_raw = pd.read_csv(DATA / FILES["gldas"], comment="#", header=None)
gldas_raw.columns = ["yyyymm", "var", "row"] + list(range(68))
print("GLDAS:", gldas_raw.shape, "| months", gldas_raw.yyyymm.min(), "to", gldas_raw.yyyymm.max())

basins = gpd.read_file(DATA / FILES["wbd"])[["huc2", "name", "areasqkm", "geometry"]]
basins["basin"] = basins.huc2.astype(str).map({"14": "Upper", "15": "Lower"})
rise = pd.read_csv(DATA / FILES["rise"], parse_dates=["date"])
aq = gpd.read_file(DATA / FILES["aqueduct"])
states = gpd.read_file(DATA / FILES["states"])
# The state outlines were dissolved from Aqueduct sub-basins and keep hairline slivers; a 2 km close removes them.
states["geometry"] = states.to_crs(EA).buffer(2000).buffer(-2000).to_crs(4326)
print("RISE:", rise.shape, rise.date.min().date(), "to", rise.date.max().date(), "| Aqueduct polygons:", len(aq),
      aq.gid_1.str[:3].value_counts().to_dict())

nf = pd.read_csv(DATA / FILES["nf_lf"], comment="#").set_index("water_year").natural_flow_af / 1e6           # MAF, water year
cy = pd.read_csv(DATA / FILES["nf_cy"], comment="#").set_index("calendar_year") / 1e6                       # MAF, calendar year
cul = pd.read_csv(DATA / FILES["cul"]).drop(columns="source_notes").set_index("year") / 1e3                 # MAF
cul_long = pd.read_csv(DATA / FILES["cul_long"])
mex = pd.read_csv(DATA / FILES["mexico"], comment="#").set_index("year")                                    # acre-feet
border = pd.read_csv(DATA / FILES["border"])
pulse = border[border.station.str.contains("pulse flow")].set_index("year").annual_af                      # 2014 only
other = border[border.station.str.startswith("Other water")].set_index("year").annual_af                   # IBWC "other water"
use = pd.read_csv(DATA / FILES["use"], comment="#").set_index("year") / 1e6                                 # MAF, 1971-2024
st_jan1 = pd.read_csv(DATA / FILES["storage"], comment="#").set_index("year") / 1e6                         # MAF, Mead and Powell
gl_ens = pd.read_csv(DATA / FILES["gldas_ens"], comment="#")                                               # VIC, CLSM basin km^3
print(f"Natural flow: Lees Ferry WY {nf.index.min()} to {nf.index.max()}, above Imperial CY {cy.index.min()} to {cy.index.max()}; "
      f"CU&L {cul.index.min()} to {cul.index.max()}; deliveries to Mexico {mex.index.min()} to {mex.index.max()}")
""")

md(r"""
**Study area.** Figure 1 places the three records on the map: the reservoirs that GRACE storage is corrected for, the points where natural flow is measured, Morelos Dam (the last diversion), and the cities outside the basin that import its water.
""")

code(r"""
reservoirs = pd.DataFrame({
    "name": ["Lake Powell", "Lake Mead", "Flaming Gorge", "Navajo", "Blue Mesa", "Fontenelle", "Morrow Point", "Lake Mohave", "Lake Havasu"],
    "reservoir": ["powell", "mead", "flaming_gorge", "navajo", "blue_mesa", "fontenelle", "morrow_point", "mohave", "havasu"],
    "lon": [-111.4844, -114.7374, -109.57304, -107.53047, -107.3355, -110.09665, -107.50955, -114.5694, -114.1385],
    "lat": [36.9375, 36.0163, 40.97789, 36.85932, 38.4527, 42.05781, 38.44437, 35.1979, 34.2964]})
points = pd.DataFrame({"name": ["Lees Ferry", "Imperial Dam", "Morelos Dam"],           # approximate locations
                       "lon": [-111.588, -114.465, -114.729], "lat": [36.865, 32.883, 32.706]})
cities = gpd.GeoDataFrame({"city": ["Las Vegas", "Phoenix", "Los Angeles", "San Diego", "Denver", "Colorado Springs"],
                           "lon": [-115.14, -112.07, -118.24, -117.16, -104.99, -104.82],
                           "lat": [36.17, 33.45, 34.05, 32.72, 39.74, 38.83]})
cities = cities.set_geometry(gpd.points_from_xy(cities.lon, cities.lat), crs=4326)
routes = [((-114.74, 36.02), "Las Vegas", 0.15), ((-114.14, 34.30), "Phoenix", -0.2), ((-114.14, 34.30), "Los Angeles", 0.15),
          ((-114.14, 34.30), "San Diego", 0.2), ((-106.2, 39.5), "Denver", -0.25), ((-106.3, 39.2), "Colorado Springs", 0.25)]

def frame(ax, xlim=(-120.5, -103.5), ylim=(30.6, 43.9)):
    states.boundary.plot(ax=ax, color="#9c9c9c", lw=0.5)
    ax.set(xlim=xlim, ylim=ylim, aspect=1.2, xlabel="", ylabel="")
    ax.set_xticks([]); ax.set_yticks([]); ax.grid(False)
    for s in ax.spines.values():
        s.set_visible(False)

fig, ax = plt.subplots(figsize=(8.5, 7.2))
basins.plot(ax=ax, color=basins.basin.map({"Upper": "#cce3fd", "Lower": "#fde0cc"}), edgecolor=INK, lw=1.2)
frame(ax)
for (x0, y0), c, rad in routes:
    r = cities.set_index("city").loc[c]
    ax.add_patch(FancyArrowPatch((x0, y0), (r.lon, r.lat), connectionstyle=f"arc3,rad={rad}", arrowstyle="-|>",
                                 mutation_scale=11, color="#257de0", lw=1.4, zorder=4))
big = reservoirs.name.isin(["Lake Powell", "Lake Mead"])
ax.scatter(reservoirs.lon[~big], reservoirs.lat[~big], s=22, color=C["RES"], edgecolor="white", lw=0.8, zorder=5)
ax.scatter(reservoirs.lon[big], reservoirs.lat[big], s=70, color=C["RES"], edgecolor="white", lw=1, zorder=5)
for _, r in reservoirs[big].iterrows():
    ax.annotate(r["name"], (r.lon, r.lat), xytext=(7, 3) if r["name"] == "Lake Powell" else (8, -3),
                textcoords="offset points", fontsize=8.5, color=INK, zorder=6)
ax.scatter(points.lon, points.lat, marker="^", s=55, color=INK, edgecolor="white", lw=0.8, zorder=6)
for _, p in points.iterrows():
    dx, dy = {"Lees Ferry": (-7, -12), "Imperial Dam": (8, 2), "Morelos Dam": (8, -9)}[p["name"]]
    ax.annotate(p["name"], (p.lon, p.lat), xytext=(dx, dy), textcoords="offset points", fontsize=8.5, color=INK,
                ha="right" if dx < 0 else "left", zorder=6)
ax.scatter(cities.lon, cities.lat, s=40, facecolor="white", edgecolor=INK, lw=1.3, zorder=7)
for _, c in cities.iterrows():
    dx, dy = {"Las Vegas": (-7, 4), "Phoenix": (6, -9), "Los Angeles": (-6, 6), "San Diego": (-6, -11),
              "Denver": (6, 2), "Colorado Springs": (6, -3)}[c.city]
    ax.annotate(c.city, (c.lon, c.lat), xytext=(dx, dy), textcoords="offset points", fontsize=8.5, color=INK,
                ha="right" if dx < 0 else "left", zorder=8)
ax.annotate("Colorado River Delta", (-114.85, 31.9), xytext=(-117.6, 31.75), fontsize=8.5, color=INK2, style="italic",
            ha="center", arrowprops=dict(arrowstyle="-", color=INK2, lw=0.8))
ax.text(-109.4, 40.0, "Upper Basin\n7.5 MAF promised", fontsize=10, color=INK, ha="center", weight="bold")
ax.text(-111.9, 34.3, "Lower Basin\n7.5 MAF promised", fontsize=10, color=INK, ha="center", weight="bold")
ax.text(-117.6, 31.05, "Mexico: 1.5 MAF promised", fontsize=9, color=INK, ha="center", weight="bold")
leg = [Line2D([], [], marker="o", ls="", ms=8, color=C["RES"], mec="white", label="Reservoir (nine tracked; Powell and Mead labelled)"),
       Line2D([], [], marker="^", ls="", ms=7, color=INK, mec="white", label="Natural-flow point or dam (approximate)"),
       Line2D([], [], marker="o", ls="", ms=7, mfc="white", mec=INK, label="City that imports Colorado River water"),
       Line2D([], [], color="#257de0", lw=1.6, label="Export to the city (schematic)")]
ax.legend(handles=leg, loc="upper left", fontsize=8)
ax.set_title("Figure 1. The Colorado River Basin, the 16.5 MAF it promises, and the cities outside it that depend on it")
plt.tight_layout(); plt.savefig(FIG / "fig1_context_map.png", dpi=200, bbox_inches="tight"); plt.show()
""")

# ----------------------------------------------------------------------------------------------
md(r"""
### 2.2 Wrangling

1. **Basin totals from gridded data.** Every GRACE and GLDAS cell is weighted by its equal-area size and the share of it inside each basin, then summed to km³. The weights reproduce the WBD basin areas (Table 1).
2. **Reservoirs.** Each dam is placed in a basin with a point-in-polygon join, and daily storage is averaged to monthly means and converted from acre-feet to km³.
3. **The groundwater residual.** Every component is converted to an anomaly about GRACE's 2004 to 2009 reference period before subtraction: ΔGW = ΔTWS − ΔSM − Δ(SWE + canopy) − ΔRES.
4. **The allocation ledger.** Each year's allocation ratio is the 16.5 MAF of allocations divided by natural flow at Lees Ferry. The ledger also includes the annual shortfall (allocations minus natural flow) and the water that passes Morelos Dam.
5. **The land-surface model check.** The groundwater residual is recomputed with VIC and CLSM soil moisture and snow, summed to each basin with 1.0° equal-area weights in the same way.

Aqueduct's "Arid and Low Water Use" sub-basins are scored as 5, "No Data" is treated as missing, and each basin's score is area-weighted.
""")

code(r"""
# Step 1: equal-area cell weights for each basin.
def basin_weights(lats, lons, res):
    cells = gpd.GeoDataFrame({"lat": np.repeat(lats, len(lons)), "lon": np.tile(lons, len(lats))},
                             geometry=[box(lo - res/2, la - res/2, lo + res/2, la + res/2) for la in lats for lo in lons],
                             crs=4326).to_crs(EA)
    cells["area_km2"] = cells.area / 1e6
    for _, b in basins.to_crs(EA).iterrows():
        cells["w_" + b.basin] = cells.intersection(b.geometry).area / 1e6      # km^2 of the cell inside the basin
    return pd.DataFrame(cells.drop(columns="geometry"))

w_grace = basin_weights(grace.lat.values, grace.lon.values - 360, 0.5)         # GRACE longitudes are 0-360
w_gldas = basin_weights(30.125 + 0.25 * np.arange(56), -120.875 + 0.25 * np.arange(68), 0.25)
display(Markdown("**Table 1. Basin areas (km²): WBD attribute versus the sum of grid-cell weights**"))
display(pd.DataFrame({"WBD areasqkm": basins.set_index("basin").areasqkm,
                      "GRACE weights": [w_grace["w_" + b].sum() for b in basins.basin],
                      "GLDAS weights": [w_gldas["w_" + b].sum() for b in basins.basin]}).round(0))

def basin_series(arr, weights, unit_to_km3, index):
    # arr is (time, lat, lon); returns one km^3 column per basin.
    return pd.DataFrame({b: np.nansum(arr * weights["w_" + b].values.reshape(arr.shape[1:]), axis=(1, 2)) * unit_to_km3
                         for b in ["Upper", "Lower"]}, index=index)

tws = basin_series(grace.lwe_thickness.values, w_grace, 1e-5, months)            # 1 cm over 1 km^2 = 1e-5 km^3
tws = tws[~tws.index.duplicated()]

g = gldas_raw.replace(-9999, np.nan).set_index(["yyyymm", "var", "row"]).sort_index()
gl_months = sorted(gldas_raw.yyyymm.unique())
gl_index = pd.PeriodIndex([pd.Period(str(m), "M") for m in gl_months])
gldas_var = lambda v: np.stack([g.loc[(m, v)].values for m in gl_months])        # (time, 56, 68) in mm
soil = sum(gldas_var(v) for v in ["SoilMoi0_10cm_inst", "SoilMoi10_40cm_inst", "SoilMoi40_100cm_inst", "SoilMoi100_200cm_inst"])
sm_km3 = basin_series(soil, w_gldas, 1e-6, gl_index)                             # 1 mm over 1 km^2 = 1e-6 km^3
swe_km3 = basin_series(gldas_var("SWE_inst") + gldas_var("CanopInt_inst"), w_gldas, 1e-6, gl_index)

# Step 2: reservoirs placed by point-in-polygon, monthly means in km^3.
dams = gpd.sjoin(gpd.GeoDataFrame(reservoirs, geometry=gpd.points_from_xy(reservoirs.lon, reservoirs.lat), crs=4326),
                 basins[["basin", "geometry"]], how="left", predicate="within")
print(dams.groupby("basin").reservoir.apply(list).to_dict())
daily = rise.pivot_table(index="date", columns="reservoir", values="storage_af")
res_monthly = daily.groupby(daily.index.to_period("M")).mean()
res_km3 = pd.DataFrame({b: res_monthly[dams.loc[dams.basin == b, "reservoir"]].sum(axis=1) * KM3_PER_AF for b in ["Upper", "Lower"]})

# Step 3: common baseline and the groundwater residual.
def anomaly(s):
    return s - s[(s.index >= pd.Period("2004-01", "M")) & (s.index <= pd.Period("2009-12", "M"))].mean()

frames = []
for b in ["Upper", "Lower"]:
    df = pd.concat({"TWS": tws[b], "SM": sm_km3[b], "SWE": swe_km3[b], "RES": res_km3[b]}, axis=1, join="inner").apply(anomaly)
    df["GW"] = df.TWS - df.SM - df.SWE - df.RES
    frames.append(df.assign(basin=b))
budget = pd.concat(frames)
budget = pd.concat([budget, budget.drop(columns="basin").groupby(level=0).sum().assign(basin="Whole basin")])
budget = budget.rename_axis("month").reset_index()
B = budget.set_index("month")
budget.assign(month=budget.month.astype(str)).to_csv(OUT / "colorado_storage_budget_monthly_km3.csv", index=False)
print(f"storage budget: {B.index.nunique()} months, {B.index.min()} to {B.index.max()}; missing values {int(budget.isna().sum().sum())}")
""")

code(r"""
# Step 4: the allocation ledger (annual, MAF).
ledger = pd.DataFrame({"natural_flow_lees_ferry": nf, "ratio": ALLOC / nf, "paper_shortfall": ALLOC - nf})
ledger["above_imperial"] = cy.above_imperial_af
ledger["excess_to_mexico"] = mex.excess_of_treaty_af / 1e6
ledger.to_csv(OUT / "allocation_ledger_annual_maf.csv")

# Aqueduct scoring: arid = 5, No Data = NaN; area shares by class inside each basin (U.S. and Mexico).
for k in ["bws", "bwd"]:
    aq[k] = aq[f"{k}_score"].where(aq[f"{k}_score"] >= 0)
    aq.loc[aq[f"{k}_label"].str.contains("Arid", na=False), k] = 5.0
    aq.loc[aq[f"{k}_label"].eq("No Data"), k] = np.nan
ov = gpd.overlay(aq.to_crs(EA), basins[["basin", "geometry"]].to_crs(EA), how="intersection")
ov["area_km2"] = ov.area / 1e6
print("share of each basin covered by Aqueduct polygons:",
      (ov.groupby("basin").area_km2.sum() / basins.to_crs(EA).set_index("basin").area.div(1e6)).round(3).to_dict())
""")

# ----------------------------------------------------------------------------------------------
md(r"""
### 2.3 Statistics

* Storage trends use ordinary least squares with annual and semiannual terms, so the snowmelt cycle does not leak into the trend. The 95% intervals use Newey-West (HAC) standard errors with 12 lags because monthly residuals are autocorrelated.
* Natural flow and the allocation ratio are compared across three periods (1906 to 1929, 1930 to 1999 and 2000 to 2024). Annual flows are autocorrelated (lag-1 r = 0.24), so the change in mean flow is tested with a moving-block bootstrap (5-year blocks) as well as a Mann-Whitney test.
* The mainstem budget is checked year by year by regressing the annual deficit on the change in reservoir storage over the same calendar year.
* Deliveries to Mexico in excess of the treaty are compared between surplus years (natural flow at Lees Ferry above 16.5 MAF) and all other years from 1971 to 2024 with a Mann-Whitney test.
* The groundwater trend is repeated with each of the three land-surface models. GRACE's reported monthly uncertainty is carried into the trend by Monte Carlo (300 draws, mascons treated as independent), and leakage across the basin boundary is checked by recomputing the Lower Basin trend from the mascons that lie mostly inside it.
* A regression of log₁₀ excess deliveries on actual-use surplus and 1 January storage in Mead and Powell (1971 to 2020, HAC errors with 3 lags) separates supply from reservoir state. The surplus-year comparison is repeated with a block permutation (5-year blocks) that keeps runs of wet years together.
* The bonus model compares linear regression with a random forest under leave-one-year-out cross-validation.

**Criteria.** Each prediction is judged against an explicit test. The thresholds were set after a first look at the results, so they state what the evidence must show rather than a pre-registered test.

1. Prediction 1 holds if the median allocation ratio from 2000 onward exceeds 1 with both the Lees Ferry and the above-Imperial natural flow, Aqueduct places more than half of the Upper Basin at Low or Low-Medium depletion, and counting the Upper Basin's delivery obligation as demand moves its depletion into a higher Aqueduct class.
2. Prediction 2 holds if GRACE shows a significant whole-basin storage loss, the cumulative 2002 to 2020 mainstem deficit lies within 25% of the observed reservoir loss, and groundwater is the largest single component of the whole-basin loss.
3. Prediction 3 holds if deliveries past Morelos Dam are significantly larger in surplus years (p < 0.05) and average under 1% of the natural flow above Imperial Dam in other years.
""")

code(r"""
def harmonic_trend(s, start=None, end=None):
    # Linear trend (units per year) with annual + semiannual terms; HAC(12) 95% CI.
    s = s.dropna()
    if start:
        s = s[(s.index >= pd.Period(start, "M")) & (s.index <= pd.Period(end, "M"))]
    yr = ((s.index.to_timestamp() + pd.Timedelta(days=14)) - pd.Timestamp("2002-01-01")).days.values / 365.25
    X = np.column_stack([np.ones_like(yr), yr, np.sin(2*np.pi*yr), np.cos(2*np.pi*yr), np.sin(4*np.pi*yr), np.cos(4*np.pi*yr)])
    fit = sm.OLS(s.values, X).fit(cov_type="HAC", cov_kwds={"maxlags": 12})
    return pd.Series({"trend": fit.params[1], "ci95": 1.96 * fit.bse[1], "p": fit.pvalues[1], "n": len(s)})

def block_bootstrap(x, y, n=20000, L=5, seed=RNG):
    # Moving-block bootstrap for a difference in means between two autocorrelated annual series.
    rng = np.random.default_rng(seed)
    def resample(s):
        idx = np.concatenate([np.arange(i, i + L) % len(s) for i in rng.integers(0, len(s), len(s) // L + 1)])[:len(s)]
        return s[idx]
    boots = np.array([resample(x).mean() - resample(y).mean() for _ in range(n)])
    null = np.array([resample(x - x.mean()).mean() - resample(y - y.mean()).mean() for _ in range(n)])
    d = x.mean() - y.mean()
    return d, np.percentile(boots, [2.5, 97.5]), (np.abs(null) >= abs(d)).mean()
""")

# ==============================================================================================
md(r"""
## 3. Results

### 3.1 Promised versus supplied (Prediction 1)

Allocations exceeded natural flow in 21 of the last 25 years. From 2000 to 2024 the 16.5 MAF of allocations ran at a median of 1.34 times the natural flow at Lees Ferry, which left an average paper shortfall of 4.1 MAF a year.
""")

code(r"""
PERIODS = [(1906, 1929, "1906–1929 (the years the Compact was negotiated on)"), (1930, 1999, "1930–1999"), (2000, 2024, "2000–2024")]
rows = []
for a, b, lab in PERIODS:
    s = nf.loc[a:b]
    rows.append({"Period": lab, "Mean natural flow (MAF)": s.mean(), "Median allocation ÷ natural flow": (ALLOC / s).median(),
                 "Mean paper shortfall (MAF)": (ALLOC - s).mean(), "Years below 16.5 MAF": f"{(s < ALLOC).sum()} of {len(s)}"})
display(Markdown("**Table 2. Natural flow at Lees Ferry against the 16.5 MAF promised, by period**"))
display(pd.DataFrame(rows).set_index("Period").round(2))

ai = cy.above_imperial_af
print(f"Above Imperial Dam (includes Lower Basin tributaries), 2000-2020: median ratio {(ALLOC / ai.loc[2000:2020]).median():.2f} "
      f"(Lees Ferry, same years: {(ALLOC / nf.loc[2000:2020]).median():.2f}); below 16.5 MAF in "
      f"{(ai.loc[2000:2020] < ALLOC).sum()} of {len(ai.loc[2000:2020])} years")

x, y = nf.loc[1930:1999].values, nf.loc[2000:2024].values
d, ci, p_boot = block_bootstrap(x, y)
print(f"Drop in mean flow, 1930-1999 to 2000-2024: {d:.2f} MAF; block-bootstrap 95% CI {ci[0]:.2f} to {ci[1]:.2f}, p = {p_boot:.3f}; "
      f"Mann-Whitney p = {stats.mannwhitneyu(x, y).pvalue:.3f}; lag-1 autocorrelation {nf.autocorr(1):.2f}")
""")

md(r"""
Lees Ferry leaves out the Lower Basin tributaries, so the ratio was also computed with the natural flow above Imperial Dam, which includes them but ends in 2020. On that basis the median ratio for 2000 to 2020 is 1.23 (1.31 at Lees Ferry for the same years), and natural flow fell below 16.5 MAF in 16 of 21 years. Mean natural flow fell by 1.9 MAF from 1930–1999 to 2000–2024. The drop holds when autocorrelation is allowed for, with a moving-block bootstrap 95% interval of 0.3 to 3.7 MAF (p = 0.02; Mann-Whitney p = 0.048).
""")

code(r"""
fig, ax = plt.subplots(figsize=(10, 4.4))
for i, (a, b, lab) in enumerate(PERIODS):
    if i % 2 == 0:
        ax.axvspan(a - 0.5, b + 0.5, color="#f3f3f3", zorder=0, lw=0)
    m = nf.loc[a:b].mean()
    ax.hlines(m, a - 0.5, b + 0.5, color=INK, lw=2, zorder=4)
    ax.text((a + b) / 2, 31.2, f"{lab.split(' (')[0]}{' (Compact years)' if i == 0 else ' (megadrought)' if i == 2 else ''}\nmean {m:.1f} MAF",
            ha="center", va="top", fontsize=8.5, color=INK2)
xs, ys = nf.index.values, nf.values
ax.fill_between(xs, ys, ALLOC, where=ys < ALLOC, interpolate=True, color="#ec4647", alpha=0.35, lw=0, zorder=2,
                label="Shortfall against the promise")
ax.plot(xs, ys, color="#257de0", lw=1.4, zorder=3, label="Natural flow at Lees Ferry (water year)")
ax.axhline(ALLOC, color="#ec4647", lw=1.6, ls="--", zorder=3)
ax.set(xlim=(1905, 2025), ylim=(0, 31.5), ylabel="Million acre-feet per year")
h, l = ax.get_legend_handles_labels()
h += [Line2D([], [], color="#ec4647", lw=1.6, ls="--"), Line2D([], [], color=INK, lw=2)]
l += ["16.5 MAF promised (Compact 15.0 + Mexico 1.5)", "Period mean"]
ax.legend(h, l, loc="lower left", fontsize=8, ncol=2)
ax.set_title("Figure 2. Natural flow at Lees Ferry against the 16.5 MAF promised, water years 1906 to 2024")
plt.tight_layout(); plt.savefig(FIG / "fig2_promise_vs_supply.png", dpi=200, bbox_inches="tight"); plt.show()
""")

code(r"""
ORD = {"bwd": ["Low (<5%)", "Low - Medium (5-25%)", "Medium - High (25-50%)", "High (50-75%)", "Extremely High (>75%)", "Arid and Low Water Use"],
       "bws": ["Low (<10%)", "Low - Medium (10-20%)", "Medium - High (20-40%)", "High (40-80%)", "Extremely High (>80%)", "Arid and Low Water Use"]}
tabs = {}
for k, name in [("bwd", "Depletion"), ("bws", "Stress")]:
    t = (ov.pivot_table(index=f"{k}_label", columns="basin", values="area_km2", aggfunc="sum").reindex(ORD[k]).fillna(0)
           .div(ov.groupby("basin").area_km2.sum()) * 100)[["Upper", "Lower"]]
    t.loc["Area-weighted mean score (0 to 5)"] = [np.average(d[k].dropna(), weights=d.loc[d[k].notna(), "area_km2"])
                                                  for _, d in [("Upper", ov[ov.basin == "Upper"]), ("Lower", ov[ov.basin == "Lower"])]]
    tabs[name] = t
display(Markdown("**Table 3. Share of basin area in each Aqueduct class (%), U.S. and Mexico, with area-weighted mean scores**"))
for name, t in tabs.items():
    display(Markdown(f"*{name}*"))
    display(t.round(1))
""")

md(r"""
In the source region, Aqueduct's baseline water depletion score (the share of available water consumed) puts 93% of the Upper Basin at Low or Low-Medium depletion, with an area-weighted mean of 1.0 out of 5. Its baseline water stress score puts 93% of the Upper Basin at Low to Medium-High. The Lower Basin, including its part in Mexico, scores 3.8 out of 5 on depletion, with about 73% of its area at Extremely High or Arid. The score does register the delta, where most sub-basins in Baja California and Sonora score Extremely High on both stress and depletion, so the gap in the score lies at the source rather than at the point of use.
""")

code(r"""
ramp_bwd = dict(zip(ORD["bwd"][:5], ["#cce3fd", "#84b9f3", "#338ced", "#1b64be", "#0e3d7e"]))
ramp_bws = dict(zip(ORD["bws"][:5], ["#cce3fd", "#84b9f3", "#338ced", "#1b64be", "#0e3d7e"]))
extra = {"Arid and Low Water Use": MUTED, "No Data": "#ffffff"}
bx = basins.total_bounds
clip = aq.cx[bx[0] - 1.5:bx[2] + 1.5, bx[1] - 1:bx[3] + 1]
fig, axes = plt.subplots(1, 2, figsize=(11, 7.4))
for ax, col, rmp, title in [(axes[0], "bwd_label", ramp_bwd, "a. Baseline water depletion (share of supply consumed)"),
                            (axes[1], "bws_label", ramp_bws, "b. Baseline water stress (demand ÷ supply)")]:
    clip.plot(ax=ax, color=clip[col].map({**rmp, **extra}).fillna("#ffffff"), lw=0)
    basins.boundary.plot(ax=ax, color=INK, lw=1.4)
    frame(ax, xlim=(bx[0] - 0.8, bx[2] + 2.2), ylim=(bx[1] - 0.4, bx[3] + 0.4))
    ax.scatter(cities.lon, cities.lat, s=36, facecolor="white", edgecolor=INK, lw=1.2, zorder=5)
    for _, c in cities[cities.lon > -116].iterrows():
        ax.annotate(c.city, (c.lon, c.lat), xytext=(4, 3), textcoords="offset points", fontsize=8, color=INK, zorder=6,
                    bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.75))
    for xy, lab in [((-109.6, 40.3), "Upper\nBasin"), ((-112.4, 34.9), "Lower\nBasin")]:
        ax.text(*xy, lab, fontsize=9.5, color=INK, ha="center", weight="bold",
                bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="none", alpha=0.75))
    keys = list(rmp) + ["Arid and Low Water Use"]
    ax.legend([Patch(color={**rmp, **extra}[k]) for k in keys], keys, loc="upper center", bbox_to_anchor=(0.5, -0.01),
              ncol=2, fontsize=7.5)
    ax.set_title(title, fontsize=9.5)
fig.suptitle("Figure 3. Aqueduct 4.0 scores the Upper Basin, which supplies the river, as barely used (1979 to 2019 average)",
             x=0.01, ha="left", fontsize=10, weight="bold")
plt.tight_layout(); plt.savefig(FIG / "fig3_aqueduct_depletion_stress.png", dpi=200, bbox_inches="tight"); plt.show()
""")

code(r"""
# Counterfactual: Upper Basin depletion if its Compact delivery at Lees Ferry is counted as demand.
rows = []
for a, b in [(1971, 1999), (2000, 2024)]:
    ub, q = use.upper_total_incl_reservoir_evap_af.loc[a:b].mean(), nf.loc[a:b].mean()
    rows.append({"Period": f"{a} to {b}", "Upper Basin use incl. reservoir evaporation (MAF)": ub, "Natural flow, Lees Ferry (MAF)": q,
                 "Own use ÷ natural flow": ub / q, "With 7.5 MAF delivery": (ub + 7.5) / q,
                 "With 8.23 MAF (adds half of Mexico's 1.5)": (ub + 8.23) / q})
display(Markdown("**Table 4. Upper Basin depletion with its downstream commitment counted as demand** (Aqueduct thresholds: 0.25 Medium-High, 0.50 High, 0.75 Extremely High)"))
display(pd.DataFrame(rows).set_index("Period").round(2))
yy = range(2000, 2025)
r75 = (use.upper_total_incl_reservoir_evap_af.loc[yy] + 7.5) / nf.loc[yy]
up = ov[ov.basin == "Upper"]
print(f"Years 2000-2024 with (use + 7.5) / natural flow above 0.75: {(r75 > 0.75).sum()} of {len(r75)}; "
      f"median Aqueduct raw depletion of Upper Basin sub-basins: {up.bwd_raw.where(up.bwd_raw >= 0).median():.3f}")
""")

md(r"""
Counting the Upper Basin's obligation changes its class. The median Upper Basin sub-basin in Aqueduct consumes 7% of its available water. The Upper Basin's own consumption is 35% of its natural flow for 2000 to 2024, which is already Medium-High, so part of the gap comes from scoring small sub-basins one at a time. Adding the 7.5 MAF the Compact requires at Lees Ferry raises the ratio to 0.96, above Aqueduct's 0.75 threshold for Extremely High, and the ratio was above 0.75 in 19 of the 25 years (Table 4).
""")

code(r"""
cj = gpd.sjoin(cities, aq[["bws_label", "bwd_label", "geometry"]], how="left", predicate="within").drop(columns="index_right")
cj = gpd.sjoin(cj, basins[["basin", "geometry"]], how="left", predicate="within").drop(columns="index_right")
cj["Inside the basin?"] = cj.basin.fillna("outside")
cj["Colorado River share of supply"] = cj.city.map({          # from each utility (see References)
    "Las Vegas": "~90% (SNWA)", "Phoenix": "~40% (City of Phoenix, via CAP)", "Los Angeles": "~20 to 25% (MWD region)",
    "San Diego": "~20 to 25% (MWD region)", "Denver": "~50% (Denver Water)", "Colorado Springs": "~50% of raw supply, ~70% of use with reuse (CSU)"})
cj["Main Colorado River source"] = cj.city.map({
    "Las Vegas": "Lake Mead (Lower)", "Phoenix": "Lake Havasu (Lower)", "Los Angeles": "Lake Havasu (Lower)",
    "San Diego": "Lake Havasu (Lower)", "Denver": "West Slope headwaters (Upper)", "Colorado Springs": "West Slope headwaters (Upper)"})
display(Markdown("**Table 5. Aqueduct class at each city versus where its imported water comes from**"))
display(cj.rename(columns={"bws_label": "Stress at the city", "bwd_label": "Depletion at the city"})
          .set_index("city")[["Inside the basin?", "Stress at the city", "Depletion at the city",
                              "Colorado River share of supply", "Main Colorado River source"]])
""")

md(r"""
Las Vegas takes about 90% of its water from Lake Mead and scores "Low" stress, likely because Aqueduct counts the mainstem flow through its sub-basin as local supply. Denver and Colorado Springs score "Extremely High" on the South Platte and Arkansas basins, while the Upper Colorado headwaters that supply half or more of their water score Low.
""")

# ----------------------------------------------------------------------------------------------
md(r"""
### 3.2 Where the shortfall goes (Prediction 2)

The whole basin lost about 65 km³ of stored water from 2002 to 2026 (2.7 ± 1.0 km³ yr⁻¹). The Lower Basin accounts for about 80% of that loss, and groundwater accounts for about 60% of the Lower Basin's loss.
""")

code(r"""
# Mascon-scale TWS trend (one representative cell per mascon) for the map.
mid = grace.mascon_ID.values.astype(int)
lon_w = grace.lon.values - 360
mrows = []
for m in np.unique(mid):
    i, j = np.argwhere(mid == m)[0]
    s = pd.Series(grace.lwe_thickness.values[:, i, j], index=months)
    mrows.append({"mascon": m, **harmonic_trend(s[~s.index.duplicated()]).to_dict()})
mtrend = pd.DataFrame(mrows).set_index("mascon")
cells = pd.DataFrame({"lat": np.repeat(grace.lat.values, len(lon_w)), "lon": np.tile(lon_w, grace.sizes["lat"]),
                      "mascon": mid.ravel()}).join(mtrend[["trend"]], on="mascon")
div = mcolors.LinearSegmentedColormap.from_list("loss_gain", ["#b51f2e", "#ec4647", "#efefef", "#338ced", "#1757ac"])
lim = np.nanpercentile(np.abs(cells.trend), 98)

fig, ax = plt.subplots(figsize=(10, 6.2))
sc = ax.scatter(cells.lon, cells.lat, c=cells.trend, cmap=div, vmin=-lim, vmax=lim, s=34, marker="s", lw=0)
states.boundary.plot(ax=ax, color="#9c9c9c", lw=0.5)
basins.boundary.plot(ax=ax, color=INK, lw=1.4)
ax.scatter(cities.lon, cities.lat, s=36, facecolor="white", edgecolor=INK, lw=1.2, zorder=5)
for _, c in cities.iterrows():
    ax.annotate(c.city, (c.lon, c.lat), xytext=(4, 3), textcoords="offset points", fontsize=8, color=INK, zorder=6)
ax.set(xlim=(-125, -102), ylim=(28, 46), xlabel="Longitude (°)", ylabel="Latitude (°)", aspect=1.2)
ax.grid(False)
plt.colorbar(sc, ax=ax, shrink=0.75, label="TWS trend, Apr 2002 to Sep 2026 (cm yr⁻¹)")
ax.set_title("Figure 4. GRACE/GRACE-FO storage trend by mascon, with the Colorado River Basin and the cities that draw on it")
plt.tight_layout(); plt.savefig(FIG / "fig4_grace_trend_map.png", dpi=200, bbox_inches="tight"); plt.show()
""")

code(r"""
labels = {"TWS": "Total storage (GRACE)", "GW": "Groundwater (residual)", "SM": "Soil moisture (GLDAS)",
          "RES": "Reservoirs (RISE)", "SWE": "Snow + canopy (GLDAS)"}
fig, axes = plt.subplots(1, 2, figsize=(12, 4.6), sharey=True)
for ax, b in zip(axes, ["Upper", "Lower"]):
    d = B[B.basin == b]
    for comp in ["SWE", "SM", "RES", "GW", "TWS"]:
        # 12-month centred mean that needs 6 real months, so the seasonal cycle drops out and the line breaks
        # across the 2017-2018 GRACE outage instead of bridging it.
        s = d[comp].reindex(pd.period_range(d.index.min(), d.index.max(), freq="M")).rolling(12, center=True, min_periods=6).mean()
        ax.plot(s.index.to_timestamp(), s.values, color=C[comp], lw=2.2 if comp == "TWS" else 1.6, label=labels[comp])
    ax.axhline(0, color=MUTED, lw=0.8)
    ax.set_title(f"{b} Basin ({basins.set_index('basin').areasqkm[b]:,.0f} km²)")
    ax.set_ylabel("Anomaly vs 2004 to 2009 (km³)")
axes[1].legend(loc="lower left", fontsize=8)
fig.suptitle("Figure 5. Storage anomalies by component, 12-month centred means; the break is the 2017 to 2018 GRACE gap",
             x=0.01, ha="left", fontsize=10, weight="bold")
plt.tight_layout(); plt.savefig(FIG / "fig5_storage_budget.png", dpi=200, bbox_inches="tight"); plt.show()

rows = [{"basin": b, "component": labels[c], **harmonic_trend(B[B.basin == b][c]).to_dict()}
        for b in ["Upper", "Lower", "Whole basin"] for c in ["TWS", "GW", "SM", "RES", "SWE"]]
trends = pd.DataFrame(rows)
display(Markdown("**Table 6. Storage trends, Apr 2002 to Aug 2026 (km³ yr⁻¹, ± 95% HAC confidence interval)**"))
order_c = [labels[c] for c in ["TWS", "GW", "SM", "RES", "SWE"]]; order_b = ["Upper", "Lower", "Whole basin"]
display((trends.pivot(index="component", columns="basin", values="trend").map("{:.2f}".format)
         + " ± " + trends.pivot(index="component", columns="basin", values="ci95").map("{:.2f}".format)).loc[order_c, order_b])
wb = trends[trends.basin == "Whole basin"].set_index("component").trend
span = (pd.Period("2026-08", "M") - pd.Period("2002-04", "M")).n / 12
mp = res_monthly[["mead", "powell"]].sum(axis=1)
print(f"Whole basin over {span:.1f} yr: TWS {wb[labels['TWS']] * span:.0f} km³; Lake Mead + Lake Powell lost "
      f"{(mp.loc['2002-04'] - mp.loc['2026-08']) * KM3_PER_AF:.1f} km³ between Apr 2002 and Aug 2026")
""")

md(r"""
Lake Mead and Lake Powell together lost about 29 km³ between April 2002 and August 2026. The Upper Basin's loss sits in reservoirs and soil moisture, while the Lower Basin's loss is mostly groundwater from the basin-fill aquifers of the Basin and Range.
""")

code(r"""
# Groundwater residual with three land-surface models, GRACE measurement error, and a leakage check.
gl_ens["month"] = pd.PeriodIndex([pd.Period(str(m), "M") for m in gl_ens.month])
def lsm(model, var, b):
    d = gl_ens[(gl_ens.model == model) & (gl_ens["var"] == var)].set_index("month")
    return d.Upper_km3 + d.Lower_km3 if b == "Whole basin" else d[f"{b}_km3"]
rows = []
for b in ["Upper", "Lower", "Whole basin"]:
    d = B[B.basin == b]
    for model in ["Noah", "VIC", "CLSM"]:
        sm_ = d.SM if model == "Noah" else anomaly(lsm(model, "soil", b)).reindex(d.index)
        sw_ = d.SWE if model == "Noah" else anomaly(lsm(model, "snowcan", b)).reindex(d.index)
        gw = d.TWS - sm_ - sw_ - d.RES
        f, w20 = harmonic_trend(gw), harmonic_trend(gw, "2002-04", "2020-12")
        rows.append({"Basin": b, "Model": model, "Groundwater, 2002-2026": f"{f.trend:.2f} ± {f.ci95:.2f}",
                     "Soil moisture, 2002-2026": round(harmonic_trend(sm_).trend, 2),
                     "Groundwater, 2002-2020": f"{w20.trend:.2f} ± {w20.ci95:.2f}",
                     "Groundwater, Castle window": round(harmonic_trend(gw, "2004-12", "2013-11").trend, 2)})
display(Markdown("**Table 7. Groundwater residual trend with three GLDAS land-surface models (km³ yr⁻¹, ± 95% HAC interval)**"))
display(pd.DataFrame(rows).set_index(["Basin", "Model"]))

# GRACE measurement error: mascons independent, cells within a mascon fully correlated.
mid = grace.mascon_ID.values.astype(int)
unc = grace.uncertainty.values
sig = {}
for b in ["Upper", "Lower"]:
    w = w_grace["w_" + b].values.reshape(mid.shape)
    s2 = sum((np.nansum(unc[:, mid == m] * w[mid == m], axis=1) * 1e-5) ** 2 for m in np.unique(mid[w > 0]))
    sig[b] = pd.Series(np.sqrt(s2), index=months)[~months.duplicated()]
sig["Whole basin"] = np.sqrt(sig["Upper"] ** 2 + sig["Lower"] ** 2)
rng = np.random.default_rng(RNG)
for b in ["Upper", "Lower", "Whole basin"]:
    d = B[B.basin == b].TWS
    s = sig[b].reindex(d.index).values
    spread = np.std([harmonic_trend(d + rng.normal(0, s)).trend for _ in range(300)])
    print(f"{b}: median monthly GRACE 1-sigma {np.median(s):.1f} km³; trend spread from measurement error {spread:.3f} km³/yr")

# Leakage: Lower Basin TWS from mascons that lie mostly inside the basin, scaled to the basin area.
wl = w_grace["w_Lower"].values.reshape(mid.shape); ar = w_grace["area_km2"].values.reshape(mid.shape)
inside = [m for m in np.unique(mid) if wl[mid == m].sum() / ar[mid == m].sum() >= 0.5]
wk = np.where(np.isin(mid, inside), wl, 0)
s = pd.Series(np.nansum(grace.lwe_thickness.values * wk, axis=(1, 2)) * 1e-5 * wl.sum() / wk.sum(), index=months)
t_in = harmonic_trend(s[~s.index.duplicated()])
print(f"Lower Basin TWS from the {len(inside)} interior mascons ({wk.sum() / wl.sum():.0%} of its area): "
      f"{t_in.trend:.2f} ± {t_in.ci95:.2f} km³/yr (full basin {trends.set_index(['basin', 'component']).trend[('Lower', labels['TWS'])]:.2f})")
""")

md(r"""
The groundwater result does not depend on the land-surface model. With VIC and CLSM in place of Noah, the Lower Basin groundwater trend is −1.25 and −1.31 km³ yr⁻¹ (Noah −1.27), and the whole-basin trend is −1.07 and −1.17 (Noah −1.06). GRACE's own measurement error adds only about 0.04 km³ yr⁻¹ to any trend. The Lower Basin trend computed from its three interior mascons alone is −2.24 ± 0.56 km³ yr⁻¹, against −2.10 from the full basin, so leakage across the boundary does not drive the result.

Groundwater is the largest loss in the Lower Basin by a clear margin (−1.27 ± 0.36 km³ yr⁻¹, against −0.43 for soil moisture and −0.40 for reservoirs). Across the whole basin it is the largest point estimate in every model, but its interval overlaps those of soil moisture (−0.79 to −0.87) and reservoirs (−0.71). Over 2002 to 2020 alone, the window of the mainstem budget, the whole-basin groundwater trend is not significant (−0.32 ± 0.64), because the Upper Basin residual rose (+0.69 ± 0.25) while the Lower Basin's fell (−1.01 ± 0.54).
""")

code(r"""
yrs = list(range(2002, 2021))
uses = pd.DataFrame({"Upper Basin use": cul.upper_basin_total_kaf, "Lower Basin mainstem use": cul.lower_mainstem_use_kaf,
                     "Deliveries to Mexico": cul.mexico_delivery_kaf,
                     "Reservoir evaporation": cul.upper_reservoir_evap_kaf + cul.lower_reservoir_evap_kaf}).loc[yrs]   # MAF
supply = cy.above_imperial_af.loc[yrs]
deficit = uses.sum(axis=1) - supply

def trib(name):   # tributary use, Lower Basin data release (MAF)
    s = cul_long[(cul_long.state_or_component == name) & cul_long.source_file.str.contains("LC_1971-2024")]
    return s.groupby("year").value_kaf.first().loc[yrs] / 1e3
nvut = trib("Nevada tributaries") + trib("Utah tributaries")      # Virgin and Muddy, all above Imperial Dam

j1 = daily.ffill()
j1 = j1[(j1.index.month == 1) & (j1.index.day == 1)].sum(axis=1) / 1e6
j1.index = j1.index.year
dS = pd.Series(j1.loc[2003:2021].values - j1.loc[2002:2020].values, index=yrs)    # MAF change during each calendar year
fit = stats.linregress(deficit, dS)
tcrit = stats.t.ppf(0.975, len(yrs) - 2)
rem = deficit + dS

tab6 = pd.DataFrame({"MAF yr⁻¹": [uses.sum(axis=1).mean(), supply.mean(), deficit.mean(), (deficit + nvut).mean(),
                                  dS.mean()]},
                    index=["Mainstem use, deliveries to Mexico and reservoir evaporation", "Natural supply above Imperial Dam",
                           "Deficit", "Deficit with Nevada and Utah tributary use added",
                           "Observed change in the nine reservoirs (1 Jan 2002 to 1 Jan 2021)"])
tab6["km³ yr⁻¹"] = tab6["MAF yr⁻¹"] * KM3_PER_MAF
display(Markdown("**Table 8. Mainstem water budget, 2002 to 2020 averages**"))
display(tab6.round(2))
print(f"deficit in {(deficit > 0).sum()} of {len(yrs)} years; cumulative deficit {deficit.sum() * KM3_PER_MAF:.1f} km³ "
      f"({(deficit + nvut).sum() * KM3_PER_MAF:.1f} with NV+UT); reservoirs {dS.sum() * KM3_PER_MAF:.1f} km³")
print(f"annual deficit vs annual storage change: slope {fit.slope:.2f} ± {tcrit * fit.stderr:.2f}, r = {fit.rvalue:.2f}; "
      f"remainder {rem.mean():.2f} ± {stats.t.ppf(0.975, len(yrs) - 1) * rem.std(ddof=1) / np.sqrt(len(yrs)):.2f} MAF/yr")
""")

md(r"""
The mainstem water budget shows that reservoirs paid the mainstem shortfall. From 2002 to 2020, mainstem consumptive use, deliveries to Mexico and reservoir evaporation exceeded the natural supply above Imperial Dam by 0.83 MAF a year on average, with a deficit in 12 of the 19 years. Summed over those years the deficit is 19.4 km³, and the nine reservoirs lost 21.6 km³ between 1 January 2002 and 1 January 2021. Year by year the deficit and the change in reservoir storage move together (slope −0.93 ± 0.04, r = −1.00), and the unexplained remainder averages −0.09 ± 0.20 MAF a year.
""")

code(r"""
u_km3, s_km3 = uses * KM3_PER_MAF, supply * KM3_PER_MAF
cum_lo, cum_hi = (deficit * KM3_PER_MAF).cumsum(), ((deficit + nvut) * KM3_PER_MAF).cumsum()
res_cum = dS.cumsum() * KM3_PER_MAF
fig, (a1, a2) = plt.subplots(1, 2, figsize=(12, 4.6), gridspec_kw={"width_ratios": [1.35, 1]})
bottom = np.zeros(len(yrs))
for k in UCOL:
    a1.bar(yrs, u_km3[k], bottom=bottom, width=0.78, color=UCOL[k], edgecolor="white", lw=0.8, label=k)
    bottom += u_km3[k].values
a1.plot(yrs, s_km3.values, color=INK, lw=2, marker="o", ms=4.5, mfc="white", label="Natural supply above Imperial Dam", zorder=5)
a1.set(ylabel="km³ per year", xlim=(2001.3, 2020.7), ylim=(0, 27))
a1.set_xticks(range(2002, 2021, 2))
a1.legend(loc="upper center", bbox_to_anchor=(0.5, -0.08), fontsize=8, ncol=3)
a1.set_title("a. Use plus evaporation against natural supply")
a2.axhline(0, color=MUTED, lw=0.8)
a2.plot(yrs, -cum_lo.values, color=INK, lw=2, label="Water budget: cumulative supply minus use")
a2.plot(yrs, res_cum.values, color=C["RES"], lw=2, label="Nine reservoirs: observed storage change")
a2.fill_between(yrs, -cum_lo.values, -cum_hi.values, color=INK, alpha=0.12, lw=0,
                label="Budget range if Nevada and Utah tributary use is added")
for v, dy, col in [(-cum_lo.iloc[-1], 0, INK), (res_cum.iloc[-1], 0.6, "#00806a"), (-cum_hi.iloc[-1], -0.8, INK2)]:
    a2.text(2020.3, v + dy, f"{v:.0f} km³".replace("-", "−"), va="center", fontsize=8.5, color=col)
a2.set(ylabel="km³ since 1 Jan 2002", xlim=(2001.5, 2021.8))
a2.set_xticks(range(2002, 2021, 3))
a2.legend(loc="upper center", bbox_to_anchor=(0.5, -0.08), fontsize=8)
a2.set_title("b. Cumulative deficit and reservoir drawdown (partly matched by construction)")
fig.suptitle("Figure 6. The mainstem shortfall, 2002 to 2020, and where it was paid from", x=0.01, ha="left", fontsize=10, weight="bold")
plt.tight_layout(); plt.savefig(FIG / "fig6_mainstem_ledger.png", dpi=200, bbox_inches="tight"); plt.show()
""")

md(r"""
That close fit is partly built in. Reclamation computes natural flow by adding consumptive use, evaporation and reservoir storage change back to gauged flow, so the mainstem budget works as an accounting identity that shows which term absorbed the shortfall. GRACE is the independent check, and it records the whole basin losing 2.7 km³ a year over the same period.

Natural flow above Imperial Dam includes the Virgin, Little Colorado and Bill Williams rivers, but the mainstem uses leave out consumption on those rivers. Adding Nevada and Utah tributary use (0.29 MAF a year, all above Imperial Dam) raises the deficit to 1.12 MAF a year and the 2002 to 2020 total to 26.3 km³. Arizona's use on the Little Colorado and Bill Williams cannot be separated from its Gila use in the consumptive-use data, and Reclamation's documentation does not say whether these tributary depletions are added back to natural flow, so the deficit is reported as 0.83 to 1.12 MAF a year.
""")

code(r"""
# Upper bound on how much untracked Lower Basin reservoirs could bias the groundwater residual:
# Salt River Project system ~2.3 MAF and Lake Pleasant 812,100 af conservation capacity (Reclamation), full to empty.
cap_km3 = (2.3 + 0.8121) * KM3_PER_MAF
print(f"Lower Basin tributary use 2002-2020: {cul.lower_tributary_use_kaf.loc[yrs].mean():.2f} MAF/yr; "
      f"groundwater residual trend {trends.set_index(['basin', 'component']).trend[('Lower', labels['GW'])]:.2f} km³/yr; "
      f"untracked-reservoir bound {cap_km3 / span:.2f} km³/yr")
""")

md(r"""
The groundwater loss belongs to a separate budget that the mainstem numbers leave out. Lower Basin tributary use, most of it on Arizona tributaries such as the Gila, averaged 2.5 MAF a year from 2002 to 2020, and the GRACE residual shows the Lower Basin losing 1.25 to 1.31 km³ of groundwater a year. The two are consistent with groundwater pumping supplying part of the tributary use, but this analysis does not test that link directly. The residual also absorbs storage change in reservoirs outside the nine tracked here. The Salt River Project reservoirs (about 2.3 MAF) and Lake Pleasant (about 0.81 MAF) could shift the Lower Basin groundwater trend by at most 0.16 km³ a year, even if they went from full to empty over the record. Consumptive-use figures come from Reclamation's recalculated 1971 to 2024 data releases; 2021 to 2024 are provisional, and natural flow above Imperial Dam is published only through 2020.
""")

# ----------------------------------------------------------------------------------------------
md(r"""
### 3.3 What reaches the delta (Prediction 3)
""")

code(r"""
ex = mex.excess_of_treaty_af                                                  # acre-feet, 1971-2024
yy = list(range(1971, 2025))
sur = nf.loc[yy] > ALLOC
share = ex.loc[1971:2020] / (cy.above_imperial_af.loc[1971:2020] * 1e6)
mw = stats.mannwhitneyu(ex.loc[yy][sur.values], ex.loc[yy][~sur.values])
tab7 = pd.DataFrame({"Years": [sur.sum(), (~sur).sum()],
                     "Median excess delivery (acre-feet)": [ex.loc[yy][sur.values].median(), ex.loc[yy][~sur.values].median()],
                     "Median share of natural flow above Imperial, 1971-2020 (%)":
                         [share[sur.loc[1971:2020].values].median() * 100, share[~sur.loc[1971:2020].values].median() * 100]},
                    index=["Surplus years (natural flow > 16.5 MAF)", "Other years"])
display(Markdown("**Table 9. Water passing Morelos Dam in excess of the treaty, surplus versus other years, 1971 to 2024**"))
tab7["Median excess delivery (acre-feet)"] = tab7["Median excess delivery (acre-feet)"].map("{:,.0f}".format)
display(tab7.round(1))
lx, s_ = np.log10(ex.loc[yy].values), sur.values
obs = np.median(lx[s_]) - np.median(lx[~s_])
rng = np.random.default_rng(RNG); null = []
for _ in range(10000):      # move the surplus labels in 5-year blocks so runs of wet years stay together
    idx = np.concatenate([np.arange(i, i + 5) % len(lx) for i in rng.integers(0, len(lx), len(lx) // 5 + 1)])[:len(lx)]
    lab = s_[idx]
    null.append(np.median(lx[lab]) - np.median(lx[~lab]) if lab.any() and (~lab).any() else 0)
print(f"block-permutation p = {(np.array(null) >= obs).mean():.4f}")
print(f"Mann-Whitney p = {mw.pvalue:.4f}; 1979-1999 share of all excess {ex.loc[1979:1999].sum() / ex.loc[yy].sum():.1%}; "
      f"1983-1987 total {ex.loc[1983:1987].sum() / 1e6:.1f} MAF; surplus years since 2000: "
      f"{ {y: int(ex[y]) for y in sur[sur].index if y >= 2000} }")
chk = (ex.loc[2002:2024] / other.loc[2002:2024] - 1).abs()
print(f"Reclamation excess vs IBWC 'other water', 2002-2024: exact (<0.1%) in {(chk < 0.001).sum()} of {len(chk)} years, max difference {chk.max():.1%}")
s02 = (ex.loc[2002:2020] + pulse.reindex(range(2002, 2021)).fillna(0)) / (cy.above_imperial_af.loc[2002:2020] * 1e6)
print(f"2002-2020 mean share reaching the channel (incl. 2014 pulse) {s02.mean():.2%}; 2014 {s02.loc[2014]:.2%}; "
      f"mean 2002-2011 {ex.loc[2002:2011].mean():,.0f} af, 2015-2024 {ex.loc[2015:2024].mean():,.0f} af")
""")

md(r"""
Water reaches the delta in volume only when the river carries more than it has been promised. From 1971 to 2024, deliveries to Mexico in excess of the treaty, which arrive at the border unscheduled and largely pass Morelos Dam into the channel, had a median of 1.32 MAF in the 18 years when natural flow at Lees Ferry exceeded 16.5 MAF, against 49,000 acre-feet in the other 36 years (Mann-Whitney p = 0.001; block permutation p < 0.001). As a share of the natural flow above Imperial Dam, the median was 7.8% in surplus years and 0.5% in other years from 1971 to 2020. The wet years from 1979 to 1999 carried 97% of all the excess water in the record, including 48.5 MAF from 1983 to 1987.

Since 2000 even the surplus years sent little water past Morelos Dam (at most 0.12 MAF in 2005, 2011, 2019 and 2023). From 2002 to 2020, the unscheduled water that reached the channel averaged 0.6% of the natural flow above Imperial Dam, and it fell from about 85,000 acre-feet a year in 2002 to 2011 to about 25,000 acre-feet a year in 2015 to 2024.
""")

code(r"""
y3 = list(range(1971, 2021))
X = pd.DataFrame({"Natural flow, Lees Ferry": nf.loc[y3],
                  "Actual-use surplus": cy.above_imperial_af.loc[y3] - (use.upper_total_incl_reservoir_evap_af
                                        + use.lower_mainstream_incl_reservoir_evap_af + use.mexico_treaty_af).loc[y3],
                  "Mead + Powell storage, 1 Jan": (st_jan1.mead_af + st_jan1.powell_af).loc[y3]}, index=y3)
ly = np.log10(mex.excess_of_treaty_af.loc[y3].values)
rows = []
for cols in [["Natural flow, Lees Ferry"], ["Actual-use surplus"], ["Mead + Powell storage, 1 Jan"],
             ["Actual-use surplus", "Mead + Powell storage, 1 Jan"]]:
    Z = (X[cols] - X[cols].mean()) / X[cols].std()
    f = sm.OLS(ly, sm.add_constant(Z.values)).fit(cov_type="HAC", cov_kwds={"maxlags": 3})
    rows.append({"Predictors": " + ".join(cols), "R²": f.rsquared,
                 **{f"Std. coefficient: {c}": f"{v:.2f} (p {'< 0.001' if pv < 0.001 else f'= {pv:.3f}'})" for c, v, pv in zip(cols, f.params[1:], f.pvalues[1:])}})
display(Markdown("**Table 10. What explains log₁₀ deliveries in excess of the treaty, 1971 to 2020 (standardized OLS, HAC errors)**"))
display(pd.DataFrame(rows).set_index("Predictors").round(2).fillna(""))
full = X["Mead + Powell storage, 1 Jan"] > X["Mead + Powell storage, 1 Jan"].quantile(0.75)
grp = np.where((X["Actual-use surplus"] > 0) & full, "surplus, storage top quarter",
               np.where(X["Actual-use surplus"] > 0, "surplus, less storage", "no surplus"))
exc = mex.excess_of_treaty_af.loc[y3]
print(f"storage top-quarter threshold {X['Mead + Powell storage, 1 Jan'].quantile(0.75):.1f} MAF")
print(pd.Series(exc.values).groupby(grp).agg(["size", "median"]).round(0).to_string())
""")

md(r"""
Reservoir storage explains deliveries better than supply does. In a regression of log excess deliveries for 1971 to 2020, 1 January storage in Mead and Powell explains 37% of the variance and actual-use surplus 25%. Together they explain 53%, and both stay significant (Table 10). In the eight years with a surplus and storage above 42.8 MAF (the top quarter), the median delivery was 7.2 MAF. In the 18 surplus years with less storage it was 47,000 acre-feet, no more than in the 24 years without a surplus (70,000 acre-feet). The delta gets water when the river runs a surplus and the reservoirs have no room left to hold it, and the deficits in Section 3.2 are what keep the reservoirs from filling.
""")

code(r"""
m = uses.mean()
chan = (ex.loc[yrs] + pulse.reindex(yrs).fillna(0)).mean() / 1e6
steps = [("Natural supply\nabove Imperial", supply.mean()), ("Upper Basin\nuse", -m["Upper Basin use"]),
         ("Lower Basin\nmainstem use", -m["Lower Basin mainstem use"]), ("Reservoir\nevaporation", -m["Reservoir evaporation"]),
         ("Mexico: diverted\nat Morelos Dam", -(m["Deliveries to Mexico"] - chan)), ("Reaches the\nchannel", -chan)]
cols = [INK2, UCOL["Upper Basin use"], UCOL["Lower Basin mainstem use"], UCOL["Reservoir evaporation"], UCOL["Deliveries to Mexico"], "#257de0"]
fig, (a1, a2) = plt.subplots(1, 2, figsize=(12, 4.6), gridspec_kw={"width_ratios": [1.25, 1]})
level = 0.0
for i, ((lab, v), c) in enumerate(zip(steps, cols)):
    lo, hi = (0, v) if i == 0 else (level + v, level)
    a1.bar(i, hi - lo, bottom=lo, color=c, width=0.7, edgecolor="white", lw=0.8)
    a1.text(i, hi + 0.25, f"{abs(v):.2f}", ha="center", va="bottom", fontsize=8.5, color=INK)
    level = v if i == 0 else level + v
    if i < len(steps) - 1:
        a1.hlines(level, i + 0.35, i + 0.65, color=MUTED, lw=0.8)
a1.bar(len(steps), level, color="#ec4647", width=0.7, edgecolor="white", lw=0.8)
a1.text(len(steps), level - 0.25, f"{level:.2f}".replace("-", "−"), ha="center", va="top", fontsize=8.5, color=INK)
a1.axhline(0, color=INK2, lw=0.9)
a1.set_xticks(range(len(steps) + 1), [s[0] for s in steps] + ["Left over\n(drawn from storage)"], fontsize=7.8)
a1.set(ylabel="Million acre-feet per year (2002–2020 mean)", ylim=(-2, 15.5))
a1.grid(axis="x", visible=False)
a1.set_title("a. Where the natural supply goes")
yb = np.array(y3); top = (grp == "surplus, storage top quarter")
a2.bar(yb[top], exc.values[top] / 1e3, color="#257de0", width=0.8, edgecolor="white", lw=0.6,
       label=f"Surplus and Mead + Powell in top quarter ({top.sum()} years)")
a2.bar(yb[~top], exc.values[~top] / 1e3, color=MUTED, width=0.8, edgecolor="white", lw=0.6, label=f"All other years ({(~top).sum()})")
a2.scatter([2014], [pulse.loc[2014] / 1e3], marker="D", s=30, color=C["RES"], edgecolor="white", zorder=5,
           label="2014 pulse flow (Minute 319)")
for lab, sel, col in [("median, surplus + near-full storage", top, "#1b64be"), ("median, all other years", ~top, INK2)]:
    mm = np.median(exc.values[sel]) / 1e3
    a2.axhline(mm, color=col, lw=1, ls="--")
    a2.text(2020.6 if sel is top else 2012.4, mm * (0.88 if sel is top else 1.12), f"{lab}: {mm:,.0f}", fontsize=8, color=col, ha="right",
            va="top" if sel is top else "bottom", bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.85), zorder=6)
a2.set_yscale("log")
a2.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f"{v:,.0f}"))
a2.set(ylabel="Thousand acre-feet per year (log scale)", xlim=(1970, 2021), ylim=(3, 4e4))
a2.set_xticks(range(1975, 2021, 10))
a2.legend(loc="upper center", bbox_to_anchor=(0.5, -0.1), fontsize=8, ncol=1)
a2.set_title("b. Water passing Morelos Dam in excess of the treaty, 1971 to 2020")
fig.suptitle("Figure 7. The delta gets water in volume only when supply exceeds use and the reservoirs are nearly full", x=0.01, ha="left",
             fontsize=10, weight="bold")
plt.tight_layout(); plt.savefig(FIG / "fig7_delta.png", dpi=200, bbox_inches="tight"); plt.show()
""")

md(r"""
The 2014 pulse flow under Minute 319 released about 107,000 acre-feet into the channel and raised that year's share to about 1%. About 94% of it infiltrated within two months, and groundwater that rose by up to 9 m near the channel returned to pre-pulse levels within six months (Flessa et al., 2026). Satellite greenness along the riparian corridor rose after the pulse but fell back within about a year (Nagler et al., 2018). The roughly 1.4 MAF a year of treaty water that Mexico receives is diverted into canals at Morelos Dam and does not reach the channel.

Managed environmental water adds a similar small amount. Minutes 319 and 323 allocated about 57,600 acre-feet of base flows and 70,000 acre-feet to restoration sites, plus 140,000 acre-feet of in-channel flows in 2021, 2022, 2024 and 2025, most of it routed through Mexicali Valley canals (Flessa et al., 2026). That is roughly 24,000 acre-feet a year over 2015 to 2025, so all water reaching the delta corridor stays well under 1% of natural flow. The restored sites cover 559 hectares, they are not self-sustaining, and preserving them takes about 6,900 acre-feet of irrigation a year (Flessa et al., 2026).

No gauge measures the annual flow passing Morelos Dam into the channel, so these figures come from Reclamation's record of deliveries in excess of the treaty and from IBWC's pulse-flow volume. For 2002 to 2024, Reclamation's record matches IBWC's reported "other water" arriving in the limitrophe reach exactly in most years and within 8% in all of them.
""")

# ----------------------------------------------------------------------------------------------
md(r"""
### 3.4 Bonus: filling the 2017 to 2018 GRACE gap

GRACE ended in June 2017 and GRACE-FO began delivering data in June 2018. A regression from reservoir, soil-moisture and snow anomalies to whole-basin TWS fills the gap. The features are those three anomalies, the annual sine and cosine of the month, and decimal year (a proxy for the slow groundwater trend that the components do not carry).
""")

code(r"""
feat = pd.DataFrame({"SM": anomaly(sm_km3.sum(axis=1)), "SWE": anomaly(swe_km3.sum(axis=1)),
                     "RES": anomaly(res_km3.sum(axis=1))}).dropna()
feat = feat[feat.index >= pd.Period("2002-04", "M")]
yr = (feat.index.to_timestamp() - pd.Timestamp("2002-01-01")).days.values / 365.25
feat["sin"], feat["cos"], feat["year"] = np.sin(2*np.pi*yr), np.cos(2*np.pi*yr), yr
target = B[B.basin == "Whole basin"].TWS
Xtr, ytr = feat.loc[target.index], target.values
groups = Xtr.index.year
models = {"Linear regression": LinearRegression(),
          "Random forest": RandomForestRegressor(n_estimators=400, min_samples_leaf=3, random_state=RNG)}
scores, preds = {}, {}
for name, mdl in models.items():
    p_cv = cross_val_predict(mdl, Xtr, ytr, groups=groups, cv=GroupKFold(n_splits=groups.nunique()))
    scores[name] = {"MAE (km³)": mean_absolute_error(ytr, p_cv), "R²": r2_score(ytr, p_cv)}
    preds[name] = mdl.fit(Xtr, ytr).predict(feat)
display(Markdown("**Table 11. Leave-one-year-out cross-validated skill for whole-basin TWS**"))
display(pd.DataFrame(scores).T.round(2))
gap = feat.index[(feat.index >= pd.Period("2017-07", "M")) & (feat.index <= pd.Period("2018-05", "M"))]
best = min(scores, key=lambda k: scores[k]["MAE (km³)"])
fill = pd.Series(preds[best], index=feat.index).loc[gap]
print(f"Best model: {best}; gap estimate Jul 2017 to May 2018: mean {fill.mean():.1f} km³ (range {fill.min():.1f} to {fill.max():.1f})")

fig, ax = plt.subplots(figsize=(10, 3.6))
ty = target.reindex(pd.period_range(target.index.min(), target.index.max(), freq="M"))
ax.plot(ty.index.to_timestamp(), ty.values, color=INK, lw=1.6, label="GRACE/GRACE-FO (observed)")
win = feat.loc["2015-01":"2020-12"].index
ax.plot(win.to_timestamp(), pd.Series(preds[best], index=feat.index).loc[win], color="#257de0", lw=1.2, ls="--", label=f"{best} (fit)")
ax.plot(gap.to_timestamp(), fill.values, color="#257de0", lw=2.2, label="Gap estimate")
ax.set(xlim=(pd.Timestamp("2015-01-01"), pd.Timestamp("2021-01-01")), ylabel="Whole-basin TWS anomaly (km³)")
ax.legend(fontsize=8, loc="lower left")
ax.set_title("Figure 8. Filling the GRACE to GRACE-FO gap from reservoir and land-surface storage")
plt.tight_layout(); plt.savefig(FIG / "fig8_gap_fill.png", dpi=200, bbox_inches="tight"); plt.show()
""")

md(r"""
Under leave-one-year-out cross-validation, the linear regression beats the random forest (MAE 8.6 versus 9.5 km³), because the components add up to TWS almost linearly and a random forest cannot extrapolate a trend into a held-out year. The gap estimate (about −25 km³) is used only to draw a continuous record.
""")

# ==============================================================================================
md(r"""
## 4. Discussion

### 4.1 Prediction 1 held

Allocations ran at a median of 1.34 times the natural flow at Lees Ferry from 2000 to 2024, and 1.23 times the flow above Imperial Dam from 2000 to 2020, while Aqueduct placed 93% of the Upper Basin at Low or Low-Medium depletion. Counting the 7.5 MAF the Upper Basin must deliver downstream raises its depletion to 0.96 of natural flow, which is Extremely High in Aqueduct's own classes. The source region looks barely used only because the score leaves out that commitment and scores small sub-basins one at a time. Las Vegas scores "Low" for a related reason. Aqueduct does score the Lower Basin and the delta as Extremely High, so its blind spot is the source and the cities whose local sub-basin carries the mainstem rather than the river as a whole.

### 4.2 Prediction 2 held in part

The cumulative mainstem deficit for 2002 to 2020 (19.4 to 26.3 km³) brackets the 21.6 km³ the nine reservoirs lost, so the mainstem shortfall was paid from Lake Mead, Lake Powell and the smaller reservoirs upstream. That match is partly an accounting identity, but GRACE records the basin losing storage independently of Reclamation's accounts. The groundwater part of the prediction holds for the Lower Basin, where groundwater is the largest and most robust loss in all three land-surface models. It does not hold cleanly for the whole basin, where groundwater is the largest point estimate but cannot be separated from soil moisture and reservoirs, and where it is not significant over 2002 to 2020.

### 4.3 Prediction 3 held, through reservoir storage

Deliveries past Morelos Dam were about 27 times larger in surplus years than in other years, and in other years they were about 0.5% of the natural flow above Imperial Dam. Reservoir storage turns out to be the stronger control. The large deliveries came only when the river ran a surplus and Mead and Powell were nearly full, which happened in eight years, all before 2000. Over-allocation reaches the delta through the reservoirs, because the deficits that draw them down also leave room to absorb any surplus. Managed environmental flows since 2014 have kept restored sites alive, but they add only about 24,000 acre-feet a year.

### 4.4 Why a geologist should care

* About 1.3 of the Lower Basin's 2.1 km³ yr⁻¹ of storage loss is groundwater from the alluvial basin-fill aquifers of the Basin and Range. Those aquifers recharge over centuries to millennia, while reservoirs can recover in a few wet years.
* Pumped basin-fill aquifers compact. Subsidence and earth fissures already affect more than 3,000 square miles of Arizona, including growing parts of Phoenix and Tucson (Arizona Geological Survey, n.d.). A data center on a declining aquifer carries a foundation risk as well as a supply risk.
* The delta's remaining riparian habitat depends on groundwater under the channel. The 2014 pulse raised that groundwater by up to 9 m, the rise was gone within six months, and the greening faded within a year (Flessa et al., 2026; Nagler et al., 2018).
* For water-intensive facilities, a screen built on the geology would weight each supply source by its share, compare that source's allocations with its natural flow, and add its GRACE storage trend to the long-run score.

### 4.5 Limitations
""")

code(r"""
# Sensitivity of the groundwater residual to the soil-moisture model: the Castle et al. (2014) window.
d = B[B.basin == "Whole basin"]
rep = pd.DataFrame({labels[c]: harmonic_trend(d[c], "2004-12", "2013-11") for c in ["TWS", "GW", "SM", "RES"]}).T
display(Markdown("**Table 12. Whole-basin trends over the Castle et al. (2014) window, Dec 2004 to Nov 2013 (km³ yr⁻¹, Noah)**"))
display(rep[["trend", "ci95", "p", "n"]].round(2))
""")

md(r"""
* All three GLDAS-2.1 models dry the soil column over the Castle et al. (2014) window (Dec 2004 to Nov 2013), so the residual rises there (+1.3 to +2.5 km³ yr⁻¹ for the whole basin, Tables 7 and 12) where Castle et al. report a fall. The difference does not come from the choice of model alone and may reflect GLDAS and GRACE product versions, which this analysis does not test.
* GRACE mascons are about 100,000 km², so signal can leak across the basin boundary. The interior-mascon check changes the Lower Basin trend by about 0.1 km³ yr⁻¹.
* Natural flow above Imperial Dam is published only through 2020, and consumptive use for 2021 to 2024 is provisional.
* No gauge measures flow passing Morelos Dam into the channel, so Section 3.3 relies on Reclamation's and IBWC's reported delivery volumes.
* Aqueduct's scores average 1979 to 2019, while the deficits are measured from 2000 onward, so part of the gap between the score and the deficit is a gap in time.
* The mainstem budget is close to an accounting identity, because natural flow is computed from the same use, evaporation and storage terms. Whether Reclamation adds Lower Basin tributary depletions back to natural flow is not documented, which leaves the deficit between 0.83 and about 1.12 MAF a year.
* Only nine reservoirs are subtracted from GRACE. Untracked Lower Basin reservoirs could shift the groundwater trend by up to 0.16 km³ a year, and untracked Upper Basin reservoirs are not bounded here.
* Deliveries in excess of the treaty measure water passing Morelos Dam, not water reaching the Gulf of California. The ecological evidence comes from published monitoring of the pulse and restoration flows rather than from an analysis of vegetation here.

## 5. Conclusions

* The Colorado River's allocations exceeded its natural flow at Lees Ferry in 21 of the last 25 years. Counting the Upper Basin's delivery obligation raises its depletion from Aqueduct's Low to Extremely High (0.96 of natural flow).
* From 2002 to 2020, the mainstem deficit of 0.83 to 1.12 MAF a year was paid from reservoir storage. The Lower Basin lost a further 1.25 to 1.31 km³ a year of groundwater outside the mainstem budget, a result that holds across three land-surface models.
* Water reaches the delta in volume only when supply exceeds use and the reservoirs are nearly full, which last happened before 2000. Since then less than 1% of natural flow has reached the delta corridor, managed environmental water included.
* For siting water-intensive infrastructure such as AI data centers, these results suggest adding each supply source's allocation ratio and GRACE storage trend to the local Aqueduct score. That screen is proposed here and has not yet been tested.

## References

* Arizona Geological Survey (n.d.). Earth fissures and subsidence. https://azgs.arizona.edu/geohazards/earth-fissures-subsidence
* Beaudoing, H., & Rodell, M. (2020). GLDAS Noah Land Surface Model L4 monthly 0.25 × 0.25 degree, Version 2.1. NASA GES DISC. https://doi.org/10.5067/SXAVCZFAQLNO
* Castle, S. L., Thomas, B. F., Reager, J. T., Rodell, M., Swenson, S. C., & Famiglietti, J. S. (2014). Groundwater depletion during drought threatens future water security of the Colorado River Basin. *Geophysical Research Letters*, 41(16), 5904–5911. https://doi.org/10.1002/2014GL061055
* City of Phoenix Water Services. Phoenix's drinking water supply. https://www.phoenix.gov/administration/departments/waterservices/supply-conservation/supply-availability.html
* Colorado Springs Utilities. Colorado River negotiations. https://www.csu.org/blog/colorado-river-negotiations
* Congressional Research Service (2026). *Management of the Colorado River: Water allocations, drought, and the federal role* (R45546, updated November 17, 2026).
* Denver Water. Where Denver's water comes from. https://www.denverwater.org
* Flessa, K. W., Gómez-Sapiens, M., González-Sargas, E., & Real Rangel, R. (2026, June 15). *The State of the Colorado River Delta: Effects of Environmental Water Deliveries, 2014–2025.* Based on a report to Centro Luken. https://www.usu.edu/ilwa/coloradoriver/files/research/deliveries-flessa-june-15.pdf
* International Boundary and Water Commission (2002–2024). Annual Colorado River salinity reports. https://www.ibwc.gov/reports-studies/
* International Boundary and Water Commission (2018). *Minute 319 Colorado River limitrophe and delta environmental flows monitoring, final report.*
* Kuzma, S., Bierkens, M. F. P., Lakshman, S., Luo, T., Saccoccia, L., Sutanudjaja, E. H., & Van Beek, R. (2023). *Aqueduct 4.0: Updated decision-relevant global water risk indicators*. World Resources Institute. https://doi.org/10.46830/writn.23.00061
* Metropolitan Water District of Southern California. Securing our imported supplies. https://mwdh2o.com/securing-our-imported-supplies
* Nagler, P. L., Jarchow, C. J., & Glenn, E. P. (2018). Remote sensing vegetation index methods to evaluate changes in greenness and evapotranspiration in riparian vegetation in response to the Minute 319 environmental pulse flow to Mexico. *Proceedings of the International Association of Hydrological Sciences*, 380, 45–54.
* NASA Goddard Hydrological Sciences Laboratory (2020). GLDAS VIC and Catchment (CLSM) Land Surface Model L4 monthly 1.0 × 1.0 degree, Version 2.1 (GLDAS_VIC10_M, GLDAS_CLSM10_M). NASA GES DISC.
* Southern Nevada Water Authority. Where your water comes from. https://www.snwa.com/water-resources/where-water-comes-from/
* U.S. Bureau of Reclamation. Colorado River natural flow data: provisional Lees Ferry 1906–2024 and current 1906–2020. https://www.usbr.gov/lc/region/g4000/NaturalFlow/
* U.S. Bureau of Reclamation. Lower Colorado River System consumptive uses and losses data, 1971–2024. https://www.usbr.gov/lc/region/g4000/wtracct.html
* U.S. Bureau of Reclamation. Reclamation Information Sharing Environment (RISE), daily reservoir storage. https://data.usbr.gov
* U.S. Bureau of Reclamation. Salt and Verde River Reservoir System pilot study (WaterSMART) and New Waddell Dam facility data (reservoir capacities).
* U.S. Bureau of Reclamation (2025). Upper Colorado River System consumptive uses and losses, 1971–2024 recalculated data release (v24.5).
* U.S. Geological Survey. Watershed Boundary Dataset, HU2 regions 14 and 15. The National Map.
* Watkins, M. M., Wiese, D. N., Yuan, D.-N., Boening, C., & Landerer, F. W. (2015). Improved methods for observing Earth's time variable mass distribution with GRACE using spherical cap mascons. *Journal of Geophysical Research: Solid Earth*, 120, 2648–2671. Data: JPL GRACE/GRACE-FO Mascon RL06.3Mv04, PO.DAAC.
""")

nb = nbf.v4.new_notebook()
nb["cells"] = cells
nb["metadata"] = {"kernelspec": {"name": "python3", "display_name": "Python 3"}, "language_info": {"name": "python"},
                  "colab": {"provenance": []}}
nbf.write(nb, "GEOL557A_Final_ColoradoRiver_WaterStress_v4.ipynb")
print(len(cells), "cells written")
