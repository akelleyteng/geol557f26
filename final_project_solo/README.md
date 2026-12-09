# GEOL 557A solo final project: paper water and wet water on the Colorado River

**Author:** Amanda Kelley-Teng (solo project; separate from the group project in the rest of this repository)

**Hypothesis:** A basin-level water stress score (WRI Aqueduct 4.0) understates the risk of a shared, over-allocated river, because it compares demand with supply inside each sub-basin and never compares the water a river has been promised with the water it carries. The notebook tests three predictions: over-allocation that the score does not see, a shortfall paid from storage, and a shortfall paid by the delta.

## Run it

Open `GEOL557A_Final_ColoradoRiver_WaterStress_v4.ipynb` in Google Colab (File > Open notebook > GitHub, or upload the file) and choose Runtime > Run all. The first code cell installs missing packages and downloads `data/` from this branch, so no login is needed. It also runs locally from this folder.

`GEOL557A_Final_ColoradoRiver_WaterStress.ipynb` (v1) and `_v3.ipynb` are earlier drafts, kept for comparison.

## Layout

```
GEOL557A_Final_ColoradoRiver_WaterStress_v4.ipynb  current notebook (peer-review revisions; builder scripts/make_notebook_v4.py)
GEOL557A_Final_ColoradoRiver_WaterStress.ipynb     v1 draft
data/                                              processed data bundle (see data/SOURCES.md and data/SOURCES_cul_border.md)
scripts/build_bundle.py                            how the GRACE, Aqueduct and state files were cut from the raw files
scripts/make_notebook_v3.py                        source of the v3 notebook cells (make_notebook.py builds v1)
scripts/story_figs.py, scripts/v3_checks.py        stand-alone checks of the v3 figures and statistics
figures/                                           figures written by the notebooks
output/                                            monthly storage budget and annual allocation ledger written by the notebook
```

## Data

| File | Source |
|---|---|
| `grace_jpl_mascon_rl063v4_west.nc` | NASA JPL GRACE/GRACE-FO Mascon RL06.3Mv04 (PO.DAAC), cut to 28 to 49 N, 125 to 102 W |
| `gldas_noah025_m21_colorado_subset_200203_202608.csv.gz` | NASA GLDAS Noah 0.25 deg monthly v2.1, Earthdata Cloud OPeNDAP subset |
| `wbd_huc2_14_15_colorado.geojson` | USGS Watershed Boundary Dataset, HU2 regions 14 and 15 |
| `rise_colorado_reservoirs_storage_daily_2000_2026.csv` | Bureau of Reclamation RISE, daily storage for nine reservoirs |
| `aqueduct40_baseline_west.gpkg`, `states_west.geojson` | WRI Aqueduct 4.0 baseline annual (CC BY 4.0), U.S. and Mexican sub-basins in the western box; BWS, BWD and GTD |
| `usbr_natural_flow_lees_ferry_wy_1906_2024.csv` | Reclamation provisional natural flow at Lees Ferry, water years 1906 to 2024 |
| `usbr_natural_flow_cy_leesferry_imperial_1906_2020.csv` | Reclamation current natural flow at Lees Ferry and above Imperial Dam, calendar years 1906 to 2020 |
| `cul_annual_summary.csv`, `cul_annual_long.csv` | Reclamation consumptive uses and losses (Upper and Lower Basin data releases, decree accounting reports), 2001 to 2024 |
| `mexico_deliveries_1971_2024.csv` | Reclamation Lower Colorado CU&L data release, Mexico sheet: treaty deliveries, deliveries in excess of treaty, Minute 242 bypass |
| `border_flow_annual.csv` | IBWC annual Colorado River salinity reports, 2002 to 2024, including the 2014 Minute 319 pulse flow |
| `gldas_vic_clsm10_basin_km3_200203_202608.csv` | GLDAS-2.1 VIC and CLSM 1.0 deg monthly, Earthdata Cloud OPeNDAP, summed to each basin (km3) |
| `cul_system_use_1971_2024.csv` | Reclamation Upper and Lower Basin CU&L data releases, 1971 to 2024 system use |
| `rise_mead_powell_jan1_storage_1971_2026.csv` | Reclamation RISE, 1 January storage at Lake Mead and Lake Powell |
| `*_verification_checks.csv`, `cul_crosscheck_lcxlsx_vs_decree.csv` | Sum and cross-source checks run when the PDFs and workbooks were parsed |
