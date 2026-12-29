# Project Notes: Reef Fish Analysis

Decisions, data findings and issues, in the order they happened.

## Project scope

**Main question:** How healthy are the fish populations on Australia's reefs, and is that changing?

1. Where are the most fish (biomass per survey), by ecoregion?
2. Is biomass changing over time at the same sites?
3. Are big fish (30 cm+) declining?
4. (Optional) Which areas have the most species, and which families dominate?

**Tool choice:** Python only (pandas, matplotlib/seaborn, plotly, folium, scipy).
The SQL and Power BI skills are already shown in the vic fuel project, so this
project focuses on Python, statistics and visualisation.

---

## 2026-12-13: Setup

**Data source**
- IMOS National Reef Monitoring Network: Global reef fish abundance and biomass
  (Reef Life Survey and partners), downloaded from the AODN portal
- Dataset name: diver_reef_fish_abundance_biomass_qc
- Two CSV files: 329 MB and 379 MB
- Raw files kept in data/raw/ and never edited; excluded from GitHub via .gitignore

**Environment**
- Windows on ARM laptop, Python virtual environment (.venv)
- pyarrow will not install (no ready-made version for Windows ARM), so Parquet is not available. Using pickle (.pkl) for processed files instead.
- pandas 3 installed: use .loc for assignments, because chained assignment no longer changes the original table

**First look at the data (Excel sample)**
- Excel shows survey_id in scientific notation (9.1E+08), which risks rounding IDs. Decision: never save the CSV from Excel; always load in Python with dtype=str.
- Excel displays dates ambiguously (8/1/2016). The raw survey_date is YYYY-MM-DD, so the raw text is used.

---

## 2026-12-14: Loading and profiling (notebook 01)

**Columns**
- Dropped on load: geom (coded point location, duplicates latitude/longitude)
  and TIME (duplicates survey_date). 28 columns kept.
- survey_latitude and survey_longitude appear empty. Will use site latitude
  and longitude for maps. To confirm in quality checks.
- hour is empty for at least some older surveys (e.g. 1992). Not needed for the analysis.

**Row and survey counts**

| File | Rows | Surveys |
|---|---|---|
| A | 1,043,172 | 23,070 |
| B | 880,674 | 13,427 |
| Total | 1,923,846 | 36,497 |

- Surveys appearing in both files: 0. Safe to combine without double counting.
- File A's row count is just under Excel's 1,048,576-row limit, which may explain why the download was split into two files.

**How the files are split: by date, with no gap**

| File | Earliest survey | Latest survey |
|---|---|---|
| A | 1992-03-10 | 2016-07-31 |
| B | 2016-08-01 | 2026-09-13 |

- Combined coverage: 34 years, which supports the trend question.

**Countries**
- About 80% of rows are Australia (A: 847,028, B: 705,271, about 1.55 million total)
- The remaining ~20% come from 58 other countries (59 in total)
- Decision: keep all countries in the combined file; filter to Australia in the cleaning notebook, so the raw combined data stays complete.

**Programs**
- 5 survey programs in the data, including RLS (Reef Life Survey) and ATRC (e.g. Maria Island, Tasmania, from 1992). All 5 programs use method 1, so they are comparable (see 2026-12-15).

**Combining and type conversion**
- Combined both files into one table with a source_file column (A or B). 1,923,846 rows, matches A + B, so nothing was lost or duplicated.
- All 11 number columns converted with 0 failures, including visibility (stored as text in the schema, but all values are numeric).
- survey_date converted to real dates with 0 failures; added a year column (1992 to 2026).
- Final table: 30 columns (28 loaded + source_file + year)

**Categories**
- Converted 15 repetitive text columns to category: memory 2,161 MB to 441 MB (80% less)
- 59 countries, 5 programs, 4 phyla (fish are Chordata, so non-fish are present)
- 4,877 site codes but 4,849 site names: some sites share names, so use site_code as the site identifier

**Saved**
- data/processed/reef_fish_data.pkl: shape (1923846, 30). Notebook 02 loads from this.

## 2026-12-15: Quality checks (notebook 02)
Detailed findings are in notebook 02. Cleaning decisions:

1. Keep Australia only
2. Keep method 1 only (drops 527 method 10 rows, ATRC)
3. Keep fish only: Actinopterygii, Teleostei, Actinopteri, Elasmobranchii
   (drops 2,827 non-fish rows)
4. Drop the 196 exact duplicate rows; keep split records (survey sums combine them)
5. Drop the 1 row with total = 0
6. Treat visibility = 0 and depth = 0 as missing
7. Exclude size_class = 0 (653 rows) from the big-fish question only
8. Exclude missing biomass (~3,900 rows) from biomass totals only
9. Use site latitude / longitude, not survey_latitude / survey_longitude
10. Use site_code (not site_name) to identify sites
11. Survey effort is uneven, so compare averages per survey, never yearly totals
12. No national trend from 1992 (before ~2004 it is mostly Tasmania). Analyse
    trends by state, or from about 2006 for a multi-state view
13. Leave NT, Christmas Island and Other Territories out of state comparisons
    (too few surveys)
14. Exclude 2026 from yearly trends (partial year, data ends September)
15. Q2 uses only sites surveyed in 5+ different years (502 sites), so trends compare the same sites over time
16. Long-term trends for NSW, Tasmania, WA and Victoria; SA treated with caution; Queensland short-term only (no sites with 10+ years)
17. Ecoregions need at least 30 surveys to be compared (20 ecoregions qualify)

## 2026-12-21: Cleaning (notebook 03)
- Applied decisions 1 to 6 and 9. Log in notebook 03: 99.8% of Australian rows kept.
- Added fish_group (Bony fish / Sharks and rays) and long_term_site (502 sites).
- Saved data/processed/reef_fish_clean.pkl: shape (1549127, 29).


## 2026-12-22: Q1, biomass by ecoregion (notebook 04)

**Decisions**
17. Ecoregions need at least 30 surveys to be compared (20 ecoregions qualify)
18. Q1 uses median biomass per survey (sum of biomass per survey, in kg).
    Missing biomass is skipped automatically by the sum.

**Finding**
- Biomass per survey is about 10x higher on warm northern and subtropical reefs than in the cool south (e.g. Torres Strait / Northern GBR 51.6 kg vs Bassian 5.2 kg)
- Realm labels don't split cleanly: Tweed-Moreton is "temperate" but ranks 2nd. Biomass falls from north to south, consistent with water temperature (not measured).
- This is geography, not reef health. Health is assessed in Q2.

**Technical notes**
- 31,267 Australian surveys; 2,797 sites, grouped into 4 biomass bands for the map
- CARTO map tiles now need an API key, so the map uses Esri.WorldGrayCanvas
- Folium map displays inside the notebook; saved HTML also opens in a browser

**Outputs**
- outputs/figures/q1_biomass_by_ecoregion.png
- outputs/figures/q1_site_map.png
- outputs/maps/q1_site_biomass_map.html

## 2026-12-22: Q2, trends at long-term sites (notebook 05)
19. State-years need at least 10 sites (outliers in Victoria 2008 and 2025 had 9)
20. Trends use relative biomass: each site-year divided by that site's median
21. Trend test: linear regression per state; significant if p < 0.05
22. Q4 (dive guide) replaces the optional diversity question. "Only found in one region" requires a species to be seen in at least 20 surveys.

**Finding:** significant increases in Tasmania (+0.16/decade, p = 0.001) and Victoria
(+0.26/decade, p = 0.008); NSW and WA stable; SA borderline decline (p = 0.050);
Queensland unclear (11 years).

## 2026-12-23: Q3, big fish share (notebook 06)
23. Big fish = size_class 30 cm and over; 353 Australian rows with no size excluded
24. Big fish trend uses the difference from each site's median share (percentage points), not a ratio, because shares can be 0%

**Finding:** no state shows a decline in big fish. NSW big fish share rose
+2.6 points per decade (p = 0.005); Tasmania and Victoria move in cycles; others stable.

## 2026-12-24: Q4, dive guide (notebook 07)
- Variety: Torres Strait / Northern GBR highest (62 species per dive); Bassian lowest (7)
- Sharks and rays: Tweed-Moreton 51% (mostly wobbegongs and grey nurse sharks) and Manning-Hawkesbury 47% of dives
- 35 species seen regularly in only one region; 21 at Lord Howe and Norfolk Islands (top: doubleheader, 478 dives)
- Victoria: Beware Reef (East Gippsland) richest; Port Phillip Bay sites match Wilsons Promontory


--- 
