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

