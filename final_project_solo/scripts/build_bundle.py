"""Build the small data bundle that the GEOL 557A solo notebook reads.

The raw inputs are too large for GitHub (GRACE global grid 41 MB, Aqueduct 4.0 geodatabase 490 MB),
so this script cuts each one down to the western U.S. without changing any values. Every
analysis step (basin masking, unit conversion, anomalies, trends) happens in the notebook.

Run from final_project_solo/ with the raw files in RAW (edit the path below):
    python scripts/build_bundle.py

Outputs (data/):
    grace_jpl_mascon_rl063v4_west.nc       GRACE/GRACE-FO lwe_thickness, uncertainty, mascon_ID; 28-49 N, 125-102 W
    aqueduct40_baseline_west.gpkg          Aqueduct 4.0 baseline_annual polygons in the same box (U.S. and Mexico; BWS, BWD and GTD fields)
    states_west.geojson                    State outlines, dissolved from the Aqueduct polygons (gid_1)
    gldas_noah025_m21_colorado_subset_200203_202608.csv.gz   GLDAS subset, gzip of the file pulled from Earthdata Cloud OPeNDAP
    wbd_huc2_14_15_colorado.geojson        USGS WBD HU2 regions 14 and 15, as served by hydro.nationalmap.gov
    rise_colorado_reservoirs_storage_daily_2000_2026.csv   Reclamation RISE daily storage, nine reservoirs
"""
import gzip
import shutil
from pathlib import Path

import geopandas as gpd
import xarray as xr

RAW = Path("/mnt/user-data/uploads/School/MINES/GEOL557A EARTH RESOURCE DATA SCIENCE 1/final_project/data")
OUT = Path("data")
OUT.mkdir(exist_ok=True)
LAT, LON = (28, 49), (-125, -102)          # western U.S. box, degrees

# 1. GRACE: keep the three variables we use, inside the box. GRACE longitudes run 0-360.
ds = xr.open_dataset(RAW / "GRCTellus.JPL.200204_202609.GLO.RL06.3M.MSCNv04.nc")
sub = ds[["lwe_thickness", "uncertainty", "mascon_ID", "time_bounds"]].sel(
    lat=slice(*LAT), lon=slice(LON[0] % 360, LON[1] % 360))
for v in ["lwe_thickness", "uncertainty", "mascon_ID"]:
    sub[v] = sub[v].astype("float32")
sub.attrs = {k: ds.attrs[k] for k in ["title", "summary", "time_mean_removed", "institution", "source",
                                       "journal_reference", "date_created"] if k in ds.attrs}
sub.attrs["subset_note"] = f"Cut to lat {LAT}, lon {LON} (0-360 in file) by scripts/build_bundle.py; values unchanged."
enc = {v: {"zlib": True, "complevel": 5} for v in ["lwe_thickness", "uncertainty", "mascon_ID"]}
sub.to_netcdf(OUT / "grace_jpl_mascon_rl063v4_west.nc", encoding=enc)

# 2. Aqueduct 4.0 baseline_annual polygons in the box. Geometry is simplified to ~1 km (0.01 deg)
#    so the file fits on GitHub; attribute values are untouched.
cols = ["string_id", "pfaf_id", "gid_1", "name_1", "aqid", "area_km2",
        "bws_raw", "bws_score", "bws_cat", "bws_label", "bwd_raw", "bwd_score", "bwd_cat", "bwd_label",
        "gtd_raw", "gtd_score", "gtd_cat", "gtd_label"]
aq = gpd.read_file(RAW / "aqueduct/GDB/Aq40_Y2023D07M05.gdb", layer="baseline_annual",
                   columns=cols, bbox=(LON[0], LAT[0], LON[1], LAT[1]))
# Keep U.S. and Mexican sub-basins so the delta below the border is scored too.
aq = aq[aq["gid_1"].str.startswith(("USA", "MEX"), na=False)].copy()
aq["geometry"] = aq.geometry.simplify(0.01, preserve_topology=True)
aq.to_file(OUT / "aqueduct40_baseline_west.gpkg", driver="GPKG")

# 3. State outlines for map context, from the same polygons.
states = aq.dissolve(by="name_1")[["geometry"]].reset_index()
states["geometry"] = states.geometry.simplify(0.02, preserve_topology=True)
states.to_file(OUT / "states_west.geojson", driver="GeoJSON")

# 4. Files copied as pulled (GLDAS gzipped).
col = RAW / "colorado"
with open(col / "gldas_noah025_m21_colorado_subset_200203_202608.csv", "rb") as f, \
        gzip.open(OUT / "gldas_noah025_m21_colorado_subset_200203_202608.csv.gz", "wb", compresslevel=9) as g:
    shutil.copyfileobj(f, g)
for name in ["wbd_huc2_14_15_colorado.geojson", "rise_colorado_reservoirs_storage_daily_2000_2026.csv"]:
    shutil.copy(col / name, OUT / name)

for p in sorted(OUT.iterdir()):
    print(f"{p.name:60s} {p.stat().st_size / 1e6:6.2f} MB")
