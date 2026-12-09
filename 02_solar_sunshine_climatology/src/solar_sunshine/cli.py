"""Command-line interface for historical solar and sunshine analysis."""

from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd

from solar_sunshine.io import (
    read_observations,
    read_wide_observations,
)
from solar_sunshine.quality_control import (
    flag_observations,
    summarize_quality_control,
)
from solar_sunshine.analysis import (
    monthly_climatology,
    annual_summary,
    annual_coverage,
    linear_trend,
)
from solar_sunshine.plots import (
    plot_monthly_climatology,
    plot_annual_series,
    plot_annual_trend,
    plot_annual_coverage,
)


def build_parser():
    """Configure command-line arguments."""
    parser = argparse.ArgumentParser(
        description=(
            "Quality control and climatological analysis "
            "of historical solar and sunshine observations."
        )
    )

    parser.add_argument(
        "input",
        type=Path,
        help="Path to the input CSV file.",
    )

    parser.add_argument(
        "--output",
        type=Path,
        default=Path("results"),
        help="Directory for output tables and figures.",
    )

    parser.add_argument(
        "--wide",
        action="store_true",
        help="Read a wide-format CSV instead of long-format data.",
    )

    parser.add_argument(
        "--date-column",
        default="date",
        help="Name of the observation date column.",
    )

    parser.add_argument(
        "--value-column",
        default="value",
        help="Name of the measurement column in long-format data.",
    )

    parser.add_argument(
        "--variable-column",
        default="variable",
        help="Name of the variable identifier column.",
    )

    parser.add_argument(
        "--source-column",
        default=None,
        help="Optional column identifying station or data source.",
    )

    parser.add_argument(
        "--expected-observations",
        type=int,
        default=365,
        help="Expected annual observation count (default: 365).",
    )

    return parser


def run_analysis(args):
    """Execute the complete analysis workflow."""

    args.output.mkdir(parents=True, exist_ok=True)

    tables_dir = args.output / "tables"
    figures_dir = args.output / "figures"

    tables_dir.mkdir(parents=True, exist_ok=True)
    figures_dir.mkdir(parents=True, exist_ok=True)

    # Step 1: Read observations.
    if args.wide:
        data = read_wide_observations(
            args.input,
            date_column=args.date_column,
        )
    else:
        data = read_observations(
            args.input,
            date_column=args.date_column,
            value_column=args.value_column,
            variable_column=args.variable_column,
        )

    date_col = args.date_column
    value_col = args.value_column if not args.wide else "value"
    variable_col = args.variable_column if not args.wide else "variable"

    print(f"Loaded {len(data)} observation records.")

    # Step 2: Quality control.
    qc_data = flag_observations(
        data,
        date_column=date_col,
        value_column=value_col,
        variable_column=variable_col,
        source_column=args.source_column,
    )

    qc_data.to_csv(
        tables_dir / "quality_control_records.csv",
        index=False,
    )

    qc_summary = summarize_quality_control(qc_data)

    qc_summary.to_csv(
        tables_dir / "quality_control_summary.csv",
        index=False,
    )

    print("Quality-control assessment completed.")

    # Step 3: Analyse each measured variable separately.
    for variable in sorted(qc_data[variable_col].dropna().unique()):

        print(f"\nAnalysing variable: {variable}")

        variable_data = qc_data.loc[
            qc_data[variable_col] == variable
        ].copy()

        # Retain original observations; exclude invalid dates and
        # missing/non-numeric values from numerical summaries.
        variable_data[value_col] = pd.to_numeric(
            variable_data[value_col],
            errors="coerce",
        )

        valid_data = variable_data.loc[
            variable_data[date_col].notna()
            & variable_data[value_col].notna()
        ].copy()

        if valid_data.empty:
            print(f"No valid numerical observations for {variable}.")
            continue

        safe_name = "".join(
            character if character.isalnum() or character in "-_"
            else "_"
            for character in str(variable)
        )

        # Step 4: Monthly climatology.
        monthly = monthly_climatology(
            valid_data,
            date_col=date_col,
            value_col=value_col,
        )

        monthly.to_csv(
            tables_dir / f"{safe_name}_monthly_climatology.csv"
        )

        plot_monthly_climatology(
            monthly.reset_index(),
            variable_name=str(variable),
            output_path=figures_dir / f"{safe_name}_monthly.png",
        )

        # Step 5: Annual summaries.
        annual = annual_summary(
            valid_data,
            date_col=date_col,
            value_col=value_col,
        )

        annual.to_csv(
            tables_dir / f"{safe_name}_annual_summary.csv"
        )

        annual_frame = annual.reset_index()

        plot_annual_series(
            annual_frame,
            variable_name=str(variable),
            output_path=figures_dir / f"{safe_name}_annual.png",
        )

        # Step 6: Annual coverage.
        coverage = annual_coverage(
            valid_data,
            date_col=date_col,
            value_col=value_col,
            expected_observations=args.expected_observations,
            group_cols=(
                [args.source_column]
                if args.source_column
                else None
            ),
        )

        coverage.to_csv(
            tables_dir / f"{safe_name}_annual_coverage.csv",
            index=False,
        )

        plot_annual_coverage(
            coverage,
            output_path=figures_dir / f"{safe_name}_coverage.png",
        )

        # Step 7: Descriptive linear trend.
        try:
            trend = linear_trend(
                annual_frame,
                year_col="year",
                value_col="mean",
            )

            pd.DataFrame([trend]).to_csv(
                tables_dir / f"{safe_name}_trend.csv",
                index=False,
            )

            plot_annual_trend(
                annual_frame,
                slope_per_year=trend["slope_per_year"],
                variable_name=str(variable),
                output_path=figures_dir / f"{safe_name}_trend.png",
            )

            print(
                "Trend slope: "
                f"{trend['slope_per_year']:.6f} "
                "measurement units per year."
            )

        except ValueError as error:
            print(f"Trend analysis skipped: {error}")

        print(f"Completed analysis for {variable}.")

    print("\nAnalysis workflow completed.")
    print(f"Output directory: {args.output.resolve()}")


def main():
    """Run the command-line application."""
    parser = build_parser()
    args = parser.parse_args()

    if args.expected_observations <= 0:
        parser.error("--expected-observations must be positive.")

    try:
        run_analysis(args)
    except (FileNotFoundError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
