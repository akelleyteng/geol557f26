# Sources: consumptive uses and losses (CU&L) and border flow to Mexico

Built 2026-12-09 for the GEOL 557A Colorado River water budget. Every value was read from the source file, with no interpolation or gap filling. "Page" means the PDF page index (1-based), not the printed page number. Raw files are in `/home/claude/raw_pdfs/` (IBWC files in `/home/claude/raw_pdfs/ibwc/`). Extraction scripts are in `/home/claude/scripts/` (`cul_extract.py`, `cul_summary.py`, `border_extract.py`).

## Output files

| File | Contents |
|---|---|
| `cul_annual_long.csv` | Every scraped CU&L value, 2001-2024, in kaf, with source file, page or sheet, table title and notes. Overlapping sources are all kept. |
| `cul_annual_summary.csv` | One row per year, 2001-2024, taken from the newest recalculated data releases. Includes an extra column, `mexico_minute242_bypass_kaf`. |
| `cul_verification_checks.csv` | 381 sum checks (components against printed totals). 5 fail, all listed below. |
| `cul_crosscheck_lcxlsx_vs_decree.csv` | Lower Basin data-release mainstream use and Mexico treaty deliveries compared with the Decree reports, 2014-2024. |
| `border_flow_annual.csv` | IBWC border deliveries (NIB, SIB, limitrophe, bypass drain, 2014 pulse flow), 2002-2024, in af. |
| `border_flow_verification_checks.csv` | 164 checks (printed tcm against af, and NIB+SIB against total). 9 fail, all listed below. |

## CU&L sources

| Local file | URL | Years used | Pages or sheets | Notes |
|---|---|---|---|---|
| `ColoradoRiverBasinConsumptiveUsesandLossesReport-2001-05.pdf` | https://www.usbr.gov/uc/envdocs/reports/ColoradoRiverSystemConsumptiveUsesandLossesReports/ColoradoRiverBasinConsumptiveUsesandLossesReport-2001-05.pdf | 2001-2005 | p8 (Table Summary), p34 (UC-1) | Original system report (not recalculated). Its Lower Basin "reservoir evaporation" row includes channel losses. |
| `20170800-FinalUpperColoradoRiverBasin2006-2010-CULReport-508-UCRO.pdf` | https://www.usbr.gov/uc/DocLibrary/Reports/ConsumptiveUsesLosses/20170800-FinalUpperColoradoRiverBasin2006-2010-CULReport-508-UCRO.pdf | 2006-2010 | p12 (Summary), p32 (UC-1) | Final, not recalculated |
| `20191000-ProvisionalUpperColoradoRiverBasin2011-2015-CULReport-508-UCRO.pdf` | https://www.usbr.gov/uc/DocLibrary/Reports/ConsumptiveUsesLosses/20191000-ProvisionalUpperColoradoRiverBasin2011-2015-CULReport-508-UCRO.pdf | 2011-2015 | p9 (Summary), p23 (UC-1) | Provisional, not recalculated |
| `20220214-ProvisionalUpperColoradoRiverBasin2016-2020-CULReport-508-UCRO.pdf` | https://www.usbr.gov/uc/DocLibrary/Reports/ConsumptiveUsesLosses/20220214-ProvisionalUpperColoradoRiverBasin2016-2020-CULReport-508-UCRO.pdf | 2016-2020 | p3 (Summary), p20 (UC-1) | Provisional, not recalculated |
| `uc-ucrb-provisionalconsumptiveusesandlosses-2021-2025-508-20251200.pdf` | https://www.usbr.gov/uc/DocLibrary/Reports/ConsumptiveUsesLosses/uc-ucrb-provisionalconsumptiveusesandlosses-2021-2025-508-20251200.pdf | 2021-2024 (2025 is blank) | p6 (Summary), p22 (UC-1) | Provisional. Uses the recalculated methods and matches the xlsx release exactly. |
| `20251201-UpperColoradoCUL1971-2025_v24.5_MajorTribSummary-DataSummariesFigures.xlsx` | https://www.usbr.gov/uc/DocLibrary/Reports/ConsumptiveUsesLosses/20251201-UpperColoradoCUL1971-2025_v24.5_MajorTribSummary-DataSummariesFigures.xlsx | 2001-2024 | Summary sheet, rows 6, 8, 12, 13, 17, 18, 20, 23-27 | **Recalculated Upper System 1971-2024 data release (preferred).** It is linked under "Consumptive Uses and Loss Reports and Data" on https://www.usbr.gov/uc/DocLibrary/reports.html. |
| (not retrieved) `v24.5_CUL_ResultsCU.xlsx` | Linked from the same page, but hosted at bor.colorado.edu/public_web/DataTransfer/CULdevlp/2024UCRSCUL/ | none | none | The same-origin fetch returned 404 because the file is on another host. The Summary workbook covers what we need. |
| `LC_1971-2024_CUL_Data.xlsx` | https://www.usbr.gov/lc/region/g4000/4200Rpts/CULReport/1971-2024%20Lower%20Colorado%20River%20System%20CUL%20Data.xlsx | 2001-2024 | Total_Lower_System, Mainstream, Mainstream_Reservoirs, Mexico | **Recalculated Lower System 1971-2024 data release (preferred).** The GUIDE sheet says 2021-2024 are provisional. Linked from https://www.usbr.gov/lc/region/g4000/wtracct.html. |
| `LC_1971-2005_Recalculated_CUL_Report.pdf` | https://usbr.gov/lc/region/g4000/4200Rpts/CULReport/1971-2005%20Lower%20Colorado%20River%20System%20Recalculated%20CUL%20Report.pdf | 2001-2005 | p11 (Data Summary, scanned page with OCR text), p27 (LC-1) | Superseded by the 1971-2024 release. The summary rows passed every sum check and the 2001 row was checked visually. |
| (none exists) 2006-2015 recalculated Lower report | none | none | none | The `CULReport/` directory listing returns 403. The wtracct.html page lists no 2006-2015 recalculated report, only the 1971-2024 data xlsx, which covers those years. |
| `Decree_2014.pdf` through `Decree_2024.pdf` | https://www.usbr.gov/lc/region/g4000/4200Rpts/DecreeRpt/{YEAR}/{YEAR}.pdf | 2014-2024 | Table 1 / summary page: p10 (2014-2019), p12 (2020), p11 (2021, 2022, 2024), p13 (2023) | We parsed AZ, CA and NV consumptive use and every Mexico line. 2014-2015 use the same summary layout, so they are included alongside the requested 2016-2024. |
| `Decree_2001.pdf` through `Decree_2013.pdf` | 2001 and 2002: `.../DecreeRpt/2001DecreeRpt.pdf` and `2002DecreeRpt.pdf` (the `{YEAR}/{YEAR}.pdf` pattern returns 404 for those years); 2003-2013 follow the pattern | none | none | Downloaded but not parsed. Their layout differs, and the LC data release (which cites these reports) covers the years. |

## Border flow sources

Reclamation's "Lower Colorado River Stream Flow Records" (https://www.usbr.gov/lc/region/g4000/PubStreamFlow/index.html; files `LCRStreamFlowRecords2008.pdf` to `2018.pdf` and `LCRStreamFlowRecordsforCY2019.pdf` to `2024.pdf`) were downloaded and checked. **They contain no NIB, Morelos or SIB station.** The Blythe Hydrographic Office gages stop at Martinez Lake, above Imperial Dam. The files for 2002-2007 return 404 and are not on the listing page. All border values therefore come from the IBWC annual Colorado River salinity reports, listed at https://www.ibwc.gov/reports-studies/ (Salinity section):

| Local file (`raw_pdfs/ibwc/`) | URL path on www.ibwc.gov | Years | Page |
|---|---|---|---|
| `Annual_CO_Salinity_Report-2002.pdf`, `-2003.pdf` | /wp-content/uploads/2023/06/Annual_CO_Salinity_Report-{2002,2003}.pdf | 2002, 2003 | p2. These are scanned pages: we ran OCR and then confirmed the numbers by eye on the rendered page. |
| `Annual_CO_Salinity_Report-2004.pdf` to `-2008.pdf` | /wp-content/uploads/2023/06/Annual_CO_Salinity_Report-{YEAR}.pdf | 2004-2008 | Table 1 page |
| `Annual_Salinity_Report_2009.pdf` to `_2011.pdf`, `_2012_1.pdf`, `_2013.pdf` | /wp-content/uploads/2023/06/... | 2009-2013 | Table 1 page (2013 checked by eye) |
| `2014_19_ColoradoRiver_SalinityRpt.pdf` | /wp-content/uploads/2023/06/2014_19_ColoradoRiver_SalinityRpt.pdf | 2014-2019, and the 2014 pulse flow | Table 1, and the "2014 Pulse Flow" text |
| `2020-2023SalinityReport.pdf` | /wp-content/uploads/2026/03/2020-2023SalinityReport.pdf | 2020-2023 | Table 3 |
| `2024SalinityReport.pdf` | /wp-content/uploads/2026/03/2024SalinityReport.pdf | 2024, plus the Appendix A history for 2002-2024 (Table 6 SIB, Table 8 bypass drain) | Table 3, Appendix A |

The URL `https://www.ibwc.gov/wp-content/uploads/2023/06/Annual_Salinity_Report_YYYY.pdf` works only for 2009-2013. Earlier years use `Annual_CO_Salinity_Report-YYYY.pdf`, and 2014 onward are multi-year reports. We found no "Western Water Bulletin" link on ibwc.gov.

**Definitions (important).** IBWC's "actual deliveries at NIB" is a computed treaty-delivery figure, not the raw gage 09-5220.00. Before 2014 it is NIB gage + Cooper Wasteway + Tijuana. Under Minute 323 it is NIB + Cooper + Tijuana + ICMA created + Wellton-Mohawk drain diversions - ICMA delivered. The raw NIB gage volume is printed only for 2004 and 2005 (in tcm, in a footnote). We included those two years, converted at 1 af = 1.2334818 tcm. "Other water arriving in the limitrophe" is already inside the NIB+SIB volumes, so it must not be added to them. No source gives a measured annual flow passing Morelos Dam into the river channel. The closest series are SIB deliveries (which include the limitrophe), other water in the limitrophe, and the 2014 pulse flow.

## Method seams

1. **Upper Basin: original vs recalculated.** The original reports (2001-05 system, 2006-10 final, 2011-15 and 2016-20 provisional) differ from the Dec-2025 recalculated release by -520 to +339 kaf/yr. The largest gaps are 2013 (-520), 2015 (+339), 2002 (-315) and 2005 (+264). The state split also shifts, for example Wyoming at 341-460 kaf/yr originally against 492-727 kaf/yr recalculated (2001-2020). The 2021-25 report already uses the recalculated method. The summary file uses the recalculated series throughout.
2. **Upper evaporation method.** The older reports used average historical evaporation rates. The 2021-25 report and the recalculated release use reservoir-specific rates. For example, recalculated Lake Powell evaporation for 2023 is 250 kaf.
3. **Lower Basin.** The 2001-05 system report's "mainstream reservoir evaporation and channel losses" (1,240 kaf in 2001) is not comparable with the recalculated reservoir evaporation (1,085 kaf). The 1971-2005 recalculated PDF and the 1971-2024 xlsx agree for 2001-2005 within 0.5 kaf (rounding). The xlsx marks 2021-2024 as provisional.
4. **Mexico.** The data-release treaty column is physical delivery. It includes Minute 319 deferred-water delivery in 2014 (105,068 af) and drops below 1.5 MAF when Mexico defers water or takes Minute 323 reductions (2024: 1,318 kaf physical against 1,450 kaf "in satisfaction" in the accounting). The Decree "Accountable Deliveries" and IBWC "total" lines follow different conventions, and all are kept in the long files.
5. **Decree vs LC data release.** Arizona and California match within 1-495 af. Nevada mainstream in the release is 322-964 af/yr higher than in the Decree reports. Mexico treaty deliveries match exactly.

## Verification failures (all recorded, none "fixed")

- 2011-15 Upper report: the Summary table gives 2014 reservoir evaporation as 424 kaf, but Table UC-1 says 442.6 kaf. The printed 2011-15 averages are also inconsistent with the annual values (Colorado average printed as 1,956 against a computed 2,084). Both are errors in the source, and the recalculated value (442.6) agrees with UC-1.
- LC data release: the Mainstream sheet and Total_Lower_System disagree by 14 af (AZ 2020), 46 af (CA 2020) and 156 af (NV 2024). Monthly sums differ from the annual totals by up to 279 af (AZ agriculture 2019).
- 1971-2005 LC recalculated summary: the printed "Total Lower Colorado River System and Mexico" column excludes "To Mexico in Excess of Treaty" (footnote 5 on the page). With that definition, every check passes.
- IBWC 2013: the printed NIB 1,624,656 tcm converts to 1,317,130 af, not the printed 1,316,598 af, and the printed total matches the tcm-based value. We kept the af value as printed and flagged it.
- IBWC 2009: the total is 60 af less than NIB+SIB.
- IBWC 2014: NIB+SIB comes to 1,581,209 af against a printed total of 1,532,150 af. This is the pulse-flow year, and IBWC says 2014 binational data are not yet official.
- IBWC 2020-2024: the printed "Mexican allocation" is not NIB+SIB because Minute 323 adjustments are handled differently. We expected these mismatches and kept the values.
- IBWC Appendix A Table 6 (SIB history): the 2002 value (123,162 af) equals the 2002 "other waters" figure, and the 2003 value equals the 2003 bypass-drain value. The annual-report text gives 117,290 and 132,352 af. Both years are flagged as suspect in the notes.

## Visual spot checks (rendered pages viewed)

- `LC_1971-2005_Recalculated_CUL_Report.pdf` p11, 2001 row: 2,688 / 2,251 / 4,939 / 5,169 / 293 / 191 / 484 / 1,085 / 11,817 / 1,500 / 104 / 201 / 13,421. Matches.
- `Decree_2019.pdf` p10: AZ 2,491,707; CA 3,840,686; NV 233,996; total 6,566,389; Mexico satisfaction 1,463,062; excess 39,676. Matches.
- `20191000-...2011-2015...pdf` p9: Summary 2014 reservoir evaporation printed as 424. Confirms the source inconsistency.
- IBWC 2002 and 2003 p2 (OCR) and 2013 p4 (Table 1). Match.

## Gaps

- The Reclamation Stream Flow Records have no border stations in any year, and there are no files for 2002-2007.
- Raw NIB gage annual volume exists only for 2004-2005.
- The 2004 IBWC Table 1 has no separate SIB "actual" value, so the Appendix A history value is used for that year.
- The Upper 2025 column is blank in the source.
- Lower tributary use is reported only in the recalculated releases and the 2001-05 report, not in the Decree reports.
