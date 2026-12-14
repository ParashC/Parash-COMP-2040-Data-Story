# Toronto Auto Theft: Hotspot Surge or Population Effect?

Toronto's 2016–2023 auto theft surge happened across the whole city rather than in a single neighbourhood, with the top 10 neighbourhoods making up almost one-fourth of all thefts each year. Even after adjusting for resident population, **West Humber-Clairville** still ranks #1 at **149.7 thefts per 1,000 residents** (**5,599** total thefts from 2014 to September 29, 2026), followed by smaller **Humber Summit** at **91.1 per 1,000 residents**.

![Top 10 Toronto neighbourhoods by auto theft rate per 1,000 residents, 2014 to 2026](figures/thefts-per-1000.png)

## Data

- **Auto Theft Open Data:** Toronto Police Service Open Data, *Auto Theft Open Data*, https://data.tps.ca/datasets/TorontoPS::auto-theft-open-data/about (downloaded November 16, 2026). One row is one reported motor vehicle theft (`event_unique_id`). Covers 74,543 thefts from January 1, 2014 to September 29, 2026 (`data/raw/thefts/auto_theft_2014_2025.csv` and `data/raw/thefts/auto_theft_2026.csv`). Open Government Licence - Toronto.
- **Neighbourhood Crime Rates Open Data:** Toronto Police Service Open Data, *Neighbourhood Crime Rates Open Data*, https://data.tps.ca/datasets/TorontoPS::neighbourhood-crime-rates-open-data/about (downloaded December 2026). One row is one official Toronto neighbourhood (`HOOD_158`, 158 rows in `data/raw/crime/Neighbourhood_Crime_Rates_Open_Data.csv`). Joins on `HOOD_158` (`hood_158`) to add `POPULATION_2025` and `Shape__Area`. Open Government Licence - Toronto.

## How to run it

Needs `pandas` and `matplotlib`. From `notebooks/`, select **Kernel > Restart & Run All** in order:

1. `01-explore.ipynb` (first look at the neighbourhood crime rates file and join keys)
2. `02-clean.ipynb` (writes `data/clean/thefts_clean.csv` and `data/clean/neighbourhoods.csv`)
3. `03-story.ipynb` (the 3-chapter story, `Key numbers` check, and `figures/thefts-per-1000.png`)

**Adding a new release:** place the new annual CSV in `data/raw/thefts/`, run `02-clean.ipynb` then `03-story.ipynb` with **Restart & Run All**, and compare the story against the `Key numbers` cell. Nothing else changes.

## Code that runs more than once (`notebooks/theft_tools.py`)

| Function | Why it's a function |
|---|---|
| `count_repeats` | Checks duplicate keys on both datasets, in `01-explore`, `02-clean`, and `load_releases` |
| `load_releases` | Stacks annual CSV releases in order and stops if any `event_unique_id` overlaps |
| `unmatched` | Checks both sides of the `hood_id` join in `02-clean` |
| `per_1000` | Calculates incident rates per 1,000 residents for fair neighbourhood comparisons |
| `ranked_bars` | Reused from my Assignment 2 horizontal bar chart to draw ranked bars in `03-story` and the README figure |
| `key_numbers` | Computes every number quoted in `03-story` in one place for before-and-after rerun checks |