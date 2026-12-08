# GEOL 557A solo final project: Colorado River storage versus Aqueduct water stress

**Author:** Amanda Kelley-Teng (solo project; separate from the group project in the rest of this repository)

**Question:** Does a basin-level water stress score (WRI Aqueduct 4.0) capture the risk of a shared, over-allocated source like the Colorado River, and how do observed GRACE/GRACE-FO declines in total and groundwater storage compare with what the score suggests for siting water-intensive infrastructure such as AI data centers?

## Run it

Open `GEOL557A_Final_ColoradoRiver_WaterStress.ipynb` in Google Colab (File > Open notebook > GitHub, or upload the file) and choose Runtime > Run all. The first code cell installs missing packages and downloads `data/` from this branch, so no login is needed. It also runs locally from this folder.

## Layout

```
GEOL557A_Final_ColoradoRiver_WaterStress.ipynb   the notebook (Introduction, Methods, Results, Discussion)
data/                                              processed data bundle (see data/SOURCES.md)
scripts/build_bundle.py                            how data/ was cut from the raw NASA, USGS, Reclamation and WRI files
scripts/make_notebook.py                           source of the notebook cells
figures/                                           figures written by the notebook
output/colorado_storage_budget_monthly_km3.csv     monthly storage budget written by the notebook
```

## Data

| File | Source |
|---|---|
| `grace_jpl_mascon_rl063v4_west.nc` | NASA JPL GRACE/GRACE-FO Mascon RL06.3Mv04 (PO.DAAC), cut to 28 to 49 N, 125 to 102 W |
| `gldas_noah025_m21_colorado_subset_200203_202608.csv.gz` | NASA GLDAS Noah 0.25 deg monthly v2.1, Earthdata Cloud OPeNDAP subset |
| `wbd_huc2_14_15_colorado.geojson` | USGS Watershed Boundary Dataset, HU2 regions 14 and 15 |
| `rise_colorado_reservoirs_storage_daily_2000_2026.csv` | Bureau of Reclamation RISE, daily storage for nine reservoirs |
| `aqueduct40_baseline_west.gpkg`, `states_west.geojson` | WRI Aqueduct 4.0 baseline annual (CC BY 4.0), western U.S. |
