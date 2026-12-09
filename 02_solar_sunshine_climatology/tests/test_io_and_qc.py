
import pandas as pd

from solar_sunshine.io import read_annual_wide_csv
from solar_sunshine.quality_control import add_qc_flags, annual_coverage


def test_non_leap_feb29_is_flagged(tmp_path):
    frame = pd.DataFrame({
        "Select Year": [2021],
        "January 1": [1.0],
        "February 29": [2.0],
        "March 1": [3.0],
    })
    path = tmp_path / "sample.csv"
    frame.to_csv(path, index=False)
    result = read_annual_wide_csv(path, "solar", "mm")
    feb29 = result[result["day"] == 29].iloc[0]
    assert not feb29["valid_calendar_date"]
    assert pd.isna(feb29["date"])
    assert feb29["value"] == 2.0


def test_zero_is_not_missing(tmp_path):
    frame = pd.DataFrame({
        "Select Year": [2020],
        "January 1": [0.0],
        "January 2": [1.0]
    })
    path = tmp_path / "sample.csv"
    frame.to_csv(path, index=False)
    result = add_qc_flags(read_annual_wide_csv(path, "sunshine", "hours"))
    zero = result[result["value"] == 0].iloc[0]
    assert zero["qc_status"] == "observed"
    assert bool(zero["is_zero"])
    assert not pd.isna(zero["value"])


def test_duplicate_year_rows_are_preserved(tmp_path):
    frame = pd.DataFrame({
        "Select Year": [2007, 2007],
        "January 1": [1.0, 2.0],
    })
    path = tmp_path / "sample.csv"
    frame.to_csv(path, index=False)
    result = read_annual_wide_csv(path, "solar", "mm")
    assert result["year"].nunique() == 1
    assert result["source_row"].nunique() == 2
    assert result["value"].tolist() == [1.0, 2.0]
