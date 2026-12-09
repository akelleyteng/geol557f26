"""Prototype of the v3 storytelling figures (new ones only). Folded into make_notebook.py once approved."""
from pathlib import Path
import numpy as np, pandas as pd, geopandas as gpd
import matplotlib, matplotlib.ticker
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Patch
from matplotlib.lines import Line2D
from scipy.stats import mannwhitneyu

ROOT = Path(__file__).resolve().parents[1]
DATA, FIG = ROOT / "data", ROOT / "figures" / "v3"
FIG.mkdir(parents=True, exist_ok=True)
KM3_PER_AF = 1233.48184 / 1e9
INK, INK2, GRID, MUTED = "#191919", "#666666", "#e7e7e7", "#c2c2c2"
plt.rcParams.update({"figure.dpi": 110, "axes.edgecolor": MUTED, "axes.labelcolor": INK2, "xtick.color": INK2,
                     "ytick.color": INK2, "axes.grid": True, "grid.color": GRID, "axes.spines.top": False,
                     "axes.spines.right": False, "font.size": 9, "axes.titlesize": 10, "axes.titleweight": "bold",
                     "axes.titlelocation": "left", "legend.frameon": False})

# ---------------------------------------------------------------- data
nf = pd.read_csv(DATA / "usbr_natural_flow_lees_ferry_wy_1906_2024.csv", comment="#").set_index("water_year")
nf["maf"] = nf.natural_flow_af / 1e6
cy = pd.read_csv(DATA / "usbr_natural_flow_cy_leesferry_imperial_1906_2020.csv", comment="#").set_index("calendar_year")
cul = pd.read_csv(DATA / "cul_annual_summary.csv").drop(columns="source_notes").set_index("year")
border = pd.read_csv(DATA / "border_flow_annual.csv")
other = border[border.station.str.startswith("Other water")].set_index("year").annual_af
pulse = border[border.station.str.contains("pulse flow")].set_index("year").annual_af.reindex(other.index).fillna(0)
mex = pd.read_csv(DATA / "mexico_deliveries_1971_2024.csv", comment="#").set_index("year")
basins = gpd.read_file(DATA / "wbd_huc2_14_15_colorado.geojson")
basins["basin"] = basins.huc2.astype(str).map({"14": "Upper", "15": "Lower"})
states = gpd.read_file(DATA / "states_west.geojson")
# The state polygons were dissolved from Aqueduct sub-basins and keep hairline slivers; a small close removes them.
states["geometry"] = states.to_crs(5070).buffer(2000).buffer(-2000).to_crs(4326)
aq = gpd.read_file(DATA / "aqueduct40_baseline_west.gpkg")
rise = pd.read_csv(DATA / "rise_colorado_reservoirs_storage_daily_2000_2026.csv", parse_dates=["date"])

ALLOC = 16.5
PERIODS = [(1906, 1929, "1906–1929 (Compact years)"), (1930, 1999, "1930–1999"), (2000, 2024, "2000–2024 (megadrought)")]

# ---------------------------------------------------------------- checks against the doc's numbers
for a, b, lab in PERIODS:
    s = nf.loc[a:b, "maf"]
    print(f"{a}-{b}: mean {s.mean():.1f} MAF, median ratio {(ALLOC / s).median():.2f}, below 16.5 in {(s < ALLOC).sum()} of {len(s)}")
print("MW 1930-99 vs 2000-24 p =", round(mannwhitneyu(nf.loc[1930:1999, "maf"], nf.loc[2000:2024, "maf"]).pvalue, 3))

yrs = range(2002, 2021)
uses = pd.DataFrame({
    "Upper Basin use": cul.upper_basin_total_kaf,
    "Lower Basin mainstem use": cul.lower_mainstem_use_kaf,
    "Deliveries to Mexico": cul.mexico_delivery_kaf,
    "Reservoir evaporation": cul.upper_reservoir_evap_kaf + cul.lower_reservoir_evap_kaf}).loc[yrs] / 1e3  # MAF
supply = cy.loc[yrs, "above_imperial_af"] / 1e6
deficit = uses.sum(axis=1) - supply
print(f"uses {uses.sum(axis=1).mean():.2f}, supply {supply.mean():.2f}, deficit {deficit.mean():.2f} MAF, "
      f"{(deficit > 0).sum()} deficit years")
share = (other + pulse).loc[yrs] / (cy.loc[yrs, "above_imperial_af"])
print(f"channel share 2002-2020 mean {share.mean()*100:.2f}%, 2014 {share.loc[2014]*100:.2f}%")
print(f"other water 2002-11 mean {other.loc[2002:2011].mean():,.0f} af; 2015-24 mean {other.loc[2015:2024].mean():,.0f} af")

# reservoir storage on 1 Jan each year (nine reservoirs), change since 1 Jan 2002
daily = rise.pivot_table(index="date", columns="reservoir", values="storage_af").ffill()
jan1 = daily[(daily.index.month == 1) & (daily.index.day == 1)].sum(axis=1)
jan1.index = jan1.index.year
res_change = (jan1.loc[2003:2021].values - jan1.loc[2002]) * KM3_PER_AF          # end of each year 2002..2020
cum_def = (deficit * 1e6 * KM3_PER_AF).cumsum()
lng = pd.read_csv(DATA / "cul_annual_long.csv")
lng = lng[lng.source_file.str.contains("LC_1971-2024")]
nvut = sum(lng[lng.state_or_component == s].groupby("year").value_kaf.first() for s in ["Nevada tributaries", "Utah tributaries"]).loc[yrs] / 1e3
cum_def_hi = ((deficit + nvut) * 1e6 * KM3_PER_AF).cumsum()
print(f"cumulative deficit 2002-2020 {cum_def.iloc[-1]:.1f} km3; reservoir change {res_change[-1]:.1f} km3")

# ---------------------------------------------------------------- Figure 1: context map
reservoirs = pd.DataFrame({
    "name": ["Lake Powell", "Lake Mead", "Flaming Gorge", "Navajo", "Blue Mesa", "Fontenelle", "Morrow Point", "Lake Mohave", "Lake Havasu"],
    "lon": [-111.4844, -114.7374, -109.57304, -107.53047, -107.3355, -110.09665, -107.50955, -114.5694, -114.1385],
    "lat": [36.9375, 36.0163, 40.97789, 36.85932, 38.4527, 42.05781, 38.44437, 35.1979, 34.2964]})
points = pd.DataFrame({  # approximate locations
    "name": ["Lees Ferry", "Imperial Dam", "Morelos Dam"],
    "lon": [-111.588, -114.465, -114.729], "lat": [36.865, 32.883, 32.706]})
cities = pd.DataFrame({
    "city": ["Las Vegas", "Phoenix", "Los Angeles", "San Diego", "Denver", "Colorado Springs"],
    "lon": [-115.14, -112.07, -118.24, -117.16, -104.99, -104.82], "lat": [36.17, 33.45, 34.05, 32.72, 39.74, 38.83]})
# export routes: (from lon, lat) -> city, schematic
routes = [((-114.74, 36.02), "Las Vegas", 0.15), ((-114.14, 34.30), "Phoenix", -0.2), ((-114.14, 34.30), "Los Angeles", 0.15),
          ((-114.14, 34.30), "San Diego", 0.2), ((-106.2, 39.5), "Denver", -0.25), ((-106.3, 39.2), "Colorado Springs", 0.25)]
BASIN_FILL = {"Upper": "#cce3fd", "Lower": "#fde0cc"}

def frame(ax, xlim=(-120.5, -103.5), ylim=(30.6, 43.9)):
    states.boundary.plot(ax=ax, color="#9c9c9c", lw=0.5)
    ax.set(xlim=xlim, ylim=ylim, aspect=1.2)
    ax.set_xticks([]); ax.set_yticks([]); ax.set_xlabel(""); ax.set_ylabel(""); ax.grid(False)
    for s in ax.spines.values():
        s.set_visible(False)

fig, ax = plt.subplots(figsize=(8.5, 7.2))
basins.plot(ax=ax, color=basins.basin.map(BASIN_FILL), edgecolor=INK, lw=1.2)
frame(ax)
for (x0, y0), c, rad in routes:
    r = cities.set_index("city").loc[c]
    ax.add_patch(FancyArrowPatch((x0, y0), (r.lon, r.lat), connectionstyle=f"arc3,rad={rad}", arrowstyle="-|>",
                                 mutation_scale=11, color="#257de0", lw=1.4, zorder=4))
big = reservoirs.name.isin(["Lake Powell", "Lake Mead"])
ax.scatter(reservoirs.lon[~big], reservoirs.lat[~big], s=22, color="#00b894", edgecolor="white", lw=0.8, zorder=5)
ax.scatter(reservoirs.lon[big], reservoirs.lat[big], s=70, color="#00b894", edgecolor="white", lw=1, zorder=5)
for _, r in reservoirs[big].iterrows():
    ax.annotate(r["name"], (r.lon, r.lat), xytext=(7, 3) if r["name"] == "Lake Powell" else (8, -3),
                ha="left", textcoords="offset points", fontsize=8.5, color=INK, zorder=6)
ax.scatter(points.lon, points.lat, marker="^", s=55, color=INK, edgecolor="white", lw=0.8, zorder=6)
off = {"Lees Ferry": (-7, -12), "Imperial Dam": (8, 2), "Morelos Dam": (8, -9)}
for _, p in points.iterrows():
    ax.annotate(p["name"], (p.lon, p.lat), xytext=off[p["name"]], textcoords="offset points", fontsize=8.5, color=INK, zorder=6,
                ha="right" if off[p["name"]][0] < 0 else "left")
ax.scatter(cities.lon, cities.lat, s=40, facecolor="white", edgecolor=INK, lw=1.3, zorder=7)
coff = {"Las Vegas": (-7, 4), "Phoenix": (6, -9), "Los Angeles": (-6, 6), "San Diego": (-6, -11), "Denver": (6, 2),
        "Colorado Springs": (6, -3)}
for _, c in cities.iterrows():
    dx, dy = coff[c.city]
    ax.annotate(c.city, (c.lon, c.lat), xytext=(dx, dy), textcoords="offset points", fontsize=8.5, color=INK,
                ha="right" if dx < 0 else "left", zorder=8)
ax.annotate("Colorado River Delta", (-114.85, 31.9), xytext=(-117.6, 31.75), fontsize=8.5, color=INK2, style="italic", ha="center",
            arrowprops=dict(arrowstyle="-", color=INK2, lw=0.8))
ax.text(-109.4, 40.0, "Upper Basin\n7.5 MAF promised", fontsize=10, color=INK, ha="center", weight="bold")
ax.text(-111.9, 34.3, "Lower Basin\n7.5 MAF promised", fontsize=10, color=INK, ha="center", weight="bold")
ax.text(-117.6, 31.05, "Mexico: 1.5 MAF promised", fontsize=9, color=INK, ha="center", weight="bold")
leg = [Line2D([], [], marker="o", ls="", ms=8, color="#00b894", mec="white", label="Reservoir (nine tracked; Powell and Mead labeled)"),
       Line2D([], [], marker="^", ls="", ms=7, color=INK, mec="white", label="Natural-flow point or dam (approximate)"),
       Line2D([], [], marker="o", ls="", ms=7, mfc="white", mec=INK, label="City that imports Colorado River water"),
       Line2D([], [], color="#257de0", lw=1.6, label="Export to the city (schematic)")]
ax.legend(handles=leg, loc="upper left", fontsize=8)
ax.set_title("Figure 1. The Colorado River Basin, the 16.5 MAF it promises, and the cities outside it that depend on it")
plt.tight_layout(); plt.savefig(FIG / "fig1_context_map.png", dpi=200, bbox_inches="tight"); plt.close()

# ---------------------------------------------------------------- Figure 2: promise vs supply
fig, ax = plt.subplots(figsize=(10, 4.4))
for i, (a, b, lab) in enumerate(PERIODS):
    if i % 2 == 0:
        ax.axvspan(a - 0.5, b + 0.5, color="#f3f3f3", zorder=0, lw=0)
    m = nf.loc[a:b, "maf"].mean()
    ax.hlines(m, a - 0.5, b + 0.5, color=INK, lw=2, zorder=4)
    ax.text((a + b) / 2, 31.2, f"{lab}\nmean {m:.1f} MAF", ha="center", va="top", fontsize=8.5, color=INK2)
x, y = nf.index.values, nf.maf.values
ax.fill_between(x, y, ALLOC, where=y < ALLOC, interpolate=True, color="#ec4647", alpha=0.35, lw=0, zorder=2,
                label="Shortfall against the promise")
ax.plot(x, y, color="#257de0", lw=1.4, zorder=3, label="Natural flow at Lees Ferry (water year)")
ax.axhline(ALLOC, color="#ec4647", lw=1.6, ls="--", zorder=3)
ax.set(xlim=(1905, 2025), ylim=(0, 31.5), ylabel="Million acre-feet per year")
h, l = ax.get_legend_handles_labels()
h += [Line2D([], [], color="#ec4647", lw=1.6, ls="--"), Line2D([], [], color=INK, lw=2)]
l += ["16.5 MAF promised (Compact 15.0 + Mexico 1.5)", "Period mean"]
ax.legend(h, l, loc="lower left", fontsize=8, ncol=2)
ax.set_title("Figure 2. Natural flow at Lees Ferry against the 16.5 MAF promised, water years 1906 to 2024")
plt.tight_layout(); plt.savefig(FIG / "fig2_promise_vs_supply.png", dpi=200, bbox_inches="tight"); plt.close()

# ---------------------------------------------------------------- Figure 3: Aqueduct depletion and stress
ramp_bwd = {"Low (<5%)": "#cce3fd", "Low - Medium (5-25%)": "#84b9f3", "Medium - High (25-50%)": "#338ced",
            "High (50-75%)": "#1b64be", "Extremely High (>75%)": "#0e3d7e"}
ramp_bws = {"Low (<10%)": "#cce3fd", "Low - Medium (10-20%)": "#84b9f3", "Medium - High (20-40%)": "#338ced",
            "High (40-80%)": "#1b64be", "Extremely High (>80%)": "#0e3d7e"}
extra = {"Arid and Low Water Use": "#c2c2c2", "No Data": "#ffffff"}
box = basins.total_bounds
clip = aq.cx[box[0] - 1.5:box[2] + 1.5, box[1] - 1:box[3] + 1]
fig, axes = plt.subplots(1, 2, figsize=(11, 7.4))
for ax, col, rmp, title in [(axes[0], "bwd_label", ramp_bwd, "a. Baseline water depletion (share of supply consumed)"),
                            (axes[1], "bws_label", ramp_bws, "b. Baseline water stress (demand ÷ supply)")]:
    clip.plot(ax=ax, color=clip[col].map({**rmp, **extra}).fillna("#ffffff"), lw=0)
    basins.boundary.plot(ax=ax, color=INK, lw=1.4)
    frame(ax, xlim=(box[0] - 0.8, box[2] + 2.2), ylim=(box[1] - 0.4, box[3] + 0.4))
    ax.scatter(cities.lon, cities.lat, s=36, facecolor="white", edgecolor=INK, lw=1.2, zorder=5)
    for _, c in cities.iterrows():
        ax.annotate(c.city, (c.lon, c.lat), xytext=(4, 3), textcoords="offset points", fontsize=8, color=INK, zorder=6,
                    bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.75))
    ax.text(-109.6, 40.3, "Upper\nBasin", fontsize=9.5, color=INK, ha="center", weight="bold",
            bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="none", alpha=0.75))
    ax.text(-112.4, 34.9, "Lower\nBasin", fontsize=9.5, color=INK, ha="center", weight="bold",
            bbox=dict(boxstyle="round,pad=0.2", fc="white", ec="none", alpha=0.75))
    keys = list(rmp) + ["Arid and Low Water Use"]
    ax.legend([Patch(color={**rmp, **extra}[k]) for k in keys], keys, loc="upper center", bbox_to_anchor=(0.5, -0.01),
              ncol=2, fontsize=7.5)
    ax.set_title(title, fontsize=9.5)
fig.suptitle("Figure 3. Aqueduct 4.0 scores the Upper Basin, which supplies the river, as barely used (1979 to 2019 average)",
             x=0.01, ha="left", fontsize=10, weight="bold")
plt.tight_layout(); plt.savefig(FIG / "fig3_aqueduct_depletion_stress.png", dpi=200, bbox_inches="tight"); plt.close()

# ---------------------------------------------------------------- Figure 6: mainstem ledger
UCOL = {"Upper Basin use": "#6a4ce2", "Lower Basin mainstem use": "#ee7fac", "Deliveries to Mexico": "#008a17",
        "Reservoir evaporation": "#f2a600"}
u_km3 = uses * 1e6 * KM3_PER_AF
s_km3 = supply * 1e6 * KM3_PER_AF
fig, (a1, a2) = plt.subplots(1, 2, figsize=(12, 4.6), gridspec_kw={"width_ratios": [1.35, 1]})
bottom = np.zeros(len(u_km3))
for k in UCOL:
    a1.bar(u_km3.index, u_km3[k], bottom=bottom, width=0.78, color=UCOL[k], edgecolor="white", lw=0.8, label=k)
    bottom += u_km3[k].values
a1.plot(s_km3.index, s_km3.values, color=INK, lw=2, marker="o", ms=4.5, mfc="white", label="Natural supply above Imperial Dam", zorder=5)
a1.set(ylabel="km³ per year", xlim=(2001.3, 2020.7), ylim=(0, 27))
a1.set_xticks(range(2002, 2021, 2))
a1.legend(loc="upper center", bbox_to_anchor=(0.5, -0.08), fontsize=8, ncol=3)
a1.set_title("a. Use plus evaporation against natural supply")
a2.axhline(0, color=MUTED, lw=0.8)
a2.plot(cum_def.index, -cum_def.values, color=INK, lw=2, label="Water budget: cumulative supply minus use")
a2.plot(list(yrs), res_change, color="#00b894", lw=2, label="Nine reservoirs: observed storage change")
a2.fill_between(cum_def.index, -cum_def.values, -cum_def_hi.values, color=INK, alpha=0.12, lw=0,
                 label="Budget range if Nevada and Utah tributary use is added")
a2.text(2020.3, -cum_def.iloc[-1], f"−{cum_def.iloc[-1]:.0f} km³", va="center", fontsize=8.5, color=INK)
a2.text(2020.3, -cum_def_hi.iloc[-1] - 0.8, f"−{cum_def_hi.iloc[-1]:.0f} km³", va="center", fontsize=8.5, color=INK2)
a2.text(2020.3, res_change[-1] + 0.6, f"−{-res_change[-1]:.0f} km³", va="center", fontsize=8.5, color="#00806a")
a2.set(ylabel="km³ since 1 Jan 2002", xlim=(2001.5, 2021.8))
a2.set_xticks(range(2002, 2021, 3))
a2.legend(loc="upper center", bbox_to_anchor=(0.5, -0.08), fontsize=8, ncol=1)
a2.set_title("b. The cumulative deficit tracks the reservoir drawdown")
fig.suptitle("Figure 6. The mainstem shortfall, 2002 to 2020, and where it was paid from", x=0.01, ha="left",
             fontsize=10, weight="bold")
plt.tight_layout(); plt.savefig(FIG / "fig6_mainstem_ledger.png", dpi=200, bbox_inches="tight"); plt.close()

# ---------------------------------------------------------------- Figure 7: what reaches the delta
m = uses.mean()
chan = (other + pulse).loc[yrs].mean() / 1e6
steps = [("Natural supply\nabove Imperial", supply.mean()), ("Upper Basin\nuse", -m["Upper Basin use"]),
         ("Lower Basin\nmainstem use", -m["Lower Basin mainstem use"]), ("Reservoir\nevaporation", -m["Reservoir evaporation"]),
         ("Mexico: diverted\nat Morelos Dam", -(m["Deliveries to Mexico"] - chan)), ("Reaches the\nchannel", -chan)]
fig, (a1, a2) = plt.subplots(1, 2, figsize=(12, 4.6), gridspec_kw={"width_ratios": [1.25, 1]})
level = 0.0
cols = [INK2, UCOL["Upper Basin use"], UCOL["Lower Basin mainstem use"], UCOL["Reservoir evaporation"], UCOL["Deliveries to Mexico"], "#257de0"]
for i, ((lab, v), c) in enumerate(zip(steps, cols)):
    lo, hi = (0, v) if i == 0 else (level + v, level)
    a1.bar(i, hi - lo, bottom=lo, color=c, width=0.7, edgecolor="white", lw=0.8)
    a1.text(i, hi + 0.25, f"{abs(v):.2f}", ha="center", va="bottom", fontsize=8.5, color=INK)
    if i < len(steps) - 1:
        nxt = v if i == 0 else level + v
        a1.hlines(nxt, i + 0.35, i + 0.65, color=MUTED, lw=0.8)
    level = v if i == 0 else level + v
a1.bar(len(steps), level, color="#ec4647", width=0.7, edgecolor="white", lw=0.8)
a1.text(len(steps), level - 0.25, f"{level:.2f}".replace("-", "−"), ha="center", va="top", fontsize=8.5, color=INK)
a1.axhline(0, color=INK2, lw=0.9)
a1.set_xticks(range(len(steps) + 1), [s[0] for s in steps] + ["Left over\n(drawn from storage)"], fontsize=7.8)
a1.set(ylabel="Million acre-feet per year (2002–2020 mean)", ylim=(-2, 15.5))
a1.set_title("a. Where the natural supply goes")
a1.grid(axis="x", visible=False)
yy = list(range(1971, 2025))
ex = mex.excess_of_treaty_af.loc[yy] / 1e3
sur = (nf.loc[yy, "maf"] > ALLOC).values
a2.bar(np.array(yy)[sur], ex[sur], color="#257de0", width=0.8, edgecolor="white", lw=0.6,
       label=f"Natural flow above 16.5 MAF ({sur.sum()} years)")
a2.bar(np.array(yy)[~sur], ex[~sur], color=MUTED, width=0.8, edgecolor="white", lw=0.6,
       label=f"Other years ({(~sur).sum()})")
a2.scatter([2014], [pulse.loc[2014] / 1e3], marker="D", s=30, color="#00b894", edgecolor="white", zorder=5,
           label="2014 pulse flow (Minute 319)")
for lab, sel, col in [("median, surplus years", sur, "#1b64be"), ("median, other years", ~sur, INK2)]:
    mm = ex[sel].median()
    a2.axhline(mm, color=col, lw=1, ls="--")
    a2.text(2024.6, mm * 1.12, f"{lab}: {mm:,.0f}", fontsize=8, color=col, ha="right", va="bottom",
            bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.85), zorder=6)
a2.set_yscale("log")
a2.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f"{v:,.0f}"))
a2.set(ylabel="Thousand acre-feet per year (log scale)", xlim=(1970, 2025), ylim=(3, 4e4))
a2.set_xticks(range(1975, 2025, 10))
a2.legend(loc="upper right", fontsize=8, framealpha=0.9, frameon=True, edgecolor="none")
a2.set_title("b. Water passing Morelos Dam in excess of the treaty, 1971 to 2024")
fig.suptitle("Figure 7. The delta gets water in volume only when the river carries more than it was promised", x=0.01, ha="left",
             fontsize=10, weight="bold")
plt.tight_layout(); plt.savefig(FIG / "fig7_delta.png", dpi=200, bbox_inches="tight"); plt.close()
print("done")
