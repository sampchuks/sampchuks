# Methods

## 1. Study Design

This project applies a reproducible scientific computing workflow to historical Gunn-Bellani solarimeter readings and Campbell-Stokes sunshine-duration observations from a research weather station in southeastern Nigeria.

The analysis focuses on data quality, temporal coverage, seasonal variability, long-term behavior, and the relationship between the two observed variables.

## 2. Data Sources and Measurement Units

Two observational records are considered:

- Gunn-Bellani solarimeter: millimeters of water equivalent.
- Campbell-Stokes sunshine recorder: hours of bright sunshine.

The original measurement units will be preserved throughout data ingestion and analysis.

Gunn-Bellani readings will not be converted into energy units without a documented and appropriate calibration relationship.

## 3. Data Preservation

Original observations will be retained without overwriting or silently modifying source records.

Each observation should preserve its source identifier so that data preparation and quality-control decisions remain traceable.

Conflicting source submissions will be retained and investigated rather than arbitrarily averaged or discarded.

## 4. Data Quality Assessment

Quality-control procedures will assess:

- Missing and incomplete observations.
- Duplicate dates and records.
- Invalid dates and calendar inconsistencies.
- Unexpected or physically questionable values.
- Differences between conflicting source submissions.

Quality-control flags will identify questionable records without automatically deleting them.

## 5. Temporal Analysis

The analysis will examine:

- Daily and monthly distributions.
- Annual summaries.
- Seasonal patterns.
- Interannual variability.
- Long-term trends, where data coverage permits.

Completeness thresholds and exclusion criteria will be documented before interpreting long-term patterns.

## 6. Relationship Between Variables

The relationship between Gunn-Bellani readings and Campbell-Stokes sunshine duration will be investigated using appropriate descriptive and statistical methods.

Interpretation will account for missing observations, temporal coverage, measurement characteristics, and possible serial dependence.

## 7. Reproducibility

All data preparation, analysis, and visualization procedures will be implemented using Python.

The workflow will include automated tests and documented instructions so that the analysis can be reproduced.

## 8. Limitations

The project will distinguish instrument readings from calibrated solar irradiance measurements.

No photovoltaic energy-yield estimates will be made from these observations without the required calibration and supporting measurements.
