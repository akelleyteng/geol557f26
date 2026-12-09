# Does a basin-level water stress score see a shared, over-allocated river?

**Amanda Kelley-Teng** · GEOL 557A Earth Resource Data Science · Colorado School of Mines · Fall 2026 · Solo final project (draft for peer review)

## Abstract

Water stress screens such as WRI Aqueduct compare demand with supply inside each sub-basin, so they cannot see a shared river that has been promised more water than it carries. This study tests that gap on the Colorado River with Reclamation natural-flow and consumptive-use records, GRACE/GRACE-FO storage, three GLDAS land-surface models, reservoir gauges and records of deliveries to Mexico. Aqueduct places 93% of the Upper Basin at Low or Low-Medium depletion, but counting the 7.5 MAF the Upper Basin must deliver at Lees Ferry raises its depletion to 0.96 of natural flow for 2000 to 2024, which is Extremely High. From 2002 to 2020 the mainstem deficit of 0.83 to 1.12 MAF a year was paid from reservoir storage, and the Lower Basin lost 1.25 to 1.31 km³ of groundwater a year across all three land-surface models. Water passed Morelos Dam into the delta in volume only when supply exceeded use and Lake Mead and Lake Powell were nearly full (a median of 7.2 MAF in those eight years, all before 2000, against about 63,000 acre-feet in all other years). The score registers stress where water is used and misses the source the promises draw on, so a screen for a site on a shared river needs the source's allocation ratio and storage trend beside the local score.

## Hypothesis

A basin-level water stress score understates the risk of a shared, over-allocated river, because it compares physical demand with supply inside each sub-basin and never compares the water a river has been promised with the water it carries. The score therefore registers stress where the water is used and misses the source that the promises draw on. When promises exceed supply, the shortfall has to come from somewhere. On the Colorado River, it should come out of reservoirs and soil in the Upper Basin headwaters, out of groundwater in the Lower Basin aquifers, and out of the flow that once reached the delta in Mexico, while the Upper Basin that supplies the river scores as barely used.

## 1. Introduction

Site screens for water-intensive infrastructure such as AI data centers usually start with the WRI Aqueduct baseline water stress score. The score is the ratio of water demand to available renewable supply in the sub-basin around a site, averaged over 1979 to 2019. Demand in the score is modeled water use by sector in each sub-basin (Kuzma et al., 2023), so a legal commitment to deliver water downstream is not part of it.

The Colorado River is an obvious example of where those gaps are visible. The 1922 Compact and the 1944 treaty with Mexico allocate 16.5 million acre-feet (MAF) a year (7.5 MAF to each basin and 1.5 MAF to Mexico). Natural flow at Lees Ferry averaged about 14.6 MAF from 1906 to 2024 and about 12.4 MAF from 2000 to 2024 (Congressional Research Service, 2026). The river also supplies cities outside its basin. Las Vegas takes about 90% of its water from Lake Mead, Phoenix about 40% through the Central Arizona Project, Southern California about 20 to 25% through the Colorado River Aqueduct, and Denver about 50% from West Slope tributaries.

GRACE and GRACE-FO measure changes in the mass of water stored on land, so they show where a shortfall is being paid from storage. Subtracting reservoir storage (Reclamation gauges) and soil moisture plus snow (the GLDAS land-surface model) from total storage leaves an estimate of groundwater change. Flow at the Mexican border shows how much of the river is left for the delta.

These three records, together with the Aqueduct scores for the same basin, test the hypothesis above.

## 2. Methods

### 2.1 Data

| # | Dataset | What it gives | Period |
| --- | --- | --- | --- |
| 1 | NASA JPL GRACE and GRACE-FO Mascon RL06.3Mv04 | Monthly terrestrial water storage (TWS) anomaly, 3° mascons on a 0.5° grid | Apr 2002 to Sep 2026 |
| 2 | NASA GLDAS v2.1 monthly: Noah 0.25° (main analysis), VIC and CLSM 1.0° (model check) | Soil moisture over the full model column, snow water equivalent, canopy water | Mar 2002 to Aug 2026 |
| 3 | Bureau of Reclamation RISE | Daily storage at nine reservoirs (Mead, Powell, Flaming Gorge, Navajo, Blue Mesa, Fontenelle, Morrow Point, Mohave, Havasu); 1 January storage at Mead and Powell | 2000 to 2026; 1971 to 2026 |
| 4 | Bureau of Reclamation natural flow data | Annual natural flow (the flow the river would carry without dams and diversions) at Lees Ferry by water year, and above Imperial Dam by calendar year through 2020 | 1906 to 2024 |
| 5 | Reclamation Lower Colorado consumptive uses and losses data release (Mexico sheet) and IBWC annual Colorado River salinity reports | Deliveries to Mexico, including water passing Morelos Dam in excess of the treaty (the water left for the channel below the last diversion) and the 2014 pulse flow | 1971 to 2024 |
| 6 | WRI Aqueduct 4.0 baseline annual | Baseline water stress (BWS), baseline water depletion (BWD) and groundwater table decline (GTD) by sub-basin, in the U.S. and Mexico | 1979 to 2019 average |
| 7 | USGS Watershed Boundary Dataset, HU2 regions 14 and 15 | Upper and Lower Colorado Basin boundaries | Current |
| 8 | Bureau of Reclamation consumptive uses and losses (Upper Basin recalculated release and Lower Basin data release, both 1971 to 2024) | Annual consumptive use by basin, state and tributary, reservoir evaporation, and deliveries to Mexico | 1971 to 2024 (2021 to 2024 provisional) |

The notebook downloads a processed bundle from GitHub, so it runs in Colab with no login.

**Import.** GRACE `lwe_thickness` is the TWS anomaly in cm about the 2004 to 2009 mean. The GLDAS OPeNDAP export stores one row per month, variable and latitude row, followed by 68 values from west to east, with `-9999` for ocean and missing cells. The Reclamation and IBWC tables are annual.

**Study area.** Figure 1 shows the reservoirs that GRACE storage is corrected for, the points where natural flow is measured, Morelos Dam (the last diversion), and the cities outside the basin that import its water.

[image: Figure 1. Study area map]

*Figure 1. The Colorado River Basin, the 16.5 MAF it promises, and the cities outside it that depend on it.*

### 2.2 Wrangling

1. **Basin totals from gridded data.** GRACE and GLDAS cells are weighted by their equal-area size and the share of it inside each basin, then summed to km³. The weights reproduce the WBD basin areas (Table 1).
2. **Reservoirs.** Each dam is placed in a basin with a point-in-polygon join, and daily storage is averaged to monthly means and converted from acre-feet to km³.
3. **The groundwater residual.** Every component is converted to an anomaly about GRACE's 2004 to 2009 reference period before subtraction: ΔGW = ΔTWS − ΔSM − Δ(SWE + canopy) − ΔRES.
4. **The allocation ledger.** Each year's allocation ratio is the 16.5 MAF of allocations divided by natural flow at Lees Ferry. The ledger also includes the annual shortfall (allocations minus natural flow) and the water that passes Morelos Dam.
5. **The land-surface model check.** The groundwater residual is recomputed with VIC and CLSM soil moisture and snow, summed to each basin with 1.0° equal-area weights in the same way.

Aqueduct's "Arid and Low Water Use" sub-basins are scored as 5, "No Data" is treated as missing, and each basin's score is area-weighted.

**Table 1. Basin areas (km²): WBD attribute versus the sum of grid-cell weights**

| Basin | WBD areasqkm | GRACE weights | GLDAS weights |
| :-- | --: | --: | --: |
| Upper | 293569 | 293569 | 293569 |
| Lower | 424356 | 424356 | 424144 |

### 2.3 Statistics

- Storage trends use ordinary least squares with annual and semiannual terms, so the snowmelt cycle does not leak into the trend. The 95% intervals use Newey-West (HAC) standard errors with 12 lags because monthly residuals are autocorrelated.
- Natural flow and the allocation ratio are compared across three periods (1906 to 1929, 1930 to 1999 and 2000 to 2024). Annual flows are autocorrelated (lag-1 r = 0.24), so the change in mean flow is tested with a moving-block bootstrap (5-year blocks) as well as a Mann-Whitney test.
- The mainstem budget is checked year by year by regressing the annual deficit on the change in reservoir storage over the same calendar year.
- Deliveries to Mexico in excess of the treaty are compared between surplus years (natural flow at Lees Ferry above 16.5 MAF) and all other years from 1971 to 2024 with a Mann-Whitney test.
- The groundwater trend is repeated with each of the three land-surface models. GRACE's reported monthly uncertainty is carried into the trend by Monte Carlo (300 draws, mascons treated as independent), and leakage across the basin boundary is checked by recomputing the Lower Basin trend from the mascons that lie mostly inside it.
- A regression of log₁₀ excess deliveries on actual-use surplus and 1 January storage in Mead and Powell (1971 to 2020, HAC errors with 3 lags) separates supply from reservoir state. The surplus-year comparison is repeated with a block permutation (5-year blocks) that keeps runs of wet years together.
- The bonus model compares linear regression with a random forest under leave-one-year-out cross-validation.

**Criteria.** Each part of the hypothesis is judged against an explicit test. The thresholds were set after a first look at the results, so they state what the evidence must show rather than a pre-registered test.

1. The over-allocation finding (Section 3.1) holds if the median allocation ratio from 2000 onward exceeds 1 with both the Lees Ferry and the above-Imperial natural flow, Aqueduct places more than half of the Upper Basin at Low or Low-Medium depletion, and counting the Upper Basin's delivery obligation as demand moves its depletion into a higher Aqueduct class.
2. The storage finding (Section 3.2) holds if GRACE shows a significant whole-basin storage loss, the cumulative 2002 to 2020 mainstem deficit lies within 25% of the observed reservoir loss, and groundwater is the largest single component of the whole-basin loss.
3. The delta finding (Section 3.3) holds if deliveries past Morelos Dam are significantly larger in surplus years (p < 0.05) and average under 1% of the natural flow above Imperial Dam in other years.

## 3. Results

### 3.1 Over-allocation the score does not see

Allocations exceeded natural flow in 21 of the last 25 years. From 2000 to 2024 the 16.5 MAF of allocations ran at a median of 1.34 times the natural flow at Lees Ferry, which left an average paper shortfall of 4.1 MAF a year.

**Table 2. Natural flow at Lees Ferry against the 16.5 MAF promised, by period**

| Period | Mean natural flow (MAF) | Median allocation ÷ natural flow | Mean paper shortfall (MAF) | Years below 16.5 MAF |
| :-- | --: | --: | --: | :-- |
| 1906–1929 (the years the Compact was negotiated on) | 17.82 | 0.90 | −1.32 | 10 of 24 |
| 1930–1999 | 14.34 | 1.17 | 2.16 | 46 of 70 |
| 2000–2024 | 12.40 | 1.34 | 4.10 | 21 of 25 |

Lees Ferry leaves out the Lower Basin tributaries, so the ratio was also computed with the natural flow above Imperial Dam, which includes them but ends in 2020. On that basis the median ratio for 2000 to 2020 is 1.23 (1.31 at Lees Ferry for the same years), and natural flow fell below 16.5 MAF in 16 of 21 years. Mean natural flow fell by 1.9 MAF from 1930–1999 to 2000–2024. The drop holds when autocorrelation is allowed for, with a moving-block bootstrap 95% interval of 0.3 to 3.7 MAF (p = 0.02; Mann-Whitney p = 0.048).

[image: Figure 2. Natural flow against the promise]

*Figure 2. Natural flow at Lees Ferry against the 16.5 MAF promised, water years 1906 to 2024.*

**Table 3. Share of basin area in each Aqueduct class (%), U.S. and Mexico, with area-weighted mean scores**

| Depletion class | Upper | Lower |
| :-- | --: | --: |
| Low (<5%) | 51.4 | 18.8 |
| Low - Medium (5-25%) | 41.6 | 7.0 |
| Medium - High (25-50%) | 3.4 | 1.0 |
| High (50-75%) | 0.0 | 0.5 |
| Extremely High (>75%) | 0.0 | 40.9 |
| Arid and Low Water Use | 3.6 | 31.8 |
| Area-weighted mean score (0 to 5) | 1.0 | 3.8 |

| Stress class | Upper | Lower |
| :-- | --: | --: |
| Low (<10%) | 47.1 | 13.3 |
| Low - Medium (10-20%) | 22.8 | 7.1 |
| Medium - High (20-40%) | 22.9 | 3.6 |
| High (40-80%) | 3.4 | 1.8 |
| Extremely High (>80%) | 0.0 | 42.4 |
| Arid and Low Water Use | 3.6 | 31.8 |
| Area-weighted mean score (0 to 5) | 1.4 | 4.0 |

In the source region, Aqueduct's baseline water depletion score (the share of available water consumed) puts 93% of the Upper Basin at Low or Low-Medium depletion, with an area-weighted mean of 1.0 out of 5. Its baseline water stress score puts 93% of the Upper Basin at Low to Medium-High. The Lower Basin, including its part in Mexico, scores 3.8 out of 5 on depletion, with about 73% of its area at Extremely High or Arid. The score does register the delta, where most sub-basins in Baja California and Sonora score Extremely High on both stress and depletion, so the gap in the score lies at the source rather than at the point of use.

[image: Figure 3. Aqueduct depletion and stress maps]

*Figure 3. Aqueduct 4.0 depletion (a) and stress (b) across the basin, 1979 to 2019 average.*

**Table 4. Upper Basin depletion with its downstream commitment counted as demand** (Aqueduct thresholds: 0.25 Medium-High, 0.50 High, 0.75 Extremely High)

| Period | Upper Basin use incl. reservoir evaporation (MAF) | Natural flow, Lees Ferry (MAF) | Own use ÷ natural flow | With 7.5 MAF delivery | With 8.23 MAF (adds half of Mexico's 1.5) |
| :-- | --: | --: | --: | --: | --: |
| 1971 to 1999 | 4.10 | 15.41 | 0.27 | 0.75 | 0.80 |
| 2000 to 2024 | 4.37 | 12.40 | 0.35 | 0.96 | 1.02 |

Counting the Upper Basin's obligation changes its class. The median Upper Basin sub-basin in Aqueduct consumes 7% of its available water. The Upper Basin's own consumption is 35% of its natural flow for 2000 to 2024, which is already Medium-High, so part of the gap comes from scoring small sub-basins one at a time. Adding the 7.5 MAF the Compact requires at Lees Ferry raises the ratio to 0.96, above Aqueduct's 0.75 threshold for Extremely High, and the ratio was above 0.75 in 19 of the 25 years (Table 4).

**Table 5. Aqueduct class at each city versus where its imported water comes from**

| City | Inside the basin? | Stress at the city | Depletion at the city | Colorado River share of supply | Main Colorado River source |
| :-- | :-- | :-- | :-- | :-- | :-- |
| Las Vegas | Lower | Low (<10%) | Low (<5%) | ~90% (SNWA) | Lake Mead (Lower) |
| Phoenix | Lower | Extremely High (>80%) | High (50-75%) | ~40% (City of Phoenix, via CAP) | Lake Havasu (Lower) |
| Los Angeles | outside | Extremely High (>80%) | Extremely High (>75%) | ~20 to 25% (MWD region) | Lake Havasu (Lower) |
| San Diego | outside | Extremely High (>80%) | Extremely High (>75%) | ~20 to 25% (MWD region) | Lake Havasu (Lower) |
| Denver | outside | Extremely High (>80%) | Extremely High (>75%) | ~50% (Denver Water) | West Slope headwaters (Upper) |
| Colorado Springs | outside | Extremely High (>80%) | Medium - High (25-50%) | ~50% of raw supply, ~70% of use with reuse (CSU) | West Slope headwaters (Upper) |

Las Vegas takes about 90% of its water from Lake Mead and scores "Low" stress, likely because Aqueduct counts the mainstem flow through its sub-basin as local supply. Denver and Colorado Springs score "Extremely High" on the South Platte and Arkansas basins, while the Upper Colorado headwaters that supply half or more of their water score Low.

### 3.2 A shortfall paid from storage

The whole basin lost about 65 km³ of stored water from 2002 to 2026 (2.7 ± 1.0 km³ yr⁻¹). The Lower Basin accounts for about 80% of that loss, and groundwater accounts for about 60% of the Lower Basin's loss.

[image: Figure 4. GRACE storage trend map]

*Figure 4. GRACE/GRACE-FO storage trend by mascon, April 2002 to September 2026.*

[image: Figure 5. Storage budget by component]

*Figure 5. Storage anomalies by component, 12-month centred means; the break is the 2017 to 2018 GRACE gap.*

**Table 6. Storage trends, Apr 2002 to Aug 2026 (km³ yr⁻¹, ± 95% HAC confidence interval)**

| Component | Upper | Lower | Whole basin |
| :-- | :-- | :-- | :-- |
| Total storage (GRACE) | −0.56 ± 0.48 | −2.10 ± 0.54 | −2.66 ± 0.97 |
| Groundwater (residual) | 0.22 ± 0.31 | −1.27 ± 0.36 | −1.06 ± 0.54 |
| Soil moisture (GLDAS) | −0.43 ± 0.30 | −0.43 ± 0.46 | −0.87 ± 0.73 |
| Reservoirs (RISE) | −0.31 ± 0.17 | −0.40 ± 0.06 | −0.71 ± 0.17 |
| Snow + canopy (GLDAS) | −0.03 ± 0.06 | −0.00 ± 0.00 | −0.03 ± 0.06 |

Lake Mead and Lake Powell together lost about 29 km³ between April 2002 and August 2026. The Upper Basin's loss sits in reservoirs and soil moisture, while the Lower Basin's loss is mostly groundwater from the basin-fill aquifers of the Basin and Range.

**Table 7. Groundwater residual trend with three GLDAS land-surface models (km³ yr⁻¹, ± 95% HAC interval)**

| Basin | Model | Groundwater, 2002-2026 | Soil moisture, 2002-2026 | Groundwater, 2002-2020 | Groundwater, Castle window |
| :-- | :-- | :-- | --: | :-- | --: |
| Upper | Noah | 0.22 ± 0.31 | −0.43 | 0.69 ± 0.25 | 1.37 |
| Upper | VIC | 0.18 ± 0.30 | −0.37 | 0.73 ± 0.27 | 1.23 |
| Upper | CLSM | 0.13 ± 0.32 | −0.39 | 0.63 ± 0.29 | 1.45 |
| Lower | Noah | −1.27 ± 0.36 | −0.43 | −1.01 ± 0.54 | 1.08 |
| Lower | VIC | −1.25 ± 0.48 | −0.46 | −1.05 ± 0.84 | 0.09 |
| Lower | CLSM | −1.31 ± 0.45 | −0.40 | −1.02 ± 0.71 | 0.96 |
| Whole basin | Noah | −1.06 ± 0.54 | −0.87 | −0.32 ± 0.64 | 2.45 |
| Whole basin | VIC | −1.07 ± 0.66 | −0.83 | −0.32 ± 1.03 | 1.32 |
| Whole basin | CLSM | −1.17 ± 0.61 | −0.79 | −0.38 ± 0.79 | 2.41 |

The groundwater result does not depend on the land-surface model. With VIC and CLSM in place of Noah, the Lower Basin groundwater trend is −1.25 and −1.31 km³ yr⁻¹ (Noah −1.27), and the whole-basin trend is −1.07 and −1.17 (Noah −1.06). GRACE's own measurement error adds only about 0.04 km³ yr⁻¹ to any trend. The Lower Basin trend computed from its three interior mascons alone is −2.24 ± 0.56 km³ yr⁻¹, against −2.10 from the full basin, so leakage across the boundary does not drive the result.

Groundwater is the largest loss in the Lower Basin by a clear margin (−1.27 ± 0.36 km³ yr⁻¹, against −0.43 for soil moisture and −0.40 for reservoirs). Across the whole basin it is the largest point estimate in every model, but its interval overlaps those of soil moisture (−0.79 to −0.87) and reservoirs (−0.71). Over 2002 to 2020 alone, the window of the mainstem budget, the whole-basin groundwater trend is not significant (−0.32 ± 0.64), because the Upper Basin residual rose (+0.69 ± 0.25) while the Lower Basin's fell (−1.01 ± 0.54).

**Table 8. Mainstem water budget, 2002 to 2020 averages**

| Term | MAF yr⁻¹ | km³ yr⁻¹ |
| :-- | --: | --: |
| Mainstem use, deliveries to Mexico and reservoir evaporation | 14.04 | 17.32 |
| Natural supply above Imperial Dam | 13.22 | 16.30 |
| Deficit | 0.83 | 1.02 |
| Deficit with Nevada and Utah tributary use added | 1.12 | 1.38 |
| Observed change in the nine reservoirs (1 Jan 2002 to 1 Jan 2021) | −0.92 | −1.14 |

The mainstem water budget shows that reservoirs paid the mainstem shortfall. From 2002 to 2020, mainstem consumptive use, deliveries to Mexico and reservoir evaporation exceeded the natural supply above Imperial Dam by 0.83 MAF a year on average, with a deficit in 12 of the 19 years. Summed over those years the deficit is 19.4 km³, and the nine reservoirs lost 21.6 km³ between 1 January 2002 and 1 January 2021. Year by year the deficit and the change in reservoir storage move together (slope −0.93 ± 0.04, r = −1.00), and the unexplained remainder averages −0.09 ± 0.20 MAF a year.

[image: Figure 6. Mainstem water budget]

*Figure 6. The mainstem shortfall, 2002 to 2020: use against supply (a) and the cumulative deficit against the reservoir drawdown (b).*

That close fit is partly built in. Reclamation computes natural flow by adding consumptive use, evaporation and reservoir storage change back to gauged flow, so the mainstem budget works as an accounting identity that shows which term absorbed the shortfall. GRACE is the independent check, and it records the whole basin losing 2.7 km³ a year over the same period.

Natural flow above Imperial Dam includes the Virgin, Little Colorado and Bill Williams rivers, but the mainstem uses leave out consumption on those rivers. Adding Nevada and Utah tributary use (0.29 MAF a year, all above Imperial Dam) raises the deficit to 1.12 MAF a year and the 2002 to 2020 total to 26.3 km³. Arizona's use on the Little Colorado and Bill Williams cannot be separated from its Gila use in the consumptive-use data, and Reclamation's documentation does not say whether these tributary depletions are added back to natural flow, so the deficit is reported as 0.83 to 1.12 MAF a year.

The groundwater loss belongs to a separate budget that the mainstem numbers leave out. Lower Basin tributary use, most of it on Arizona tributaries such as the Gila, averaged 2.5 MAF a year from 2002 to 2020, and the GRACE residual shows the Lower Basin losing 1.25 to 1.31 km³ of groundwater a year. The two are consistent with groundwater pumping supplying part of the tributary use, but this analysis does not test that link directly. The residual also absorbs storage change in reservoirs outside the nine tracked here. The Salt River Project reservoirs (about 2.3 MAF) and Lake Pleasant (about 0.81 MAF) could shift the Lower Basin groundwater trend by at most 0.16 km³ a year, even if they went from full to empty over the record. Consumptive-use figures come from Reclamation's recalculated 1971 to 2024 data releases; 2021 to 2024 are provisional, and natural flow above Imperial Dam is published only through 2020.

### 3.3 A shortfall paid by the river

**Table 9. Water passing Morelos Dam in excess of the treaty, surplus versus other years, 1971 to 2024**

| Years | Count | Median excess delivery (acre-feet) | Median share of natural flow above Imperial, 1971-2020 (%) |
| :-- | --: | --: | --: |
| Surplus years (natural flow > 16.5 MAF) | 18 | 1,319,940 | 7.8 |
| Other years | 36 | 48,587 | 0.5 |

Water reaches the delta in volume only when the river carries more than it has been promised. From 1971 to 2024, deliveries to Mexico in excess of the treaty, which arrive at the border unscheduled and largely pass Morelos Dam into the channel, had a median of 1.32 MAF in the 18 years when natural flow at Lees Ferry exceeded 16.5 MAF, against 49,000 acre-feet in the other 36 years (Mann-Whitney p = 0.001; block permutation p < 0.001). As a share of the natural flow above Imperial Dam, the median was 7.8% in surplus years and 0.5% in other years from 1971 to 2020. The wet years from 1979 to 1999 carried 97% of all the excess water in the record, including 48.5 MAF from 1983 to 1987.

Since 2000 even the surplus years sent little water past Morelos Dam (at most 0.12 MAF in 2005, 2011, 2019 and 2023). From 2002 to 2020, the unscheduled water that reached the channel averaged 0.6% of the natural flow above Imperial Dam, and it fell from about 85,000 acre-feet a year in 2002 to 2011 to about 25,000 acre-feet a year in 2015 to 2024.

**Table 10. What explains log₁₀ deliveries in excess of the treaty, 1971 to 2020 (standardized OLS, HAC errors)**

| Predictors | R² | Natural flow, Lees Ferry | Actual-use surplus | Mead + Powell storage, 1 Jan |
| :-- | --: | :-- | :-- | :-- |
| Natural flow, Lees Ferry | 0.26 | 0.49 (p = 0.002) |  |  |
| Actual-use surplus | 0.25 |  | 0.48 (p = 0.003) |  |
| Mead + Powell storage, 1 Jan | 0.37 |  |  | 0.58 (p < 0.001) |
| Actual-use surplus + storage | 0.53 |  | 0.39 (p < 0.001) | 0.51 (p < 0.001) |

With so much storage lost from Lake Mead and Lake Powell, even a surplus year sends almost no water downstream, because the extra flow goes to refilling the reservoirs. In the 18 surplus years when the reservoirs had room, the median delivery past Morelos Dam was 47,000 acre-feet, no more than in years without a surplus. Large deliveries (a median of 7.2 MAF) came only in the eight surplus years when the reservoirs were nearly full, all before 2000. Reservoir storage explains more of the variation in deliveries than supply does (Table 10).

[image: Figure 7. Where the supply goes and deliveries past Morelos Dam]

*Figure 7. Where the natural supply goes (a), and water passing Morelos Dam in excess of the treaty, 1971 to 2020 (b).*

The 2014 pulse flow under Minute 319 released about 107,000 acre-feet into the channel and raised that year's share to about 1%. About 94% of it infiltrated within two months, and groundwater that rose by up to 9 m near the channel returned to pre-pulse levels within six months (Flessa et al., 2026). Satellite greenness along the riparian corridor rose after the pulse but fell back within about a year (Nagler et al., 2018). The roughly 1.4 MAF a year of treaty water that Mexico receives is diverted into canals at Morelos Dam and does not reach the channel.

Managed environmental water adds a similar small amount. Minutes 319 and 323 allocated about 57,600 acre-feet of base flows and 70,000 acre-feet to restoration sites, plus 140,000 acre-feet of in-channel flows in 2021, 2022, 2024 and 2025, most of it routed through Mexicali Valley canals (Flessa et al., 2026). That is roughly 24,000 acre-feet a year over 2015 to 2025, so all water reaching the delta corridor stays well under 1% of natural flow. The restored sites cover 559 hectares, they are not self-sustaining, and preserving them takes about 6,900 acre-feet of irrigation a year (Flessa et al., 2026).

There's no publicly available gauge that measures the annual flow passing Morelos Dam into the channel, so these figures are from Reclamation's record of deliveries in excess of the treaty and from IBWC's pulse-flow volume. 

### 3.4 Bonus: filling the 2017 to 2018 GRACE gap

GRACE ended in June 2017 and GRACE-FO began delivering data in June 2018. A regression from reservoir, soil-moisture and snow anomalies to whole-basin TWS fills the gap. The features are those three anomalies, the annual sine and cosine of the month, and decimal year (a proxy for the slow groundwater trend that the components do not carry).

**Table 11. Leave-one-year-out cross-validated skill for whole-basin TWS**

| Model | MAE (km³) | R² |
| :-- | --: | --: |
| Linear regression | 8.63 | 0.87 |
| Random forest | 9.48 | 0.83 |

[image: Figure 8. GRACE gap fill]

*Figure 8. Filling the GRACE to GRACE-FO gap from reservoir and land-surface storage.*

Under leave-one-year-out cross-validation, the linear regression beats the random forest (MAE 8.6 versus 9.5 km³), because the components add up to TWS almost linearly and a random forest cannot extrapolate a trend into a held-out year. The gap estimate (about −25 km³) is used only to draw a continuous record.

## 4. Discussion

The WRI Aqueduct score does not fully account for the risk of a shared, over-allocated river, because it never weighs the water the Colorado River has been promised against the water it carries. Aqueduct puts 93% of the Upper Basin at Low or Low-Medium depletion, but counting the 7.5 MAF that basin must deliver downstream raises its depletion to 0.96 of natural flow, which is Extremely High. The score does flag the Lower Basin and the delta, so its blind spot is the source region and cities such as Las Vegas whose local sub-basin carries the mainstem. For a water-intensive facility such as a data center, a screen built on the river would weight each supply source by its share, compare that source's allocations with its natural flow, and add its GRACE storage trend.

The shortfall is being paid from storage, and the slowest-recovering storage is the part a geologist should watch. Lake Mead, Lake Powell and the smaller reservoirs absorbed the mainstem deficit of 19.4 to 26.3 km³ from 2002 to 2020, and GRACE confirms the loss independently of Reclamation's accounts. In the Lower Basin, about 1.3 of the 2.1 km³ lost each year is groundwater from the basin-fill aquifers of the Basin and Range, a result that holds across three land-surface models. Those aquifers recharge over centuries to millennia, while reservoirs can recover in a few wet years. Pumped basin-fill also compacts. Subsidence and earth fissures already affect more than 3,000 square miles of Arizona, including parts of Phoenix and Tucson (Arizona Geological Survey, n.d.), so a facility on a declining aquifer carries a foundation risk as well as a supply risk. Across the whole basin, groundwater cannot be separated from soil moisture and reservoirs, so this part of the hypothesis holds only for the Lower Basin.

The delta pays for the shortfall last. Water reached it in volume only when the river ran a surplus and Lake Mead and Lake Powell were nearly full, which last happened before 2000, because reservoirs drawn down by the deficit now absorb any surplus. The delta's remaining riparian habitat depends on groundwater under the channel, and managed releases have not changed that. The 2014 pulse raised that groundwater by up to 9 m, the rise was gone within six months, and the greening faded within a year (Flessa et al., 2026; Nagler et al., 2018).

### 4.1 Limitations

**Table 12. Whole-basin trends over the Castle et al. (2014) window, Dec 2004 to Nov 2013 (km³ yr⁻¹, Noah)**

| Component | Trend | 95% CI | p | Months |
| :-- | --: | --: | --: | --: |
| Total storage (GRACE) | −2.53 | 2.31 | 0.03 | 100 |
| Groundwater (residual) | 2.45 | 1.23 | <0.001 | 100 |
| Soil moisture (GLDAS) | −4.96 | 2.17 | <0.001 | 100 |
| Reservoirs (RISE) | 0.11 | 0.52 | 0.68 | 100 |

- All three GLDAS-2.1 models dry the soil column over the Castle et al. (2014) window (Dec 2004 to Nov 2013), so the residual rises there (+1.3 to +2.5 km³ yr⁻¹ for the whole basin, Tables 7 and 12) where Castle et al. report a fall. The difference does not come from the choice of model alone and may reflect GLDAS and GRACE product versions, which this analysis does not test.
- GRACE mascons are about 100,000 km², so signal can leak across the basin boundary. The interior-mascon check changes the Lower Basin trend by about 0.1 km³ yr⁻¹.
- Natural flow above Imperial Dam is published only through 2020, and consumptive use for 2021 to 2024 is provisional.
- No gauge measures flow passing Morelos Dam into the channel, so Section 3.3 relies on Reclamation's and IBWC's reported delivery volumes.
- Aqueduct's scores average 1979 to 2019, while the deficits are measured from 2000 onward, so part of the gap between the score and the deficit is a gap in time.
- The mainstem budget is close to an accounting identity, because natural flow is computed from the same use, evaporation and storage terms. Whether Reclamation adds Lower Basin tributary depletions back to natural flow is not documented, which leaves the deficit between 0.83 and about 1.12 MAF a year.
- Only nine reservoirs are subtracted from GRACE. Untracked Lower Basin reservoirs could shift the groundwater trend by up to 0.16 km³ a year, and untracked Upper Basin reservoirs are not bounded here.
- Deliveries in excess of the treaty measure water passing Morelos Dam, not water reaching the Gulf of California. The ecological evidence comes from published monitoring of the pulse and restoration flows rather than from an analysis of vegetation here.

## 5. Conclusions

- The Colorado River's allocations exceeded its natural flow at Lees Ferry in 21 of the last 25 years. Counting the Upper Basin's delivery obligation raises its depletion from Aqueduct's Low to Extremely High (0.96 of natural flow).
- From 2002 to 2020, the mainstem deficit of 0.83 to 1.12 MAF a year was paid from reservoir storage. The Lower Basin lost a further 1.25 to 1.31 km³ a year of groundwater outside the mainstem budget, a result that holds across three land-surface models.
- Water reaches the delta in volume only when supply exceeds use and the reservoirs are nearly full, which last happened before 2000. Since then less than 1% of natural flow has reached the delta corridor, managed environmental water included.
- For siting water-intensive infrastructure such as AI data centers, these results suggest adding each supply source's allocation ratio and GRACE storage trend to the local Aqueduct score. That screen is proposed here and has not yet been tested.

## References

- Arizona Geological Survey (n.d.). Earth fissures and subsidence. https://azgs.arizona.edu/geohazards/earth-fissures-subsidence
- Beaudoing, H., & Rodell, M. (2020). GLDAS Noah Land Surface Model L4 monthly 0.25 × 0.25 degree, Version 2.1. NASA GES DISC. https://doi.org/10.5067/SXAVCZFAQLNO
- Castle, S. L., Thomas, B. F., Reager, J. T., Rodell, M., Swenson, S. C., & Famiglietti, J. S. (2014). Groundwater depletion during drought threatens future water security of the Colorado River Basin. *Geophysical Research Letters*, 41(16), 5904–5911. https://doi.org/10.1002/2014GL061055
- City of Phoenix Water Services. Phoenix's drinking water supply. https://www.phoenix.gov/administration/departments/waterservices/supply-conservation/supply-availability.html
- Colorado Springs Utilities. Colorado River negotiations. https://www.csu.org/blog/colorado-river-negotiations
- Congressional Research Service (2026). *Management of the Colorado River: Water allocations, drought, and the federal role* (R45546, updated November 17, 2026).
- Denver Water. Where Denver's water comes from. https://www.denverwater.org
- Flessa, K. W., Gómez-Sapiens, M., González-Sargas, E., & Real Rangel, R. (2026, June 15). *The State of the Colorado River Delta: Effects of Environmental Water Deliveries, 2014–2025.* Based on a report to Centro Luken. https://www.usu.edu/ilwa/coloradoriver/files/research/deliveries-flessa-june-15.pdf
- International Boundary and Water Commission (2002–2024). Annual Colorado River salinity reports. https://www.ibwc.gov/reports-studies/
- International Boundary and Water Commission (2018). *Minute 319 Colorado River limitrophe and delta environmental flows monitoring, final report.*
- Kuzma, S., Bierkens, M. F. P., Lakshman, S., Luo, T., Saccoccia, L., Sutanudjaja, E. H., & Van Beek, R. (2023). *Aqueduct 4.0: Updated decision-relevant global water risk indicators*. World Resources Institute. https://doi.org/10.46830/writn.23.00061
- Metropolitan Water District of Southern California. Securing our imported supplies. https://mwdh2o.com/securing-our-imported-supplies
- Nagler, P. L., Jarchow, C. J., & Glenn, E. P. (2018). Remote sensing vegetation index methods to evaluate changes in greenness and evapotranspiration in riparian vegetation in response to the Minute 319 environmental pulse flow to Mexico. *Proceedings of the International Association of Hydrological Sciences*, 380, 45–54.
- NASA Goddard Hydrological Sciences Laboratory (2020). GLDAS VIC and Catchment (CLSM) Land Surface Model L4 monthly 1.0 × 1.0 degree, Version 2.1 (GLDAS_VIC10_M, GLDAS_CLSM10_M). NASA GES DISC.
- Southern Nevada Water Authority. Where your water comes from. https://www.snwa.com/water-resources/where-water-comes-from/
- U.S. Bureau of Reclamation. Colorado River natural flow data: provisional Lees Ferry 1906–2024 and current 1906–2020. https://www.usbr.gov/lc/region/g4000/NaturalFlow/
- U.S. Bureau of Reclamation. Lower Colorado River System consumptive uses and losses data, 1971–2024. https://www.usbr.gov/lc/region/g4000/wtracct.html
- U.S. Bureau of Reclamation. Reclamation Information Sharing Environment (RISE), daily reservoir storage. https://data.usbr.gov
- U.S. Bureau of Reclamation. Salt and Verde River Reservoir System pilot study (WaterSMART) and New Waddell Dam facility data (reservoir capacities).
- U.S. Bureau of Reclamation (2025). Upper Colorado River System consumptive uses and losses, 1971–2024 recalculated data release (v24.5).
- U.S. Geological Survey. Watershed Boundary Dataset, HU2 regions 14 and 15. The National Map.
- Watkins, M. M., Wiese, D. N., Yuan, D.-N., Boening, C., & Landerer, F. W. (2015). Improved methods for observing Earth's time variable mass distribution with GRACE using spherical cap mascons. *Journal of Geophysical Research: Solid Earth*, 120, 2648–2671. Data: JPL GRACE/GRACE-FO Mascon RL06.3Mv04, PO.DAAC.
