"""Reusable functions for my Toronto auto theft data story.

Each function is here because it is needed more than once: on both datasets,
on every new data release, or across multiple chapters of the story.
"""
from pathlib import Path
import pandas as pd


def count_repeats(df, columns):
    """Count rows whose values in `columns` appear more than once.

    Returns an integer count; 0 means one row per combination of `columns`.

    Used in: 01-explore, 02-clean (on both datasets), and load_releases.
    """
    return int(df.duplicated(subset=columns, keep=False).sum())


def load_releases(paths, key):
    """Read every CSV file in `paths`, stack them in order, and verify uniqueness on `key`.

    Returns a single combined DataFrame, or raises ValueError if `key` repeats across files.

    Used in: 01-explore and 02-clean
    """
    file_paths = [Path(path) for path in paths]
    if not file_paths:
        raise FileNotFoundError("No files found to load")
    
    frames = [pd.read_csv(path) for path in file_paths]
    combined = pd.concat(frames, ignore_index=True)
    repeats = count_repeats(combined, key)

    if repeats > 0:
        raise ValueError(f"{repeats} duplicate rows found on {key}")
    print(f"{len(file_paths)} file(s), {len(combined):,} rows")
    
    return combined


def unmatched(left, right, on):
    """Return sorted values of `on` in `left` that have no matching row in `right`.

    Returns a sorted list of unmatched key values (ignoring missing values).

    Used in: 02-clean, to check both sides of the neighbourhood join.
    """
    right_keys = set(right[on].dropna())
    left_keys = left[on].dropna().unique()
    return sorted(v for v in left_keys if v not in right_keys)


def per_1000(counts, population):
    """Calculate an incident rate per 1,000 residents.

    Returns a pandas Series of rates per 1,000 people.

    Used in: 02-clean
    """
    return counts / population * 1000


def ranked_bars(ax, values, title, xlabel, ylabel="Neighbourhood"):
    """Draw `values` (a pandas Series) as horizontal bars on `ax`, largest at the top.

    Returns the matplotlib Axes object with title and axis labels applied.

    Used in: 03-story (Chapter 3 fair rate comparison).
    From: my Assignment 2 report Q2 horizontal bar chart, parameterized for reuse.
    """
    ordered = values.sort_values()
    ax.barh(ordered.index.astype(str), ordered.values, color="#3b6998")
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.grid(axis="x", alpha=0.3)
    return ax


def key_numbers(thefts, hoods, top_n, hotspot_name):
    """Return the main numbers quoted in 03-story as one labelled Series.

    Used in: 03-story (Key numbers cell) before and after adding fresh data.
    """
    first_year = int(thefts["occ_year"].min())
    last_year = int(thefts["occ_year"].max())
    by_year = thefts.groupby("occ_year").size()

    # Chapter 1: Top 10 share in 2016 vs 2023
    top_names = hoods.sort_values("total_thefts", ascending=False).head(top_n)["neighbourhood_name"]
    in_top = thefts["neighbourhood_name"].isin(top_names)
    share_2016 = round(in_top[thefts["occ_year"] == 2016].mean() * 100, 1)
    share_2023 = round(in_top[thefts["occ_year"] == 2023].mean() * 100, 1)

    # Chapter 2: Hotspot vs rest of Toronto
    whc = thefts[thefts["neighbourhood_name"] == hotspot_name]
    rest = thefts[thefts["neighbourhood_name"] != hotspot_name]
    whc_comm = round((whc["premises_type"] == "Commercial").mean() * 100, 1)
    rest_comm = round((rest["premises_type"] == "Commercial").mean() * 100, 1)
    whc_evening = round(whc["is_evening"].mean() * 100, 1)
    rest_evening = round(rest["is_evening"].mean() * 100, 1)

    # Chapter 3: Top 2 neighbourhoods by rate per 1,000 residents
    by_rate = hoods.sort_values("thefts_per_1000", ascending=False).reset_index(drop=True)
    first_hood = by_rate.iloc[0]
    second_hood = by_rate.iloc[1]

    return pd.Series({
        "years": f"{first_year} to {last_year}",
        "total thefts": len(thefts),
        "2016 thefts": int(by_year[2016]),
        "2023 peak thefts": int(by_year[2023]),
        "latest year thefts": f"{int(by_year[last_year])} ({last_year})",
        "top 10 share (2016 vs 2023)": f"{share_2016}% vs {share_2023}%",
        "hotspot raw thefts": f"{hotspot_name} ({len(whc)})",
        "commercial share (hotspot vs rest)": f"{whc_comm}% vs {rest_comm}%",
        "evening share (hotspot vs rest)": f"{whc_evening}% vs {rest_evening}%",
        "#1 rate per 1,000": f"{first_hood['neighbourhood_name']} ({first_hood['thefts_per_1000']})",
        "#2 rate per 1,000": f"{second_hood['neighbourhood_name']} ({second_hood['thefts_per_1000']})",
        "city median rate per 1,000": round(hoods["thefts_per_1000"].median(), 1),
    }, name="key number")
