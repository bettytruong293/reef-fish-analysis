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
- pyarrow will not install (no ready-made version for Windows ARM), so Parquet
  is not available. Using pickle (.pkl) for processed files instead.
- pandas 3 installed: use .loc for assignments, because chained assignment
  no longer changes the original table

**First look at the data (Excel sample)**
- Excel shows survey_id in scientific notation (9.1E+08), which risks rounding IDs.
  Decision: never save the CSV from Excel; always load in Python with dtype=str.
- Excel displays dates ambiguously (8/1/2016). The raw survey_date is
  YYYY-MM-DD, so the raw text is used.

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
- 5 survey programs in the data, including RLS (Reef Life Survey) and ATRC (e.g. Maria Island, Tasmania, from 1992). To check in quality checks whether methods differ between programs.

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
- data/processed/reef_fish_typed.pkl: shape (1923846, 30). Notebook 02 loads from this.

--- 

## To check next
- Which other countries are in the data
- Missing values in each column (null rates)
- Confirm survey_latitude / survey_longitude are empty across the whole file
- Programs (5) and method codes: what each means, rows per value, and whether methods are comparable across programs
- How many sites were surveyed in 5+ different years (decides whether Q2 works)
- Which non-fish phyla are present, and whether to exclude them

