# Toronto Auto Theft: Hotspot Surge or Population Effect?

## Where the Story Starts

- In Assignment 2, analysis of Toronto Police Service auto theft records showed that annual thefts more than tripled from 2016 (3,235) to a peak in 2023 (11,260) before falling in 2024 and 2025.
- **West Humber-Clairville** recorded far more thefts than any other neighbourhood—nearly three times second-place York University Heights
- while evening and late-night hours (18:00 to 23:59) accounted for 44.3% of all thefts.

## The Bigger Question

**What drove Toronto's auto theft surge and West Humber-Clairville's extreme lead, and does it still rank highest once neighbourhoods are compared fairly per 1,000 residents?**

## Chapters

1. **Chapter 1: Was the 2016–2023 auto theft surge city-wide, or driven by top hotspot neighbourhoods?**

2. **Chapter 2: Which premises types and hours of the day explain the concentration in those top neighbourhoods?**

3. **Chapter 3: Which neighbourhoods have the highest auto theft rate per 1,000 residents once adjusted for population?** *(combines the related dataset)*

## Data

- **Auto Theft Open Data (earlier work, 2014–2025):** Toronto Police Service Open Data, *Auto Theft Open Data*, https://data.tps.ca/datasets/TorontoPS::auto-theft-open-data/about (downloaded November 16, 2026).
    - One row is one reported motor vehicle theft (`event_unique_id`). The 2014–2025 complete years are stored in `data/raw/thefts/auto_theft_2014_2025.csv`, while the original A2 file remains untouched in `earlier-work/assignment-2/`.

- **Neighbourhood Crime Rates Open Data (related dataset):** Toronto Police Service Open Data, *Neighbourhood Crime Rates Open Data*, https://data.tps.ca/datasets/TorontoPS::neighbourhood-crime-rates-open-data/about (downloaded December 2026).
    - One row is one official Toronto neighbourhood (`HOOD_158`, 158 rows total). Joins to the auto theft data on `HOOD_158` (`hood_158`) to provide `POPULATION_2025` for Chapter 3's per-capita theft rate.

- **Fresh data plan:** The 2026 auto theft records (4,983 rows through September 29, 2026) are held back outside the repository (`auto_theft_2026.csv`) and will be added to `data/raw/thefts/` later.