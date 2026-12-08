"""Writes GEOL557A_Final_ColoradoRiver_WaterStress.ipynb from the cell list below.

Keeping the notebook source in a script makes revisions reviewable as plain diffs.
Run from final_project_solo/:  python scripts/make_notebook.py
"""
import nbformat as nbf

cells = []
md = lambda s: cells.append(nbf.v4.new_markdown_cell(s.strip("\n")))
code = lambda s: cells.append(nbf.v4.new_code_cell(s.strip("\n")))

# ----------------------------------------------------------------------------------------------
md(r"""
# Does a basin-level stress score see a shared, over-allocated river?

## GRACE/GRACE-FO storage loss in the Colorado River Basin compared with WRI Aqueduct 4.0 baseline water stress

**Amanda Kelley-Teng** · GEOL 557A Earth Resource Data Science · Colorado School of Mines · Fall 2026 · Solo final project (draft for peer review)

---

### Abstract

Water-risk screening for new infrastructure, including AI data centers, usually relies on the WRI Aqueduct baseline water stress score of the sub-basin under the site. We test whether that score captures the risk of a shared, over-allocated source, using the Colorado River as the case. We combine NASA GRACE/GRACE-FO mascon storage (2002 to 2026), GLDAS soil moisture and snow, and daily storage for nine Reclamation reservoirs to build a monthly storage budget for the Upper and Lower Colorado River Basins, and compare it with Aqueduct 4.0 scores.

* The Upper Basin, which supplies most of the river and the Front Range transfers, scores Low to Medium-High over 93% of its area (mean 1.4 of 5), yet it lost total storage at 0.56 ± 0.48 km³ yr⁻¹.
* The Lower Basin lost 2.1 ± 0.5 km³ yr⁻¹, of which groundwater accounts for about 1.3 km³ yr⁻¹. Across the whole basin, storage fell by about 65 km³ over 24 years.
* Las Vegas, which takes about 90% of its water from Lake Mead, scores "Low". The other five importing cities score "Extremely High" for their local basins, so the score tells them nothing about the failing source.
* Across 34 western mascons, the score correlates only weakly with the observed storage trend (Spearman ρ = −0.34).

For siting decisions, the stress of the water's source basin and its observed storage trend should be screened alongside the local score. The groundwater estimate depends on the land-surface model used, which we flag for review.
""")

md(r"""
**Contents.** 1 Introduction · 2 Methods (data, import, wrangling, statistical methods) · 3 Results (maps, storage budget, trends, score-versus-storage comparison, bonus machine-learning gap fill) · 4 Discussion · 5 Conclusions · References

**Running this notebook.** Everything runs top to bottom in Google Colab or a local Jupyter kernel. The first code cell installs any missing package and downloads the processed data bundle (about 35 MB) from this project's GitHub folder, so no login is needed. How the bundle was cut from the raw NASA, USGS, Reclamation and WRI files is documented in `scripts/build_bundle.py` and `data/SOURCES.md`.
""")

# ----------------------------------------------------------------------------------------------
md(r"""
## 1. Introduction

Site-selection screens for water-intensive infrastructure (AI data centers are the current example) usually start with the WRI Aqueduct **baseline water stress** score. The score is the ratio of water demand to available renewable supply in the sub-basin where a facility sits, averaged over 1979 to 2019 and binned from "Low" to "Extremely High" (Kuzma et al., 2023). Aqueduct's own documentation says it does not model inter-basin transfers, and its authors describe it as a prioritization tool to be followed by local study.

The Colorado River is the clearest case where those two caveats matter. Its streamflow is described as the most over-allocated in the world (Castle et al., 2014), and its water serves cities on both sides of the basin boundary:

* **Inside the basin:** Las Vegas (about 90% of supply from Lake Mead) and Phoenix (about 40% through the Central Arizona Project).
* **Outside the basin:** Southern California (about 20 to 25% of the Metropolitan Water District's supply through the Colorado River Aqueduct), Denver (about 50% from West Slope tributaries) and Colorado Springs (60 to 70%).

All of these metro areas are also data-center markets. A score computed for the sub-basin under a building cannot, by construction, see that half of the building's water comes from a different, shrinking basin.

GRACE and GRACE-FO weigh the water column from orbit. Their monthly terrestrial water storage (TWS) anomalies capture what the long-run average misses: whether storage is actually being lost. Subtracting reservoir storage (Reclamation gauges) and soil moisture plus snow (the GLDAS land-surface model) leaves an estimate of the groundwater change, which is the slowest-recharging and least-regulated part of the budget.

**Research questions**

1. **Does the basin-level score capture the shared source?** How does Aqueduct baseline water stress distribute across the Upper and Lower Colorado River Basins, and what does it report for the cities that import Colorado River water?
2. **How do observed storage declines compare?** What are the 2002 to 2026 trends in total and groundwater storage for each basin, and do places with higher Aqueduct scores lose storage faster?
""")

# ----------------------------------------------------------------------------------------------
md(r"""
## 2. Methods

### 2.1 Data sources

| # | Dataset | What it measures | Resolution and period | Access |
|---|---|---|---|---|
| 1 | NASA JPL GRACE and GRACE-FO Mascon RL06.3Mv04 (`TELLUS_GRAC-GRFO_MASCON_GRID_RL06.3_V4`) | TWS anomaly, cm liquid-water equivalent, relative to the 2004.0 to 2009.999 mean | 3° equal-area mascons on a 0.5° grid; monthly, Apr 2002 to Sep 2026 (with an 11-month gap in 2017 to 2018) | PO.DAAC, Earthdata login |
| 2 | NASA GLDAS Noah Land Surface Model L4 monthly 0.25°, v2.1 (`GLDAS_NOAH025_M`) | Soil moisture in four layers to 2 m, snow water equivalent, canopy water (kg m⁻² = mm) | 0.25°; monthly, Mar 2002 to Aug 2026 | GES DISC via Earthdata Cloud OPeNDAP |
| 3 | USGS Watershed Boundary Dataset, HU2 regions 14 and 15 | Upper and Lower Colorado Region boundaries | Polygon | The National Map WBD service |
| 4 | Bureau of Reclamation RISE | Daily storage (acre-feet) for Lake Mead, Lake Powell, Flaming Gorge, Navajo, Blue Mesa, Fontenelle, Morrow Point, Lake Mohave and Lake Havasu | Daily, Jan 2000 to Dec 2026 | RISE API |
| 5 | WRI Aqueduct 4.0 baseline annual | Baseline water stress (BWS) score, 0 to 5, and groundwater table decline (GTD), cm yr⁻¹ | HydroBASINS level-6 sub-basin × state × aquifer polygons | WRI download |

HU2 region 15 includes the Sonoran drainages south of the border, so the Lower Basin GRACE and GLDAS totals include them; the Aqueduct comparison covers only the U.S. part, because the bundle keeps U.S. polygons only.

The processed bundle keeps all values unchanged. It only cuts each source to the western U.S.: the GRACE grid, the Aqueduct polygons (with geometry simplified to about 1 km so the file fits on GitHub) and a 30 to 44 °N, 121 to 104 °W window for GLDAS.
""")

md(r"""
### 2.2 Setup

The cell below installs anything missing, then downloads each data file into `./data/` if it is not already there. Running from a clone of the repository uses the local copies; running in Colab fetches them from GitHub.
""")

code(r"""
import importlib, subprocess, sys

# Colab ships pandas, numpy, matplotlib, scikit-learn and statsmodels; geopandas, pyogrio and a
# netCDF reader are installed here only if the running environment lacks them.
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
import statsmodels.api as sm
from scipy import stats
from shapely.geometry import box
from IPython.display import display, Markdown
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import GroupKFold, cross_val_predict
from sklearn.metrics import mean_absolute_error, r2_score

warnings.filterwarnings("ignore", category=RuntimeWarning)   # pyogrio notes about multi-part polygons
pd.set_option("display.width", 140)
RNG = 557                                                     # fixed seed for the random forest

# Data location. A clone of the repo already has data/; Colab downloads it from GitHub.
BRANCH = "final-project-solo"   # GitHub branch that holds the data bundle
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
}
for name in FILES.values():
    if not (DATA / name).exists():
        print("downloading", name)
        urllib.request.urlretrieve(REPO_RAW + name, DATA / name)

# Figure style: thin marks, recessive grid, text in neutral inks.
INK, INK2, GRID = "#191919", "#666666", "#e7e7e7"
C = {"TWS": INK, "GW": "#257de0", "SM": "#f47230", "RES": "#00b894", "SWE": "#f2a600"}   # fixed categorical order
plt.rcParams.update({"figure.dpi": 110, "axes.edgecolor": "#c2c2c2", "axes.labelcolor": INK2,
                     "xtick.color": INK2, "ytick.color": INK2, "axes.grid": True, "grid.color": GRID,
                     "grid.linewidth": 0.6, "axes.titlelocation": "left", "axes.titlesize": 11,
                     "axes.spines.top": False, "axes.spines.right": False, "legend.frameon": False})
EA = "EPSG:5070"            # CONUS Albers equal-area, for every area calculation
KM3_PER_AF = 1233.48e-9     # 1 acre-foot = 1,233.48 m^3
print({m.__name__: m.__version__ for m in [np, pd, xr, gpd, sm]})
""")

# ----------------------------------------------------------------------------------------------
md(r"""
### 2.3 Data import

**GRACE/GRACE-FO.** `lwe_thickness` is the TWS anomaly in cm. The file header confirms the 2004 to 2009 reference period and that the coastal-resolution (CRI) filter is not applied, which matters little for an inland basin.
""")

code(r"""
grace = xr.open_dataset(DATA / FILES["grace"])
print(grace.attrs["title"], "|", grace.attrs["summary"].split(" - ")[-1])
print("reference period removed:", grace.attrs["time_mean_removed"])
print(f"{grace.sizes['time']} months, {str(grace.time.values[0])[:10]} to {str(grace.time.values[-1])[:10]}; "
      f"grid {grace.sizes['lat']} x {grace.sizes['lon']} cells at 0.5 deg; {np.unique(grace.mascon_ID).size} mascons in the window")

# Months missing from the record: the GRACE/GRACE-FO gap plus scattered battery-management months.
months = pd.PeriodIndex(pd.to_datetime(grace.time.values), freq="M")
missing = pd.period_range(months.min(), months.max(), freq="M").difference(months)
print(f"{len(missing)} calendar months missing; longest gap {missing[(missing >= '2017-07') & (missing <= '2018-05')].min()} "
      f"to {missing[(missing >= '2017-07') & (missing <= '2018-05')].max()}")
""")

md(r"""
**GLDAS Noah.** The OPeNDAP CSV export stores one row per month, variable and latitude row, followed by 68 values from west to east. Ocean and missing cells are `-9999`.
""")

code(r"""
gldas_raw = pd.read_csv(DATA / FILES["gldas"], comment="#", header=None)
gldas_raw.columns = ["yyyymm", "var", "row"] + list(range(68))
print(gldas_raw.shape, "| variables:", sorted(gldas_raw["var"].unique()))
print("months:", gldas_raw.yyyymm.min(), "to", gldas_raw.yyyymm.max(), "| rows per month:",
      gldas_raw.groupby("yyyymm").size().unique())
gldas_raw.iloc[:3, :8]
""")

md(r"""
**Basin boundaries, reservoirs and Aqueduct.**
""")

code(r"""
basins = gpd.read_file(DATA / FILES["wbd"])[["huc2", "name", "areasqkm", "geometry"]]
basins["basin"] = basins.huc2.map({"14": "Upper", "15": "Lower"})
display(basins.drop(columns="geometry"))

rise = pd.read_csv(DATA / FILES["rise"], parse_dates=["date"])
print("RISE:", rise.shape, rise.date.min().date(), "to", rise.date.max().date())
print(rise.groupby("reservoir").storage_af.agg(["count", lambda s: s.isna().sum()]).rename(columns={"<lambda_0>": "missing"}).T.to_string())

aq = gpd.read_file(DATA / FILES["aqueduct"])
states = gpd.read_file(DATA / FILES["states"])
print("\nAqueduct polygons:", len(aq))
print(aq.bws_label.value_counts().to_string())
""")

# ----------------------------------------------------------------------------------------------
md(r"""
### 2.4 Data wrangling

**Step 1: weight every grid cell by how much of it lies inside each basin.** GRACE (0.5°) and GLDAS (0.25°) are regular latitude-longitude grids, so cells shrink toward the pole and straddle the basin boundary. For each cell we build its polygon and compute its area in an equal-area projection, then intersect it with each basin to get the share inside. A basin total is then the sum over cells of value × cell area × share. If the weights are right, the summed areas must reproduce the WBD areas.
""")

code(r"""
def basin_weights(lats, lons, res):
    # One row per grid cell: equal-area km^2 and the fraction of the cell inside each basin.
    cells = gpd.GeoDataFrame({"lat": np.repeat(lats, len(lons)), "lon": np.tile(lons, len(lats))},
                             geometry=[box(lo - res/2, la - res/2, lo + res/2, la + res/2) for la in lats for lo in lons],
                             crs=4326).to_crs(EA)
    cells["area_km2"] = cells.area / 1e6
    for _, b in basins.to_crs(EA).iterrows():
        cells["w_" + b.basin] = cells.intersection(b.geometry).area / 1e6     # km^2 of the cell inside the basin
    return pd.DataFrame(cells.drop(columns="geometry"))

w_grace = basin_weights(grace.lat.values, grace.lon.values - 360, 0.5)        # GRACE longitudes are 0-360
gl_lat, gl_lon = 30.125 + 0.25 * np.arange(56), -120.875 + 0.25 * np.arange(68)
w_gldas = basin_weights(gl_lat, gl_lon, 0.25)

check = pd.DataFrame({"WBD areasqkm": basins.set_index("basin").areasqkm,
                      "GRACE weights": [w_grace["w_" + b].sum() for b in basins.basin],
                      "GLDAS weights": [w_gldas["w_" + b].sum() for b in basins.basin]}).round(0)
display(Markdown("**Table 1. Basin areas (km²): WBD attribute versus the sum of grid-cell weights**"))
display(check)
""")

md(r"""
**Step 2: GRACE basin storage in km³.** A TWS anomaly of 1 cm over 1 km² is 10⁻⁵ km³.
""")

code(r"""
def basin_series(arr, weights, unit_to_km, index):
    # arr is (time, lat, lon); returns one km^3 column per basin.
    out = {}
    for b in ["Upper", "Lower"]:
        w = weights["w_" + b].values.reshape(arr.shape[1:])
        out[b] = np.nansum(arr * w, axis=(1, 2)) * unit_to_km
    return pd.DataFrame(out, index=index)

tws = basin_series(grace.lwe_thickness.values, w_grace, 1e-5, months)
tws = tws[~tws.index.duplicated()]          # guard: one value per calendar month
print(len(tws), "GRACE months")
tws.head(3)
""")

md(r"""
**Step 3: GLDAS soil moisture, snow and canopy water in km³.** We replace `-9999` with NaN, rebuild each month's 56 × 68 grid, sum the four soil layers (0 to 2 m), and group snow water equivalent with canopy water because both are small and fast. 1 mm over 1 km² is 10⁻⁶ km³.
""")

code(r"""
g = gldas_raw.replace(-9999, np.nan).set_index(["yyyymm", "var", "row"]).sort_index()
gl_months = sorted(gldas_raw.yyyymm.unique())
gl_index = pd.PeriodIndex([pd.Period(str(m), "M") for m in gl_months])

def gldas_var(v):
    # (time, 56, 68) array in mm for one variable
    return np.stack([g.loc[(m, v)].values for m in gl_months])

soil = sum(gldas_var(v) for v in ["SoilMoi0_10cm_inst", "SoilMoi10_40cm_inst", "SoilMoi40_100cm_inst", "SoilMoi100_200cm_inst"])
snow_canopy = gldas_var("SWE_inst") + gldas_var("CanopInt_inst")
sm_km3 = basin_series(soil, w_gldas, 1e-6, gl_index)
swe_km3 = basin_series(snow_canopy, w_gldas, 1e-6, gl_index)
print(f"basin-mean soil water to 2 m, long-run mean: Upper {sm_km3.Upper.mean() / w_gldas.w_Upper.sum() * 1e6:.0f} mm, "
      f"Lower {sm_km3.Lower.mean() / w_gldas.w_Lower.sum() * 1e6:.0f} mm")
""")

md(r"""
**Step 4: reservoirs.** Each dam is placed in a basin by a point-in-polygon join on its coordinates rather than by hand (coordinates from the RISE catalog; Glen Canyon and Blue Mesa dams from USGS GNIS). Daily storage is averaged to monthly means, and Lake Mohave's seven blank days are simply skipped by the mean. The Upper Basin total excludes Lake Mead because it is downstream of Lees Ferry.
""")

code(r"""
dams = pd.DataFrame({
    "reservoir": ["powell", "flaming_gorge", "navajo", "blue_mesa", "fontenelle", "morrow_point", "mead", "mohave", "havasu"],
    "lon": [-111.4844, -109.57304, -107.53047, -107.3355, -110.09665, -107.50955, -114.7374, -114.5694, -114.1385],
    "lat": [36.9375, 40.97789, 36.85932, 38.4527, 42.05781, 38.44437, 36.0163, 35.1979, 34.2964]})
dams = gpd.sjoin(gpd.GeoDataFrame(dams, geometry=gpd.points_from_xy(dams.lon, dams.lat), crs=4326),
                 basins[["basin", "geometry"]], how="left", predicate="within")
display(dams[["reservoir", "basin"]].set_index("reservoir").T)

res_monthly = rise.pivot_table(index=rise.date.dt.to_period("M"), columns="reservoir", values="storage_af", aggfunc="mean")
res_km3 = pd.DataFrame({b: res_monthly[dams.loc[dams.basin == b, "reservoir"]].sum(axis=1) * KM3_PER_AF
                        for b in ["Upper", "Lower"]})
print("Total reservoir storage (km^3), annual means:")
print(res_km3.sum(axis=1).groupby(res_km3.index.year).mean().loc[[2000, 2005, 2011, 2022, 2026]].round(1).to_string())
""")

md(r"""
**Step 5: one monthly table on a common baseline, and the groundwater residual.** GRACE anomalies are relative to the 2004 to 2009 mean, so every other component is converted to an anomaly about the same window before subtraction:

$$\Delta GW = \Delta TWS - \Delta SM - \Delta (SWE + canopy) - \Delta RES$$

Only months present in all three sources are kept (GRACE sets the calendar), which gives a tidy long table that is also saved to `output/`.
""")

code(r"""
def anomaly(s):
    # Subtract the 2004-2009 mean so the component shares GRACE's reference period.
    return s - s[(s.index >= pd.Period("2004-01", "M")) & (s.index <= pd.Period("2009-12", "M"))].mean()

frames = []
for b in ["Upper", "Lower"]:
    df = pd.concat({"TWS": tws[b], "SM": sm_km3[b], "SWE": swe_km3[b], "RES": res_km3[b]}, axis=1, join="inner")
    df = df.apply(anomaly)
    df["GW"] = df.TWS - df.SM - df.SWE - df.RES
    frames.append(df.assign(basin=b))
budget = pd.concat(frames)
total = budget.drop(columns="basin").groupby(level=0).sum().assign(basin="Whole basin")
budget = pd.concat([budget, total]).rename_axis("month").reset_index()
budget["month"] = budget.month.astype(str)
budget.to_csv(OUT / "colorado_storage_budget_monthly_km3.csv", index=False)

assert budget.groupby("basin").month.nunique().nunique() == 1, "both basins must share one calendar"
print(f"{budget.month.nunique()} months, {budget.month.min()} to {budget.month.max()}; missing values: {int(budget.isna().sum().sum())}")
display(Markdown("**Table 2. Monthly storage anomalies (km³, relative to 2004 to 2009): summary for the whole basin**"))
display(budget[budget.basin == "Whole basin"].describe().round(1))
""")

md(r"""
**Step 6: Aqueduct scores.** Two scoring rules follow Aqueduct's labels. Sub-basins labelled "Arid and Low Water Use" have no ratio-based score; we score them 5 because a dry basin should not read as unstressed (the conservative choice; the alternative of dropping them is tested in Section 3.4). "No Data" becomes NaN. We then intersect the polygons with each basin in the equal-area projection to get the share of basin area in each class.
""")

code(r"""
aq["bws"] = aq.bws_score.where(aq.bws_score >= 0)
aq.loc[aq.bws_label.str.contains("Arid", na=False), "bws"] = 5.0
aq.loc[aq.bws_label.eq("No Data"), "bws"] = np.nan

ORDER = ["Low (<10%)", "Low - Medium (10-20%)", "Medium - High (20-40%)", "High (40-80%)",
         "Extremely High (>80%)", "Arid and Low Water Use"]
ov = gpd.overlay(aq.to_crs(EA), basins[["basin", "geometry"]].to_crs(EA), how="intersection")
ov["area_km2"] = ov.area / 1e6
share = (ov.pivot_table(index="bws_label", columns="basin", values="area_km2", aggfunc="sum")
           .reindex(ORDER).fillna(0).div(ov.groupby("basin").area_km2.sum()) * 100)[["Upper", "Lower"]]
mean_bws = ov.dropna(subset=["bws"]).groupby("basin").apply(lambda d: np.average(d.bws, weights=d.area_km2), include_groups=False)
share.loc["Area-weighted mean score (0 to 5)"] = mean_bws[["Upper", "Lower"]].values
gtd_share = (ov.pivot_table(index="gtd_label", columns="basin", values="area_km2", aggfunc="sum").fillna(0)
               .div(ov.groupby("basin").area_km2.sum()) * 100)[["Upper", "Lower"]]
display(Markdown("**Table 3. Share of basin area in each Aqueduct baseline water stress class (%)**"))
display(share.round(1))
display(Markdown("**Table 4. Share of basin area in each Aqueduct groundwater table decline class (%)**"))
display(gtd_share.round(1))
""")

md(r"""
### 2.5 Statistical methods

* **Trend with seasonality removed.** For each storage series we fit ordinary least squares with an intercept, a linear term in years, and annual plus semiannual sine/cosine terms, so the snowmelt cycle does not leak into the trend. Monthly residuals are autocorrelated, so 95% confidence intervals use Newey-West (HAC) standard errors with 12 lags. Missing months, including the 2017 to 2018 gap, are simply absent; OLS does not need a regular grid.
* **Replication check.** We repeat the fit over Castle et al.'s (2014) window (Dec 2004 to Nov 2013) to compare with their published groundwater rate.
* **Score versus storage.** For each GRACE mascon in the western window we take the mean Aqueduct score of the 0.5° cells it covers and its TWS trend, and test the association with a Spearman rank correlation (both variables are bounded or skewed). Neighboring mascons are not independent, so the p-value is optimistic and we read the correlation as descriptive.
* **Bonus model.** A gap-fill regression for the 2017 to 2018 GRACE gap is described with the results (Section 3.6).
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

B = budget.assign(month=pd.PeriodIndex(budget.month, freq="M")).set_index("month")
""")

# ----------------------------------------------------------------------------------------------
md(r"""
## 3. Results

### 3.1 Where storage is being lost, and what the score says there
""")

code(r"""
# Mascon-scale TWS trend for every mascon in the window (one representative cell per mascon).
mid = grace.mascon_ID.values.astype(int)
lon_w = grace.lon.values - 360
rows = []
for m in np.unique(mid):
    i, j = np.argwhere(mid == m)[0]
    s = pd.Series(grace.lwe_thickness.values[:, i, j], index=months)
    rows.append({"mascon": m, **harmonic_trend(s[~s.index.duplicated()]).to_dict()})
mtrend = pd.DataFrame(rows).set_index("mascon")
cells = pd.DataFrame({"lat": np.repeat(grace.lat.values, len(lon_w)), "lon": np.tile(lon_w, grace.sizes["lat"]),
                      "mascon": mid.ravel()}).join(mtrend[["trend"]], on="mascon")

cities = pd.DataFrame({
    "city": ["Las Vegas", "Phoenix", "Los Angeles", "San Diego", "Denver", "Colorado Springs"],
    "lon": [-115.14, -112.07, -118.24, -117.16, -104.99, -104.82], "lat": [36.17, 33.45, 34.05, 32.72, 39.74, 38.83]})
cities = gpd.GeoDataFrame(cities, geometry=gpd.points_from_xy(cities.lon, cities.lat), crs=4326)

# Diverging map: red = loss, gray midpoint, blue = gain (blue<->red pair with neutral center).
div = mcolors.LinearSegmentedColormap.from_list("loss_gain", ["#b51f2e", "#ec4647", "#efefef", "#338ced", "#1757ac"])
lim = np.nanpercentile(np.abs(cells.trend), 98)

def basemap(ax):
    states.boundary.plot(ax=ax, color="#9c9c9c", lw=0.5)
    basins.boundary.plot(ax=ax, color=INK, lw=1.4)
    ax.scatter(cities.lon, cities.lat, s=36, facecolor="white", edgecolor=INK, lw=1.2, zorder=5)
    for _, c in cities.iterrows():
        ax.annotate(c.city, (c.lon, c.lat), xytext=(4, 3), textcoords="offset points", fontsize=8, color=INK, zorder=6)
    ax.text(-110.0, 40.6, "Upper\nBasin", fontsize=9, color=INK, ha="center", weight="bold")
    ax.text(-112.6, 34.6, "Lower\nBasin", fontsize=9, color=INK, ha="center", weight="bold")
    ax.set(xlim=(-125, -102), ylim=(30, 46), xlabel="Longitude (°)", ylabel="Latitude (°)", aspect=1.2)
    ax.grid(False)

fig, ax = plt.subplots(figsize=(10, 6.2))
sc = ax.scatter(cells.lon, cells.lat, c=cells.trend, cmap=div, vmin=-lim, vmax=lim, s=34, marker="s", lw=0)
basemap(ax)
plt.colorbar(sc, ax=ax, shrink=0.75, label="TWS trend, Apr 2002 to Sep 2026 (cm yr⁻¹)")
ax.set_title("Figure 1. GRACE/GRACE-FO storage trend by mascon, with the Colorado River Basin (HUC 14, 15) "
             "and the metro areas that draw on it")
plt.tight_layout(); plt.savefig(FIG / "fig1_grace_trend_map.png", dpi=200, bbox_inches="tight"); plt.show()
""")

code(r"""
# Ordinal stress classes on one blue ramp (light = low, dark = extremely high); arid shown separately in gray.
ramp = {"Low (<10%)": "#cce3fd", "Low - Medium (10-20%)": "#84b9f3", "Medium - High (20-40%)": "#338ced",
        "High (40-80%)": "#1b64be", "Extremely High (>80%)": "#0e3d7e", "Arid and Low Water Use": "#c2c2c2",
        "No Data": "#ffffff"}
fig, ax = plt.subplots(figsize=(10, 6.2))
aq.plot(ax=ax, color=aq.bws_label.map(ramp), lw=0)
basemap(ax)
handles = [plt.Rectangle((0, 0), 1, 1, color=ramp[k]) for k in ORDER]
ax.legend(handles, ORDER, loc="lower left", fontsize=8, title="Baseline water stress", title_fontsize=8)
ax.set_title("Figure 2. WRI Aqueduct 4.0 baseline water stress (1979 to 2019 average), same extent as Figure 1")
plt.tight_layout(); plt.savefig(FIG / "fig2_aqueduct_bws_map.png", dpi=200, bbox_inches="tight"); plt.show()
""")

md(r"""
Figures 1 and 2 disagree most in the **Upper Basin**. About 93% of its area scores Low to Medium-High stress (Table 3), yet it is the headwater that supplies most of the river's flow and all of the Front Range transfers, and its storage is falling (Section 3.3). The Lower Basin scores High, Extremely High or Arid over about 72% of its area and loses storage across nearly every mascon. The steepest losses in the window (below about −1 cm yr⁻¹) lie just outside the basin, over the Rio Grande and southern High Plains to the east and California's Central Valley to the west, so a high score is not a reliable guide to where storage is falling fastest either.
""")

md(r"""
### 3.2 What the score reports for the cities that import Colorado River water
""")

code(r"""
cj = gpd.sjoin(cities, aq[["bws_label", "bws", "geometry"]], how="left", predicate="within").drop(columns="index_right")
cj = gpd.sjoin(cj, basins[["basin", "geometry"]], how="left", predicate="within").drop(columns="index_right")
cj["inside basin?"] = cj.basin.fillna("outside")

# Colorado River share of municipal supply, from each utility (see References).
cj["Colorado River share of supply"] = cj.city.map({
    "Las Vegas": "~90% (SNWA)", "Phoenix": "~40% (City of Phoenix, via CAP)",
    "Los Angeles": "~20 to 25% (MWD region)", "San Diego": "~20 to 25% (MWD region)",
    "Denver": "~50% (Denver Water)", "Colorado Springs": "60 to 70%"})
cj["main Colorado River source"] = cj.city.map({
    "Las Vegas": "Lake Mead (Lower)", "Phoenix": "Lake Havasu (Lower)", "Los Angeles": "Lake Havasu (Lower)",
    "San Diego": "Lake Havasu (Lower)", "Denver": "West Slope headwaters (Upper)", "Colorado Springs": "West Slope headwaters (Upper)"})
tab5 = cj[["city", "inside basin?", "bws_label", "bws", "Colorado River share of supply", "main Colorado River source"]]
display(Markdown("**Table 5. Aqueduct baseline water stress at each city versus where its imported water comes from**"))
display(tab5.rename(columns={"bws_label": "Aqueduct class at the city", "bws": "score"}).set_index("city").round(2))
""")

md(r"""
Table 5 shows the mismatch directly. **Las Vegas scores "Low"** even though about 90% of its supply comes from Lake Mead. Aqueduct counts the Colorado's mainstem flow, which passes through the Las Vegas sub-basin, as locally available supply. The other five cities score "Extremely High", which is correct as a warning but carries no information about which source is failing. Denver's and Colorado Springs' scores describe the South Platte and Arkansas basins, not the Upper Colorado headwaters that supply half or more of their water and that score Low to Medium (Table 3).
""")

md(r"""
### 3.3 The storage budget, 2002 to 2026
""")

code(r"""
fig, axes = plt.subplots(1, 2, figsize=(12, 4.6), sharey=True)
labels = {"TWS": "Total storage (GRACE)", "GW": "Groundwater (residual)", "SM": "Soil moisture (GLDAS)",
          "RES": "Reservoirs (RISE)", "SWE": "Snow + canopy (GLDAS)"}
for ax, b in zip(axes, ["Upper", "Lower"]):
    d = B[B.basin == b]
    t = d.index.to_timestamp()
    for comp in ["SWE", "SM", "RES", "GW", "TWS"]:
        # Regular monthly calendar (missing months = NaN), then a centred 12-month mean that needs 6 real months,
        # so the seasonal cycle drops out and the line breaks across the 2017-2018 GRACE outage instead of bridging it.
        s = d[comp].reindex(pd.period_range(d.index.min(), d.index.max(), freq="M"))
        s = s.rolling(12, center=True, min_periods=6).mean()
        ax.plot(s.index.to_timestamp(), s.values, color=C[comp], lw=2.2 if comp == "TWS" else 1.6, label=labels[comp])
    ax.axhline(0, color="#c2c2c2", lw=0.8)
    ax.set_title(f"{b} Basin ({basins.set_index('basin').areasqkm[b]:,.0f} km²)")
    ax.set_ylabel("Anomaly vs 2004 to 2009 (km³)")
axes[1].legend(loc="lower left", fontsize=8)
fig.suptitle("Figure 3. Storage anomalies by component, 12-month centred means; the break is the 2017 to 2018 GRACE gap", x=0.01, ha="left", fontsize=11)
plt.tight_layout(); plt.savefig(FIG / "fig3_storage_budget.png", dpi=200, bbox_inches="tight"); plt.show()
""")

code(r"""
rows = []
for b in ["Upper", "Lower", "Whole basin"]:
    d = B[B.basin == b]
    for comp in ["TWS", "GW", "SM", "RES", "SWE"]:
        rows.append({"basin": b, "component": labels[comp], **harmonic_trend(d[comp]).to_dict()})
trends = pd.DataFrame(rows)
trends["significant (95%)"] = trends.p < 0.05
area = basins.set_index("basin").areasqkm.to_dict(); area["Whole basin"] = sum(area.values())
trends["cm yr⁻¹ over basin"] = trends.trend / trends.basin.map(area) * 1e5
display(Markdown("**Table 6. Storage trends, Apr 2002 to Aug 2026 (km³ yr⁻¹, ± 95% HAC confidence interval)**"))
display(trends.set_index(["basin", "component"])[["trend", "ci95", "cm yr⁻¹ over basin", "p", "significant (95%)", "n"]].round(3))

wb = trends[trends.basin == "Whole basin"].set_index("component").trend
span = (pd.Period("2026-08", "M") - pd.Period("2002-04", "M")).n / 12
print(f"Whole basin, change implied by the linear trends over {span:.1f} yr: TWS {wb[labels['TWS']] * span:.0f} km³, "
      f"groundwater {wb[labels['GW']] * span:.0f} km³, reservoirs {wb[labels['RES']] * span:.0f} km³")
print(f"Lake Mead + Lake Powell lost {(res_monthly[['mead','powell']].sum(axis=1).loc['2002-04'] - res_monthly[['mead','powell']].sum(axis=1).loc['2026-08']) * KM3_PER_AF:.1f} km³ between Apr 2002 and Aug 2026")
""")

code(r"""
# Dot-and-whisker view of Table 6 (one axis, km^3/yr).
fig, ax = plt.subplots(figsize=(10, 3.8))
comps = ["TWS", "GW", "SM", "RES", "SWE"]
for k, b in enumerate(["Upper", "Lower"]):
    d = trends[trends.basin == b].set_index("component")
    y = np.arange(len(comps)) + (0.18 if k == 0 else -0.18)
    for yy, comp in zip(y, comps):
        r = d.loc[labels[comp]]
        ax.errorbar(r.trend, yy, xerr=r.ci95, fmt="o" if b == "Upper" else "s", color=C[comp],
                    mfc="white" if b == "Upper" else C[comp], ms=8, capsize=0, lw=1.6)
ax.axvline(0, color="#c2c2c2", lw=1)
ax.set_yticks(np.arange(len(comps)), [labels[c] for c in comps])
ax.set_xlabel("Trend (km³ yr⁻¹), 95% CI")
ax.plot([], [], "o", color=INK2, mfc="white", label="Upper Basin"); ax.plot([], [], "s", color=INK2, label="Lower Basin")
ax.legend(loc="upper left", fontsize=8)
ax.set_title("Figure 4. Storage trends by component and basin (open = Upper, filled = Lower)")
plt.tight_layout(); plt.savefig(FIG / "fig4_trends.png", dpi=200, bbox_inches="tight"); plt.show()
""")

md(r"""
**Replication check against Castle et al. (2014).** Over Dec 2004 to Nov 2013 they reported 64.8 km³ of total freshwater loss, of which 50.1 km³ was groundwater (−5.6 ± 0.4 km³ yr⁻¹), using the mean of several land-surface models. The same window with our inputs:
""")

code(r"""
d = B[B.basin == "Whole basin"]
rep = pd.DataFrame({labels[c]: harmonic_trend(d[c], "2004-12", "2013-11") for c in ["TWS", "GW", "SM", "RES"]}).T
display(Markdown("**Table 7. Whole-basin trends over the Castle et al. (2014) window, Dec 2004 to Nov 2013 (km³ yr⁻¹)**"))
display(rep[["trend", "ci95", "p", "n"]].round(2))

# How much of the GW answer depends on the soil-moisture model? TWS minus reservoirs and snow is groundwater + soil moisture.
gw_plus_sm = d.TWS - d.RES - d.SWE
print("Groundwater + soil moisture (no land-surface model needed for soil):")
for start, end in [("2002-04", "2026-08"), ("2004-12", "2013-11")]:
    r = harmonic_trend(gw_plus_sm, start, end)
    print(f"  {start} to {end}: {r.trend:+.2f} ± {r.ci95:.2f} km³/yr")
""")

md(r"""
### 3.4 Do higher scores mean faster loss?
""")

code(r"""
# Mean Aqueduct score of the 0.5-deg cells in each mascon (cell centres joined to polygons).
pts = gpd.GeoDataFrame(cells, geometry=gpd.points_from_xy(cells.lon, cells.lat), crs=4326)
pj = gpd.sjoin(pts, aq[["bws", "bws_label", "geometry"]], how="inner", predicate="within")
ms = (pj.groupby("mascon").agg(bws=("bws", "mean"), arid_share=("bws_label", lambda s: s.str.contains("Arid").mean()),
                                n_cells=("bws", "size"))
        .join(mtrend[["trend", "p"]]))
ms = ms[ms.n_cells >= 18]                      # keep mascons that are at least half land in the window
# Label a mascon by basin only when more than half of its 0.5-deg cells fall inside that basin.
cell_basin = gpd.sjoin(pts, basins[["basin", "geometry"]], how="left", predicate="within")
frac = pd.crosstab(cell_basin.mascon, cell_basin.basin.fillna("outside"), normalize="index")
ms["basin"] = frac.reindex(ms.index).apply(lambda r: r.idxmax() if r.max() > 0.5 else "outside", axis=1)

rho, p = stats.spearmanr(ms.bws, ms.trend)
no_arid = ms[ms.arid_share < 0.5]
rho2, p2 = stats.spearmanr(no_arid.bws, no_arid.trend)
print(f"Spearman, all {len(ms)} land mascons: rho = {rho:.2f}, p = {p:.3f}")
print(f"Spearman, excluding mostly-arid mascons (n = {len(no_arid)}): rho = {rho2:.2f}, p = {p2:.3f}")
print(f"Mascon TWS trends: median {ms.trend.median():.2f} cm/yr; {int((ms.p < 0.05).sum())} of {len(ms)} significant; "
      f"{int(((ms.p < 0.05) & (ms.trend < 0)).sum())} significantly declining")

fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 4.2), gridspec_kw={"width_ratios": [1.5, 1]})
mk = {"Upper": ("o", "#257de0"), "Lower": ("s", "#f47230"), "outside": ("^", "#9c9c9c")}
for b, (m_, col) in mk.items():
    d = ms[ms.basin == b]
    a1.scatter(d.bws, d.trend, marker=m_, s=46, color=col, edgecolor="white", lw=1, label=f"{b} ({len(d)})")
a1.axhline(0, color="#c2c2c2", lw=0.8)
a1.set(xlabel="Mean Aqueduct baseline water stress score of the mascon (0 to 5)", ylabel="TWS trend (cm yr⁻¹)")
a1.legend(title="Mascon mostly in", fontsize=8, title_fontsize=8, loc="lower left")
a1.set_title(f"Figure 5a. Score versus observed trend (Spearman ρ = {rho:.2f})")
a2.hist(ms.trend, bins=np.arange(-2, 0.81, 0.2), color="#84b9f3", edgecolor="white")
a2.axvline(0, color="#c2c2c2", lw=0.8)
a2.set(xlabel="TWS trend (cm yr⁻¹)", ylabel="Mascons")
a2.set_title("Figure 5b. Distribution of mascon trends")
plt.tight_layout(); plt.savefig(FIG / "fig5_score_vs_trend.png", dpi=200, bbox_inches="tight"); plt.show()
""")

md(r"""
### 3.5 Summary of the comparison
""")

code(r"""
t6 = trends.set_index(["basin", "component"]).trend
summary = pd.DataFrame({
    "Area-weighted Aqueduct score (0 to 5)": mean_bws[["Upper", "Lower"]].round(2),
    "Area scored High or above (%)": (share.loc[["High (40-80%)", "Extremely High (>80%)", "Arid and Low Water Use"]].sum()).round(0),
    "TWS trend (km³ yr⁻¹)": [t6[(b, labels["TWS"])] for b in ["Upper", "Lower"]],
    "Groundwater trend (km³ yr⁻¹)": [t6[(b, labels["GW"])] for b in ["Upper", "Lower"]],
    "Reservoir trend (km³ yr⁻¹)": [t6[(b, labels["RES"])] for b in ["Upper", "Lower"]],
}, index=["Upper", "Lower"]).round(2)
display(Markdown("**Table 8. What the score says versus what storage did, by basin**"))
display(summary)
""")

md(r"""
### 3.6 Bonus: filling the 2017 to 2018 GRACE gap with a simple model

GRACE ended in June 2017 and GRACE-FO began delivering in June 2018. Reservoir and GLDAS series run straight through the gap, so a regression from those components to whole-basin TWS can estimate the missing months. We compare an ordinary linear regression with a random forest, using **leave-one-year-out cross-validation** (each calendar year is held out in turn) so that the score reflects predicting an unseen stretch of time rather than interpolating between neighboring months.

Features: soil moisture, snow + canopy and reservoir anomalies, annual sine/cosine of the month, and decimal year (a proxy for the slow groundwater trend that the components do not carry).
""")

code(r"""
# Features for every month where the predictors exist (including gap months); target only where GRACE exists.
feat = pd.DataFrame({"SM": anomaly(sm_km3.sum(axis=1)), "SWE": anomaly(swe_km3.sum(axis=1)),
                     "RES": anomaly(res_km3.sum(axis=1))}).dropna()
feat = feat[feat.index >= pd.Period("2002-04", "M")]
yr = (feat.index.to_timestamp() - pd.Timestamp("2002-01-01")).days.values / 365.25
feat["sin"], feat["cos"], feat["year"] = np.sin(2*np.pi*yr), np.cos(2*np.pi*yr), yr
y = B[B.basin == "Whole basin"].TWS
Xtr, ytr = feat.loc[y.index], y.values
groups = Xtr.index.year

models = {"Linear regression": LinearRegression(),
          "Random forest": RandomForestRegressor(n_estimators=400, min_samples_leaf=3, random_state=RNG)}
cv = GroupKFold(n_splits=groups.nunique())
scores, preds = {}, {}
for name, mdl in models.items():
    p_cv = cross_val_predict(mdl, Xtr, ytr, groups=groups, cv=cv)
    scores[name] = {"MAE (km³)": mean_absolute_error(ytr, p_cv), "R²": r2_score(ytr, p_cv)}
    preds[name] = mdl.fit(Xtr, ytr).predict(feat)
display(Markdown("**Table 9. Leave-one-year-out cross-validated skill for whole-basin TWS**"))
display(pd.DataFrame(scores).T.round(2))

gap = feat.index[(feat.index >= pd.Period("2017-07", "M")) & (feat.index <= pd.Period("2018-05", "M"))]
best = min(scores, key=lambda k: scores[k]["MAE (km³)"])
fill = pd.Series(preds[best], index=feat.index).loc[gap]
print(f"Best model: {best}. Gap estimate, Jul 2017 to May 2018: mean {fill.mean():.1f} km³ "
      f"(range {fill.min():.1f} to {fill.max():.1f}) relative to 2004-2009")

fig, ax = plt.subplots(figsize=(10, 3.6))
yy = y.reindex(pd.period_range(y.index.min(), y.index.max(), freq="M"))
ax.plot(yy.index.to_timestamp(), yy.values, color=INK, lw=1.6, label="GRACE/GRACE-FO (observed)")
win = feat.loc["2015-01":"2020-12"].index
ax.plot(win.to_timestamp(), pd.Series(preds[best], index=feat.index).loc[win], color="#257de0", lw=1.2, ls="--",
        label=f"{best} (fit)")
ax.plot(gap.to_timestamp(), fill.values, color="#257de0", lw=2.2, label="Gap estimate")
ax.set(xlim=(pd.Timestamp("2015-01-01"), pd.Timestamp("2021-01-01")), ylabel="Whole-basin TWS anomaly (km³)")
ax.legend(fontsize=8, loc="lower left")
ax.set_title("Figure 6. Filling the GRACE to GRACE-FO gap from reservoir and land-surface storage")
plt.tight_layout(); plt.savefig(FIG / "fig6_gap_fill.png", dpi=200, bbox_inches="tight"); plt.show()
""")

md(r"""
The linear regression beats the random forest in cross-validation (Table 9). That is expected: the components add up to TWS almost linearly (mass balance), and a tree ensemble cannot extrapolate the slow downward trend into a held-out year. The gap estimate (about −25 km³ on average for Jul 2017 to May 2018) is useful for plotting a continuous record. We do not use it in the trend fits, and it cannot fill the groundwater residual, because the residual is TWS minus the same predictors.
""")

# ----------------------------------------------------------------------------------------------
md(r"""
## 4. Discussion

### 4.1 Does the basin-level score capture the shared source?

**No, and the failure is structural rather than a matter of calibration.** Aqueduct scores demand against supply inside a HydroBASINS level-6 sub-basin and does not model inter-basin transfers. Three results follow from that design in the Colorado system.

1. **The source region looks safe.** The Upper Basin scores Low to Medium-High over 93% of its area. Its local demand is small compared with its runoff, and the score measures nothing else. The score has no term for the Lower Basin, Front Range and Southern California demand that this runoff is committed to under the Compact. Yet Upper Basin storage fell by 0.56 km³ yr⁻¹ over 24 years, through reservoirs (−0.31) and soil moisture (−0.43).
2. **A mainstem city can look unstressed.** Las Vegas scores "Low" because the Colorado's mainstem flow passes through its sub-basin and counts as available supply. Lake Mead and Lake Powell together lost about 29 km³ between April 2002 and August 2026.
3. **Importing cities are scored on the wrong basin.** Denver and Colorado Springs are scored on the South Platte and Arkansas, Los Angeles and San Diego on coastal basins. All of these score "Extremely High", which is a fair warning, but the score is identical whether the imported half of the supply is secure or not.

### 4.2 How do observed storage declines compare with the scores?

At the scale of the two basins, the ranking agrees: the Lower Basin scores higher and loses storage almost four times faster (2.1 versus 0.56 km³ yr⁻¹). Across the western U.S. as a whole, the relationship is weak (ρ = −0.34 over 34 mascons, and not significant once mostly-arid mascons are dropped). Several of the steepest losses lie outside the basin. A long-run demand-to-supply ratio and an observed storage trend measure different things, and a screen that uses only the first will miss places like the Upper Basin, where storage is falling under a low score.

### 4.3 Why a geologist should care

* **Most of the Lower Basin's loss is groundwater, the part with the longest recovery time.** The residual attributes about 1.3 of the Lower Basin's 2.1 km³ yr⁻¹ to groundwater, mostly from the alluvial basin-fill aquifers of the Basin and Range. Those aquifers recharge over centuries to millennia. Reservoirs can refill in a few wet years (2011 and 2023 show this in Figure 3), but the groundwater residual does not.
* **Aqueduct's own groundwater indicator understates this.** Its groundwater table decline layer marks 24% of the Lower Basin as having no significant trend and only 14% as declining at 2 to 4 cm yr⁻¹ (Table 4). Like the stress score, it describes the baseline period and cannot show the 2020 to 2022 drought years, when the GRACE groundwater residual fell to its lowest values (Figure 3).
* **Groundwater mining is a geotechnical problem as well as a supply problem.** Pumped basin-fill aquifers compact, and central Arizona already has land subsidence and earth fissures. A data center that sits on a declining aquifer has a foundation risk as well as a supply risk.
* **Siting should follow the water, not the parcel.** For water-intensive facilities, a geologically informed screen would weight each supply source by its share, use the source basin's observed storage trend from GRACE alongside the long-run score, and treat groundwater-dominated losses as the most persistent.

### 4.4 Limitations and what peer review should test

* **Single land-surface model.** The groundwater residual depends on GLDAS-2.1 Noah soil moisture. Over the Castle et al. (2014) window, our residual rises (+2.5 km³ yr⁻¹) where theirs falls (−5.6 km³ yr⁻¹), because Noah's soil column dries by about 5 km³ yr⁻¹ over that window. Groundwater plus soil moisture, which needs no land-surface model, is −2.5 ± 2.1 km³ yr⁻¹ in that window and −1.9 ± 0.9 km³ yr⁻¹ over the full record. An ensemble of land-surface models (Noah, CLSM, VIC), as Castle et al. used, is the most important improvement to make.
* **GRACE resolution.** The 3° mascons (about 100,000 km²) leak signal across the basin boundary, and the CRI filter and land-scaling factors are not applied. The California and Rio Grande losses next to the basin are the most likely source of leakage.
* **Reservoir coverage.** Nine reservoirs hold most of the system's surface storage. Smaller reservoirs and water in canals and river channels stay inside the groundwater residual.
* **Aqueduct choices.** Scoring arid sub-basins as 5 is a judgment call; dropping the mostly-arid mascons weakens the correlation further. The score is a 1979 to 2019 average and cannot reflect the 2020 to 2026 decline.
* **Spatial dependence.** Neighboring mascons are correlated, so the p-values in Section 3.4 are optimistic.
""")

md(r"""
## 5. Conclusions

* **Basin-level stress scores do not see the shared source.** In the Colorado system, the headwater basin that supplies the river scores low stress while losing storage. The largest mainstem city scores "Low", and importing cities are scored on basins other than the one their imported water comes from.
* **Observed storage tells a clearer story.** Over 2002 to 2026, the basin lost about 65 km³ (2.7 km³ yr⁻¹), with the Lower Basin's loss dominated by groundwater. The groundwater share depends on the soil-moisture model, so it needs an ensemble check.
* **For siting water-intensive infrastructure such as AI data centers,** the source basin's GRACE storage trend and the share of supply from that source should sit next to the local Aqueduct score. Where losses are groundwater-driven, the risk is the longest-lived and also carries subsidence risk.
""")

md(r"""
## References

* Castle, S. L., Thomas, B. F., Reager, J. T., Rodell, M., Swenson, S. C., & Famiglietti, J. S. (2014). Groundwater depletion during drought threatens future water security of the Colorado River Basin. *Geophysical Research Letters*, 41(16), 5904 to 5911. https://doi.org/10.1002/2014GL061055
* Kuzma, S., Bierkens, M. F. P., Lakshman, S., Luo, T., Saccoccia, L., Sutanudjaja, E. H., & Van Beek, R. (2023). *Aqueduct 4.0: Updated decision-relevant global water risk indicators*. World Resources Institute. https://doi.org/10.46830/writn.23.00061
* Watkins, M. M., Wiese, D. N., Yuan, D.-N., Boening, C., & Landerer, F. W. (2015). Improved methods for observing Earth's time variable mass distribution with GRACE using spherical cap mascons. *JGR Solid Earth*, 120, 2648 to 2671. Data: JPL GRACE/GRACE-FO Mascon RL06.3Mv04, PO.DAAC.
* Beaudoing, H., & Rodell, M. (2020). *GLDAS Noah Land Surface Model L4 monthly 0.25 × 0.25 degree, Version 2.1*. NASA GES DISC. https://doi.org/10.5067/SXAVCZFAQLNO
* U.S. Geological Survey. Watershed Boundary Dataset, HU2 regions 14 and 15. The National Map.
* U.S. Bureau of Reclamation. Reclamation Information Sharing Environment (RISE), daily reservoir storage items 6124, 509, 337, 613, 76, 347, 592, 6134, 6129. https://data.usbr.gov
* Southern Nevada Water Authority. Where your water comes from. https://www.snwa.com/water-resources/where-water-comes-from/
* City of Phoenix Water Services. Phoenix's drinking water supply. https://www.phoenix.gov/administration/departments/waterservices/supply-conservation/supply-availability.html
* Metropolitan Water District of Southern California. Securing our imported supplies. https://mwdh2o.com/securing-our-imported-supplies
* Denver Water. Where Denver's water comes from. https://www.denverwater.org
* Hager, A. (2021, July 19). Massive plumbing system moves water across Colorado's mountains. KUNC/KPBS (Colorado Springs share of transmountain water).
""")

nb = nbf.v4.new_notebook()
nb["cells"] = cells
nb["metadata"] = {"kernelspec": {"name": "python3", "display_name": "Python 3"},
                  "language_info": {"name": "python"},
                  "colab": {"provenance": []}}
nbf.write(nb, "GEOL557A_Final_ColoradoRiver_WaterStress.ipynb")
print(len(cells), "cells written")
