
"""Input utilities for historical solar and sunshine observations."""

from pathlib import Path
import pandas as pd


def read_observations(
    file_path: str | Path,
    date_column: str = "date",
    value_column: str = "value",
    variable_column: str = "variable",
) -> pd.DataFrame:
    """Read observations from a CSV file and validate required columns."""
    path = Path(file_path)

    if not path.is_file():
        raise FileNotFoundError(f"Input file not found: {path}")

    data = pd.read_csv(path)

    required = {date_column, value_column, variable_column}
    missing = required.difference(data.columns)

    if missing:
        raise ValueError(
            f"Missing required columns: {', '.join(sorted(missing))}"
        )

    data = data.copy()
    data[date_column] = pd.to_datetime(
        data[date_column], errors="coerce"
    )
    data[value_column] = pd.to_numeric(
        data[value_column], errors="coerce"
    )

    return data


def read_wide_observations(
    file_path: str | Path,
    date_column: str = "date",
) -> pd.DataFrame:
    """Read a wide-format CSV and convert measurement columns to long format."""
    path = Path(file_path)

    if not path.is_file():
        raise FileNotFoundError(f"Input file not found: {path}")

    data = pd.read_csv(path)

    if date_column not in data.columns:
        raise ValueError(f"Missing date column: {date_column}")

    data = data.copy()
    data[date_column] = pd.to_datetime(
        data[date_column], errors="coerce"
    )

    measurement_columns = [
        column for column in data.columns if column != date_column
    ]

    if not measurement_columns:
        raise ValueError("No measurement columns were found.")

    long_data = data.melt(
        id_vars=[date_column],
        value_vars=measurement_columns,
        var_name="variable",
        value_name="value",
    )

    return long_data
