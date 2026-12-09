
"""Quality-control checks for historical solar and sunshine observations.

The functions in this module add diagnostic flags without deleting,
replacing, or silently modifying the original measurements.
"""

from collections.abc import Mapping

import pandas as pd


def flag_observations(
    data: pd.DataFrame,
    date_column: str = "date",
    value_column: str = "value",
    variable_column: str = "variable",
    source_column: str | None = None,
    valid_ranges: Mapping[str, tuple[float, float]] | None = None,
) -> pd.DataFrame:
    """Return a copy of the observations with quality-control flags.

    Parameters
    ----------
    data:
        Input observations in long format.
    date_column:
        Column containing observation dates.
    value_column:
        Column containing measured values.
    variable_column:
        Column identifying the measured variable.
    source_column:
        Optional column identifying the source or station.
        When supplied, duplicate checks are performed within source.
    valid_ranges:
        Optional variable-specific limits, expressed as
        {variable_name: (minimum, maximum)}. These limits must be
        justified by instrument documentation or domain knowledge.

    Returns
    -------
    pandas.DataFrame
        A copy of the input data with diagnostic Boolean columns.
        Original measurement values are preserved.
    """
    required = {date_column, value_column, variable_column}

    if source_column is not None:
        required.add(source_column)

    missing_columns = required.difference(data.columns)

    if missing_columns:
        raise ValueError(
            "Missing required columns: "
            + ", ".join(sorted(missing_columns))
        )

    result = data.copy()

    dates = pd.to_datetime(
        result[date_column], errors="coerce"
    )
    values = pd.to_numeric(
        result[value_column], errors="coerce"
    )

    result["qc_missing_date"] = dates.isna()
    result["qc_missing_value"] = result[value_column].isna()

    result["qc_invalid_numeric"] = (
        result[value_column].notna() & values.isna()
    )

    result["qc_negative_value"] = (
        values.notna() & values.lt(0)
    )

    duplicate_columns = [date_column, variable_column]

    if source_column is not None:
        duplicate_columns.insert(0, source_column)

    result["qc_duplicate"] = result.duplicated(
        subset=duplicate_columns,
        keep=False,
    )

    result["qc_outside_configured_range"] = False

    if valid_ranges is not None:
        for variable, limits in valid_ranges.items():
            minimum, maximum = limits

            if minimum > maximum:
                raise ValueError(
                    f"Invalid range for {variable}: "
                    "minimum exceeds maximum."
                )

            variable_mask = result[variable_column].eq(variable)

            outside_range = (
                values.lt(minimum) | values.gt(maximum)
            )

            result.loc[
                variable_mask & outside_range.fillna(False),
                "qc_outside_configured_range",
            ] = True

    flag_columns = [
        "qc_missing_date",
        "qc_missing_value",
        "qc_invalid_numeric",
        "qc_negative_value",
        "qc_duplicate",
        "qc_outside_configured_range",
    ]

    result["qc_flagged"] = result[flag_columns].any(axis=1)

    return result


def summarize_quality_control(
    data: pd.DataFrame,
) -> pd.DataFrame:
    """Summarize the number of records affected by each QC flag."""
    flag_columns = [
        column
        for column in data.columns
        if column.startswith("qc_")
        and column != "qc_flagged"
    ]

    if not flag_columns:
        raise ValueError(
            "No quality-control flags found. "
            "Run flag_observations first."
        )

    summary = pd.DataFrame({
        "check": flag_columns,
        "flagged_records": [
            int(data[column].sum()) for column in flag_columns
        ],
    })

    summary["percentage_of_records"] = (
        summary["flagged_records"] / len(data) * 100
        if len(data) > 0
        else 0.0
    )

    return summary
