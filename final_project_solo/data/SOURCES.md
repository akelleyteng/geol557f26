# data/colorado provenance (pulled 2026-12-08)

| File | Source | Notes |
|---|---|---|
| gldas_noah025_m21_colorado_subset_200203_202608.csv | NASA GES DISC GLDAS_NOAH025_M v2.1 (CMR C1342986036-GES_DISC), Earthdata Cloud OPeNDAP (opendap.earthdata.nasa.gov), DAP4 CSV | 294 months 2002-03..2026-08 (main stream, no Early Products). Subset lat idx 360:415 (30.125..43.875 N), lon idx 236:303 (-120.875..-104.125 E), 0.25 deg. Vars: SoilMoi0_10cm, SoilMoi10_40cm, SoilMoi40_100cm, SoilMoi100_200cm, SWE, CanopInt (all _inst, kg m-2 = mm). Fill -9999. Rows: yyyymm,var,lat_row(0 = 30.125 N),68 values west to east. The on-prem hydro1 OPeNDAP returns 410 (retired). |
| wbd_huc2_14_15_colorado.geojson | USGS Watershed Boundary Dataset, HU2 layer, hydro.nationalmap.gov/arcgis/rest/services/wbd/MapServer/1, huc2 IN ('14','15'), EPSG:4326 | Upper Colorado 293,569 km2; Lower Colorado 424,356 km2 (areasqkm attribute). |
| rise_colorado_reservoirs_storage_daily_2000_2026.csv | Bureau of Reclamation RISE API (data.usbr.gov/rise/api/result), daily Lake/Reservoir Storage (af), 2000-01-01..2026-12-07 | Items: Mead 6124, Powell 509, Flaming Gorge 337, Navajo 613, Blue Mesa 76, Fontenelle 347, Morrow Point 592, Mohave 6134, Havasu 6129. Provisional data. Mohave has 7 blank days. |
| rise_76_blue_mesa_storage_daily.csv | duplicate of Blue Mesa rows above | Redundant; can be deleted. |
