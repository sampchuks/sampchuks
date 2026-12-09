# Data Dictionary

## 1. Overview

This document defines the variables, units, and data conventions used in the historical solar radiation and sunshine climatology project.

The project uses two observational datasets: Gunn-Bellani solarimeter readings and Campbell-Stokes sunshine-duration records.

## 2. Gunn-Bellani Solarimeter Dataset

| Variable | Description | Unit |
|---|---|---|
| date | Date of observation | YYYY-MM-DD |
| year | Calendar year | Year |
| month | Calendar month | 1–12 |
| day | Day of month | 1–31 |
| gunn_bellani_mm | Gunn-Bellani solarimeter reading | mm water equivalent |
| source_id | Identifier for the original source record | Text |
| qc_flag | Quality-control classification | Text |

## 3. Campbell-Stokes Dataset

| Variable | Description | Unit |
|---|---|---|
| date | Date of observation | YYYY-MM-DD |
| year | Calendar year | Year |
| month | Calendar month | 1–12 |
| day | Day of month | 1–31 |
| sunshine_hours | Recorded bright sunshine duration | Hours |
| source_id | Identifier for the original source record | Text |
| qc_flag | Quality-control classification | Text |

## 4. Data Conventions

- Dates should use the ISO 8601 format: YYYY-MM-DD.
- Original measurements must retain their recorded units.
- Missing observations must remain distinguishable from measured zero values.
- Conflicting source submissions must be retained and traceable.
- Quality-control flags must not silently overwrite original measurements.
- Derived variables and summaries must be documented separately from source observations.

## 5. Important Measurement Limitation

Gunn-Bellani readings in millimeters of water equivalent must not be interpreted as calibrated global solar irradiance in MJ m⁻² day⁻¹ or W m⁻² without a validated calibration relationship.

Campbell-Stokes sunshine duration is a separate observational variable and must remain expressed in hours.
