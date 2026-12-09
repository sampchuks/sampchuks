
"""Climatological summaries and temporal analysis.

The module preserves the original measurement units:
- Gunn-Bellani: millimetres of water equivalent.
- Campbell-Stokes: sunshine duration in hours.

It does not convert either measurement into physical irradiance units.
"""

from __future__ import annotations

import numpy as np
import pandas as pd


def _validate_observations(
    data: pd.DataFrame,
    date_col: str = "date",
    value_col: str = "value",
) -> pd.DataFrame:
    """Return a validated copy of a date/value observation table."""
    required = {date_col, value_col}
    missing = required.difference(data.columns)

    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")

    result = data.copy()
    result[date_col] = pd.to_datetime(result[date_col], errors="coerce")
    result[value_col] = pd.to_numeric(result[value_col], errors="coerce")

    if result[date_col].isna().any():
        raise ValueError("Some observation dates could not be parsed.")

    return result


def monthly_climatology(
    data: pd.DataFrame,
    date_col: str = "date",
    value_col: str = "value",
) -> pd.DataFrame:
    """Calculate monthly observation count, mean, standard deviation and range."""
    frame = _validate_observations(data, date_col, value_col)
    frame["month"] = frame[date_col].dt.month

    result = (
        frame.groupby("month")[value_col]
        .agg(
            observations="count",
            mean="mean",
            standard_deviation="std",
            minimum="min",
            maximum="max",
        )
        .reindex(range(1, 13))
    )
    result.index.name = "month"
    return result


def annual_summary(
    data: pd.DataFrame,
    date_col: str = "date",
    value_col: str = "value",
) -> pd.DataFrame:
    """Calculate annual descriptive statistics without merging source records."""
    frame = _validate_observations(data, date_col, value_col)
    frame["year"] = frame[date_col].dt.year

    result = frame.groupby("year")[value_col].agg(
        observations="count",
        mean="mean",
        standard_deviation="std",
        minimum="min",
        maximum="max",
    )
    result.index.name = "year"
    return result


def annual_coverage(
    data: pd.DataFrame,
    date_col: str = "date",
    value_col: str = "value",
    expected_observations: int = 365,
    group_cols: list[str] | None = None,
) -> pd.DataFrame:
    """Estimate annual completeness against an explicit expected count.

    If group_cols is supplied, coverage is calculated separately for each
    source/station identifier and year. Duplicate source observations are
    retained in the count and are not silently deduplicated.
    """
    if expected_observations <= 0:
        raise ValueError("expected_observations must be positive.")

    frame = _validate_observations(data, date_col, value_col)
    frame["year"] = frame[date_col].dt.year

    keys = list(group_cols or []) + ["year"]
    result = frame.groupby(keys, dropna=False)[value_col].agg(
        available_observations="count"
    ).reset_index()

    result["expected_observations"] = expected_observations
    result["coverage_percent"] = (
        result["available_observations"]
        / expected_observations
        * 100
    )
    result["coverage_percent"] = result["coverage_percent"].clip(upper=100)

    return result


def linear_trend(
    data: pd.DataFrame,
    year_col: str = "year",
    value_col: str = "mean",
) -> dict[str, float | int]:
    """Estimate a descriptive ordinary least-squares linear trend.

    The slope is expressed in the original measurement unit per year.
    This function does not account for serial correlation or missing-data
    mechanisms and should not be interpreted as a causal estimate.
    """
    required = {year_col, value_col}
    missing = required.difference(data.columns)

    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")

    frame = data[[year_col, value_col]].copy()
    frame[year_col] = pd.to_numeric(frame[year_col], errors="coerce")
    frame[value_col] = pd.to_numeric(frame[value_col], errors="coerce")
    frame = frame.dropna()

    if len(frame) < 3:
        raise ValueError("At least three valid annual observations are required.")

    if frame[year_col].nunique() != len(frame):
        raise ValueError("Years must be unique before trend estimation.")

    slope, intercept = np.polyfit(
        frame[year_col].to_numpy(dtype=float),
        frame[value_col].to_numpy(dtype=float),
        1,
    )

    fitted = slope * frame[year_col] + intercept
    residual_sum = ((frame[value_col] - fitted) ** 2).sum()
    total_sum = ((frame[value_col] - frame[value_col].mean()) ** 2).sum()

    r_squared = (
        1.0 - residual_sum / total_sum
        if total_sum > 0
        else float("nan")
    )

    return {
        "n_years": int(len(frame)),
        "slope_per_year": float(slope),
        "intercept": float(intercept),
        "r_squared": float(r_squared),
    }


def paired_correlation(
    solar: pd.DataFrame,
    sunshine: pd.DataFrame,
    date_col: str = "date",
    solar_col: str = "value",
    sunshine_col: str = "value",
) -> dict[str, float | int]:
    """Calculate Pearson correlation for matched observation dates.

    Each input must contain at most one record per date. Resolve duplicate
    dates through documented source-level decisions before calling this
    function. No implicit averaging or record selection is performed.
    """
    solar_frame = _validate_observations(solar, date_col, solar_col)
    sunshine_frame = _validate_observations(
        sunshine, date_col, sunshine_col
    )

    if solar_frame[date_col].duplicated().any():
        raise ValueError("Solar data contain duplicate dates.")

    if sunshine_frame[date_col].duplicated().any():
        raise ValueError("Sunshine data contain duplicate dates.")

    paired = solar_frame[[date_col, solar_col]].merge(
        sunshine_frame[[date_col, sunshine_col]],
        on=date_col,
        how="inner",
        validate="one_to_one",
    ).dropna()

    if len(paired) < 3:
        raise ValueError("At least three matched observations are required.")

    if (
        paired[solar_col].nunique() < 2
        or paired[sunshine_col].nunique() < 2
    ):
        raise ValueError("Both variables must have non-zero variance.")

    correlation = paired[solar_col].corr(
        paired[sunshine_col],
        method="pearson",
    )

    return {
        "paired_observations": int(len(paired)),
        "pearson_r": float(correlation),
    }
