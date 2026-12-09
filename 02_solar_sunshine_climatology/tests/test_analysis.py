
import pandas as pd

from solar_sunshine.analysis import correlation_statistics, trend_statistics


def test_perfect_positive_correlation():
    result = correlation_statistics(
        pd.Series([1, 2, 3, 4]),
        pd.Series([2, 4, 6, 8])
    )
    assert result["n"] == 4
    assert abs(result["pearson_r"] - 1.0) < 1e-12


def test_linear_trend_slope():
    frame = pd.DataFrame({
        "year": [2000, 2001, 2002, 2003],
        "mean": [1.0, 2.0, 3.0, 4.0]
    })
    result = trend_statistics(frame)
    assert result["n"] == 4
    assert abs(result["ols_slope_per_year"] - 1.0) < 1e-12
