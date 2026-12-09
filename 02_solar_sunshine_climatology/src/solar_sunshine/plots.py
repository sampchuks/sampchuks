
"""Publication-quality visualizations for solar and sunshine climatology."""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


def _save_figure(fig, output_path=None, dpi=300):
    """Save a figure when an output path is supplied."""
    if output_path is not None:
        path = Path(output_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        fig.savefig(path, dpi=dpi, bbox_inches="tight")


def plot_monthly_climatology(
    data,
    month_col="month",
    value_col="mean",
    variable_name="Observation",
    unit="",
    output_path=None,
):
    """Plot monthly climatological means with standard deviation."""
    required = {month_col, value_col}
    if not required.issubset(data.columns):
        raise ValueError(f"Required columns: {sorted(required)}")

    frame = data.copy().sort_values(month_col)

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(frame[month_col], frame[value_col], marker="o")

    if "standard_deviation" in frame.columns:
        ax.fill_between(
            frame[month_col],
            frame[value_col] - frame["standard_deviation"],
            frame[value_col] + frame["standard_deviation"],
            alpha=0.2,
        )

    ax.set(
        xlabel="Month",
        ylabel=f"{variable_name} ({unit})" if unit else variable_name,
        title=f"Monthly Climatology of {variable_name}",
        xticks=range(1, 13),
    )
    ax.grid(True, alpha=0.3)
    fig.tight_layout()
    _save_figure(fig, output_path)
    return fig, ax


def plot_annual_series(
    data,
    year_col="year",
    value_col="mean",
    variable_name="Observation",
    unit="",
    output_path=None,
):
    """Plot annual means as a time series."""
    required = {year_col, value_col}
    if not required.issubset(data.columns):
        raise ValueError(f"Required columns: {sorted(required)}")

    frame = data.sort_values(year_col)

    fig, ax = plt.subplots(figsize=(11, 5))
    ax.plot(frame[year_col], frame[value_col], marker="o", markersize=3)

    ax.set(
        xlabel="Year",
        ylabel=f"{variable_name} ({unit})" if unit else variable_name,
        title=f"Annual Variation in {variable_name}",
    )
    ax.grid(True, alpha=0.3)
    fig.tight_layout()
    _save_figure(fig, output_path)
    return fig, ax


def plot_annual_trend(
    data,
    year_col="year",
    value_col="mean",
    slope_per_year=None,
    variable_name="Observation",
    unit="",
    output_path=None,
):
    """Plot annual values and an optional supplied linear trend."""
    required = {year_col, value_col}
    if not required.issubset(data.columns):
        raise ValueError(f"Required columns: {sorted(required)}")

    frame = data[[year_col, value_col]].dropna().sort_values(year_col)

    if frame.empty:
        raise ValueError("No valid annual observations are available.")

    fig, ax = plt.subplots(figsize=(11, 5))
    ax.scatter(frame[year_col], frame[value_col], label="Annual observations")

    if slope_per_year is not None:
        if len(frame) < 2:
            raise ValueError("At least two observations are needed for a trend line.")

        intercept = (
            frame[value_col].mean()
            - slope_per_year * frame[year_col].mean()
        )
        fitted = intercept + slope_per_year * frame[year_col]
        ax.plot(frame[year_col], fitted, label="Supplied linear trend")

    ax.set(
        xlabel="Year",
        ylabel=f"{variable_name} ({unit})" if unit else variable_name,
        title=f"Long-term Trend in {variable_name}",
    )
    ax.legend()
    ax.grid(True, alpha=0.3)
    fig.tight_layout()
    _save_figure(fig, output_path)
    return fig, ax


def plot_annual_coverage(
    data,
    year_col="year",
    coverage_col="coverage_percent",
    output_path=None,
):
    """Plot annual data completeness as a percentage."""
    required = {year_col, coverage_col}
    if not required.issubset(data.columns):
        raise ValueError(f"Required columns: {sorted(required)}")

    frame = data.sort_values(year_col)

    fig, ax = plt.subplots(figsize=(11, 5))
    ax.bar(frame[year_col], frame[coverage_col])

    ax.set(
        xlabel="Year",
        ylabel="Data coverage (%)",
        title="Annual Observation Coverage",
        ylim=(0, 105),
    )
    ax.grid(axis="y", alpha=0.3)
    fig.tight_layout()
    _save_figure(fig, output_path)
    return fig, ax


def plot_solar_sunshine_relationship(
    solar,
    sunshine,
    date_col="date",
    solar_col="value",
    sunshine_col="value",
    solar_unit="mm water equivalent",
    sunshine_unit="hours",
    output_path=None,
):
    """Plot matched solarimeter and sunshine-duration observations.

    Requires one observation per date in each input. Duplicate dates are
    rejected rather than averaged or selected implicitly.
    """
    solar_data = solar[[date_col, solar_col]].copy()
    sunshine_data = sunshine[[date_col, sunshine_col]].copy()

    solar_data[date_col] = pd.to_datetime(
        solar_data[date_col], errors="coerce"
    )
    sunshine_data[date_col] = pd.to_datetime(
        sunshine_data[date_col], errors="coerce"
    )

    if solar_data[date_col].isna().any():
        raise ValueError("Solar data contain invalid dates.")
    if sunshine_data[date_col].isna().any():
        raise ValueError("Sunshine data contain invalid dates.")

    if solar_data[date_col].duplicated().any():
        raise ValueError("Solar data contain duplicate dates.")
    if sunshine_data[date_col].duplicated().any():
        raise ValueError("Sunshine data contain duplicate dates.")

    paired = solar_data.merge(
        sunshine_data,
        on=date_col,
        how="inner",
        validate="one_to_one",
    ).dropna(subset=[solar_col, sunshine_col])

    if paired.empty:
        raise ValueError("No matched observations are available.")

    fig, ax = plt.subplots(figsize=(7, 6))
    ax.scatter(paired[solar_col], paired[sunshine_col], alpha=0.6)

    ax.set(
        xlabel=f"Gunn-Bellani reading ({solar_unit})",
        ylabel=f"Campbell-Stokes duration ({sunshine_unit})",
        title="Solarimeter Reading versus Sunshine Duration",
    )
    ax.grid(True, alpha=0.3)
    fig.tight_layout()
    _save_figure(fig, output_path)
    return fig, ax
