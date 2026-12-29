# Australian Reef Fish: Where, How Much, and Is It Changing?

A Python analysis of 34 years of diver surveys on Australian reefs (1992 to 2026), using the IMOS Reef Life Survey dataset. It answers four questions: where reef fish biomass is highest, whether it is changing over time, whether big fish are declining, and what a diver can expect to see around the country.

## Key findings

1. **Fish biomass is about 10 times higher on warm northern reefs than in the cool south.** Median biomass per survey is 51.6 kg in the Torres Strait and Northern Great Barrier Reef, against 5.2 kg in Bassian (Victoria and Tasmania). Biomass generally falls from the tropical north and subtropical east to the south, a pattern consistent with water temperature (not measured in this dataset).
2. **No state shows a significant decline in fish biomass at long-term sites.** Tasmania (+16% per decade over 33 years, p = 0.001) and Victoria (+26% per decade, p = 0.008) show significant increases. New South Wales and Western Australia are stable. South Australia shows a borderline decline (p = 0.050, 13 years) that needs more data to confirm.
3. **Big fish (30 cm and over) are not declining in any state.** In New South Wales, the share of biomass from big fish rose by 2.6 percentage points per decade (p = 0.005), even though total biomass was stable: the mix shifted towards larger fish.
4. **For divers, variety and sharks peak in different places.** The Torres Strait and Northern Great Barrier Reef have a median of 62 fish species per dive, against 7 in Bassian. But the best chance of seeing a shark or ray is on the subtropical east coast: 51% of dives at Tweed-Moreton (Gold Coast to Byron Bay) and 47% at Manning-Hawkesbury (central NSW coast). At Tweed-Moreton, most records are wobbegongs and grey nurse sharks.
5. **Lord Howe and Norfolk Islands are home to 21 of the 35 fish seen regularly in only one region**, led by the doubleheader wrasse (seen on 478 dives, all there).

## Questions

| # | Question | Notebook |
|---|---|---|
| Q1 | Where are the most fish (biomass per survey), by ecoregion? | [04](notebooks/04_q1_where_most_fish.ipynb) |
| Q2 | Is fish biomass changing over time at the same sites? | [05](notebooks/05_q2_trends.ipynb) |
| Q3 | Are big fish (30 cm and over) declining? | [06](notebooks/06_q3_big_fish.ipynb) |
| Q4 | A data-driven dive guide: variety, shark and ray chances, signature fish, and the best sites near Melbourne | [07](notebooks/07_q4_dive_guide.ipynb) |

## Q1: Where are the most fish?

![Median fish biomass per survey by ecoregion](outputs/figures/q1_biomass_by_ecoregion.png)

- Highest medians: Gulf of Papua 90.3 kg (only 44 surveys), Tweed-Moreton 66.0 kg, Arnhem Coast 53.6 kg, Torres Strait and Northern Great Barrier Reef 51.6 kg
- Lowest: Western Bassian 5.1 kg and Bassian 5.2 kg (10,060 surveys, the most reliable estimate)
- Tweed-Moreton is classed as temperate but ranks second, so the pattern is a north to south gradient rather than a simple tropical/temperate split
- This reflects natural geography, not reef health. Health is assessed in Q2 as change over time at the same sites.

![Median biomass by site](outputs/figures/q1_site_map.png)

## Q2: Is fish biomass changing?

![Relative biomass at long-term sites by state](outputs/figures/q2_trends_by_state.png)

| State | Change per decade | p-value | Verdict |
|---|---|---|---|
| Tasmania | +0.16 | 0.001 | Significant increase (33 years) |
| Victoria | +0.26 | 0.008 | Significant increase |
| New South Wales | +0.06 | 0.162 | Stable |
| Western Australia | +0.08 | 0.166 | Stable |
| South Australia | -0.18 | 0.050 | Borderline decline (13 years) |
| Queensland | -0.16 | 0.294 | No clear trend (11 years) |

Change is in relative biomass, where 1.0 is a typical year for each site, so +0.16 means about 16% of a typical year per decade. Even significant trends explain only about 30% of year-to-year variation (r² ≈ 0.3).

## Q3: Are big fish declining?

![Big fish share at long-term sites by state](outputs/figures/q3_big_fish_by_state.png)

- On a typical survey, 34% of fish biomass comes from fish 30 cm and over
- New South Wales: +2.6 percentage points per decade (p = 0.005), the only significant trend
- Tasmania and Victoria move in cycles rather than a steady trend (Tasmania peaked at +19 points in 2020). Their biomass increases in Q2 were not matched by a steady rise in the big fish share.
- No state shows a decline

## Q4: A dive guide to Australian reefs (2016 to 2025)

![Variety and shark and ray chances by ecoregion](outputs/figures/q4_dive_guide_by_region.png)

- **Most variety:** Torres Strait and Northern Great Barrier Reef (62 species per dive), Exmouth to Broome (53.5), Central and Southern Great Barrier Reef (53)
- **Best shark and ray chances:** Tweed-Moreton (51% of dives) and Manning-Hawkesbury (47%), compared with 11.5% on the Central and Southern Great Barrier Reef
- **Signature fish:** 35 species were seen regularly (20+ dives) in only one ecoregion. Lord Howe and Norfolk Islands have 21 of them, including the doubleheader (478 dives) and Norfolk cardinalfish (424). Others include the bluelined hulafish in south-west WA (277 dives).
- **Best sites near Melbourne:** Beware Reef in East Gippsland is the richest in Victoria (31 and 27 species per dive at its two sites), about 5 hours' drive from Melbourne, then a boat trip. Port Phillip Bay and Mornington Peninsula sites (Blairgowrie Breakwater, Popes Eye, the P.S. Ozone wreck), about 1 to 1.5 hours away, match Wilsons Promontory (about 3 hours) at 16 to 17 species per dive.

![Top 10 Victorian dive sites](outputs/figures/q4_top_victorian_sites.png)

## Data

- **Source:** IMOS National Reef Monitoring Network, Global reef fish abundance and biomass (Reef Life Survey and partners), via the [AODN portal](https://portal.aodn.org.au/details/b273fafa-03d6-4fc2-9acf-39d8c06581e5?tab=summary)
- **Size:** 1,923,846 rows across two CSV files (708 MB), 59 countries, 1992 to September 2026
- **Scope:** Australia only, after cleaning: 1,549,127 rows, 31,267 surveys, 2,797 sites
- **Not included in this repo** because of size. Download the data from the link above and place the CSV files in `data/raw/`.

**Citation:** Reef Life Survey (RLS); Institute for Marine and Antarctic Studies (IMAS); Parks Victoria; Department of Primary Industries (DPI), New South Wales Government; Parks and Wildlife Tasmania; Department for Environment and Water (DEWNR), South Australia; Integrated Marine Observing System (IMOS), 2026, IMOS - National Reef Monitoring Network - Global reef fish abundance and biomass, accessed December 2026.

## Method

1. **Load and profile** ([notebook 01](notebooks/01_load_and_profile.ipynb)): combined two files split by date, converted types with zero failures, and cut memory use from 2,161 MB to 441 MB using categories
2. **Quality checks** ([notebook 02](notebooks/02_quality_checks.ipynb)): missing values, survey programs and methods, non-fish animals, duplicates, impossible values, survey effort by state and year, and long-term sites
3. **Cleaning** ([notebook 03](notebooks/03_cleaning.ipynb)): applied each rule separately with a row-count log. After limiting to Australia, quality rules removed 3,172 rows (0.2%).
4. **Analysis** (notebooks 04 to 07): summed each survey to one row, compared medians rather than means (a few huge schools skew averages), and tested trends with linear regression

Every decision and its reason is recorded in [notes.md](notes.md).

### Problems found and how they were handled

- **Changing survey sites created false trends.** Victoria's median biomass jumped from 4.7 kg (2006, 46 sites) to 25.6 kg (2008, 9 sites). Trends therefore use only the 502 sites surveyed in 5+ years, compare each site with its own typical level (relative biomass), and require at least 10 sites per state and year.
- **Uneven survey effort.** Tasmania has records from 1992, but Queensland only has regular surveys from 2015, so trends are analysed by state rather than nationally.
- **Counting rows instead of species.** A first version showed up to 495 species on one dive. Checking that survey showed 495 rows but 103 species, because each species appears once per size class and transect side. Counts were corrected to unique species.
- **Inconsistent labels.** Bony fish appear under three class names in the source data, so a single fish group column was created during cleaning.

## Limitations

- The data shows what changed, not why (for example, protection, water temperature or fishing)
- Biomass is estimated from fish length, not weighed
- Short records (Queensland, South Australia) give weak evidence for trends, and a straight-line test can miss cycles
- Six states were tested, so a single borderline result should be treated with caution
- Survey dives follow a fixed 50 m transect, so a recreational dive may see more or less
- "Only found in one region" means within this dataset, not necessarily worldwide

## Repository structure

```
data/raw/            raw CSV files (not in repo)
data/processed/      cleaned files created by the notebooks (not in repo)
notebooks/           01 to 07, run in order
outputs/figures/     charts used in this README
outputs/maps/        interactive site map (download and open in a browser)
src/helpers.py       reusable profile function
notes.md             decision log
requirements.txt     Python packages
```

## How to run

1. Download the data from the AODN link above into `data/raw/`
2. Create a virtual environment and install packages: `pip install -r requirements.txt`
3. Run the notebooks in order, 01 to 07

## Tools

Python (pandas, NumPy, matplotlib, folium, SciPy), Jupyter, Git and GitHub

## Author

Betty Truong, Melbourne | [LinkedIn](https://www.linkedin.com/in/betty-truong-553bbb192/) | [Portfolio](https://bit.ly/4n1sM0K) | [GitHub](https://github.com/bettytruong293)