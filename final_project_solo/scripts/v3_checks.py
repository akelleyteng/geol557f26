"""Numbers behind the v3 research-critique fixes. Prints everything the doc cites."""
from pathlib import Path
import numpy as np, pandas as pd
from scipy.stats import mannwhitneyu, spearmanr, t as tdist

D = Path(__file__).resolve().parents[1] / "data"
KM3 = 1233.48184 / 1e9 * 1e6          # km3 per MAF
rng = np.random.default_rng(557)

nf = pd.read_csv(D / "usbr_natural_flow_lees_ferry_wy_1906_2024.csv", comment="#").set_index("water_year").natural_flow_af / 1e6
cy = pd.read_csv(D / "usbr_natural_flow_cy_leesferry_imperial_1906_2020.csv", comment="#").set_index("calendar_year") / 1e6
cul = pd.read_csv(D / "cul_annual_summary.csv").drop(columns="source_notes").set_index("year") / 1e3
long = pd.read_csv(D / "cul_annual_long.csv")
mex = pd.read_csv(D / "mexico_deliveries_1971_2024.csv", comment="#").set_index("year") / 1e6

print("== 1. Allocation ratio: Lees Ferry (WY) versus above Imperial (CY) ==")
for a, b in [(1906, 1929), (1930, 1999), (2000, 2020), (2000, 2024)]:
    lf = nf.loc[a:b]; ai = cy.above_imperial_af.loc[a:min(b, 2020)]
    print(f"{a}-{b}: LF mean {lf.mean():.1f} ratio {(16.5/lf).median():.2f} below {(lf<16.5).sum()}/{len(lf)} | "
          f"AI mean {ai.mean():.1f} ratio {(16.5/ai).median():.2f} below {(ai<16.5).sum()}/{len(ai)}")

print("\n== 1b. Block bootstrap for the drop in mean natural flow, 1930-99 vs 2000-24 ==")
x, y = nf.loc[1930:1999].values, nf.loc[2000:2024].values
obs = x.mean() - y.mean()
print(f"lag-1 autocorrelation 1906-2024: {nf.autocorr(1):.2f}; MW p = {mannwhitneyu(x, y).pvalue:.3f}")
def block(s, L=5):
    n = len(s); idx = np.concatenate([np.arange(i, i + L) % n for i in rng.integers(0, n, n // L + 1)])[:n]
    return s[idx]
xc, yc = x - x.mean(), y - y.mean()          # null: each period re-centred to a common mean, autocorrelation kept
null = np.array([block(xc).mean() - block(yc).mean() for _ in range(20000)])
boots = np.array([block(x).mean() - block(y).mean() for _ in range(20000)])
print(f"difference {obs:.2f} MAF; 95% block-bootstrap CI {np.percentile(boots, 2.5):.2f} to {np.percentile(boots, 97.5):.2f}; "
      f"one-sided p {(null >= obs).mean():.3f}; two-sided p {(np.abs(null) >= abs(obs)).mean():.3f}")

print("\n== 2. Mainstem budget, 2002-2020, with uncertainty and the tributary check ==")
yrs = list(range(2002, 2021))
uses = (cul.upper_basin_total_kaf + cul.upper_reservoir_evap_kaf + cul.lower_mainstem_use_kaf
        + cul.lower_reservoir_evap_kaf + cul.mexico_delivery_kaf).loc[yrs]
sup = cy.above_imperial_af.loc[yrs]
d = uses - sup
def trib(name):
    s = long[(long.state_or_component == name) & long.source_file.str.contains("LC_1971-2024")]
    return s.groupby("year").value_kaf.first().loc[yrs] / 1e3
nvut = trib("Nevada tributaries") + trib("Utah tributaries")
az = trib("Arizona tributaries")
n = len(d); se = d.std(ddof=1) / np.sqrt(n); tc = tdist.ppf(0.975, n - 1)
print(f"uses {uses.mean():.2f}, supply {sup.mean():.2f}, deficit {d.mean():.2f} ± {tc*se:.2f} MAF (95% CI), "
      f"{(d > 0).sum()}/{n} deficit years")
print(f"NV+UT tributary use (above Imperial) {nvut.mean():.2f} MAF; AZ tributary use {az.mean():.2f} MAF (mostly Gila, below Imperial)")
print(f"deficit if NV+UT tributary use is added: {(d + nvut).mean():.2f} MAF")
cum = d.sum() * KM3; cum_ci = tc * se * n * KM3
print(f"cumulative deficit 2002-2020 {cum:.1f} ± {cum_ci:.1f} km3; with NV+UT {(d + nvut).sum() * KM3:.1f} km3")
rise = pd.read_csv(D / "rise_colorado_reservoirs_storage_daily_2000_2026.csv", parse_dates=["date"])
daily = rise.pivot_table(index="date", columns="reservoir", values="storage_af").ffill()
j1 = daily[(daily.index.month == 1) & (daily.index.day == 1)].sum(axis=1); j1.index = j1.index.year
print(f"nine reservoirs 1 Jan 2002 to 1 Jan 2021: {(j1.loc[2021] - j1.loc[2002]) / 1e6 * KM3:.1f} km3")
ds = pd.Series(j1.loc[2003:2021].values - j1.loc[2002:2020].values, index=yrs) / 1e6   # MAF change during each year
from scipy.stats import linregress, pearsonr
lr = linregress(d, ds)
print(f"annual deficit vs annual storage change: slope {lr.slope:.2f} ± {tc*lr.stderr:.2f}, r {lr.rvalue:.2f}, p {lr.pvalue:.1g}")
res = d + ds
print(f"unclosed remainder (deficit + storage change): mean {res.mean():.2f} ± {tc*res.std(ddof=1)/np.sqrt(n):.2f} MAF/yr")
print(pd.DataFrame({"deficit": d.round(2), "storage_change": ds.round(2)}).T.to_string())

print("\n== 3. Untracked Lower Basin reservoirs: upper bound on their effect on the GW trend ==")
cap = 2.3 + 0.8121   # SRP Salt-Verde system ~2.3 MAF (Reclamation); Lake Pleasant conservation 812,100 af (Reclamation)
span = (pd.Timestamp("2026-08-15") - pd.Timestamp("2002-04-15")).days / 365.25
print(f"combined capacity {cap:.2f} MAF = {cap*KM3:.2f} km3; full-to-empty over {span:.1f} yr = {cap*KM3/span:.2f} km3/yr")

print("\n== 4. Delta test: water passing to Mexico in excess of treaty versus supply, 1971-2024 ==")
ex = mex.excess_of_treaty_af
yr = range(1971, 2025)
surplus = nf.loc[yr] > 16.5
print(f"surplus water years (Lees Ferry natural flow > 16.5): {list(nf.loc[yr][surplus].index)}")
print(f"median excess in surplus years {ex.loc[yr][surplus.values].median()*1e3:,.0f} kaf vs other years "
      f"{ex.loc[yr][~surplus.values].median()*1e3:,.0f} kaf; MW p = {mannwhitneyu(ex.loc[yr][surplus.values], ex.loc[yr][~surplus.values]).pvalue:.4f}")
r, p = spearmanr(nf.loc[yr], ex.loc[yr]); print(f"Spearman natural flow vs excess: rho {r:.2f}, p {p:.1g}")
print(f"share of all 1971-2024 excess delivered in 1979-1999: {ex.loc[1979:1999].sum() / ex.loc[yr].sum():.1%}")
print(f"excess 1971-2024 total {ex.sum():.1f} MAF; 1983-1987 {ex.loc[1983:1987].sum():.1f} MAF; 2000-2024 total {ex.loc[2000:2024].sum():.2f} MAF")
print(ex.loc[1971:2024].mul(1e3).round(0).to_string())
