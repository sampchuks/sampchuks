# Project 02: Historical Solar Radiation and Sunshine Climatology

## Overview

This project develops a reproducible scientific computing workflow for quality control, exploratory analysis, and climatological assessment of historical solar radiation and sunshine-duration observations.

The study uses historical meteorological observations from a research weather station in southeastern Nigeria. The records include:

- Gunn-Bellani solarimeter readings, recorded in millimeters of water equivalent.
- Campbell-Stokes sunshine duration, recorded in hours.

The project is designed to examine data availability, temporal variability, seasonal patterns, long-term behavior, and the relationship between the two observed variables.

## Research Objectives

1. Organize and audit the historical solar and sunshine records.
2. Assess data completeness and identify missing or questionable observations.
3. Examine monthly, seasonal, and annual climatological patterns.
4. Investigate long-term variability and trends where record coverage permits.
5. Assess the association between Gunn-Bellani readings and Campbell-Stokes sunshine duration.
6. Evaluate the sensitivity of findings to conflicting source records and data-quality decisions.

## Scientific Data Considerations

Gunn-Bellani readings are retained in their original millimeter water-equivalent units. They are not treated as calibrated global solar irradiance.

Campbell-Stokes observations are retained in hours of sunshine duration.

No conversion to MJ m-2 day-1 or W m-2 is assumed without a documented calibration relationship.

Conflicting source records are preserved for transparent investigation rather than silently averaged or discarded.

## Repository Structure

```text
02_solar_sunshine_climatology/
├── README.md
├── data/
│   ├── raw/
│   └── processed/
├── docs/
├── notebooks/
├── results/
│   ├── figures/
│   └── tables/
├── src/
│   └── solar_sunshine/
├── tests/
├── .github/
│   └── workflows/
├── pyproject.toml
└── CITATION.cff
