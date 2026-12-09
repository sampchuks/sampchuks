# Project Roadmap

## 1. Project Overview

This roadmap defines the development stages for the historical solar radiation and sunshine climatology project. The objective is to build a reproducible scientific computing workflow using historical Gunn-Bellani solarimeter and Campbell-Stokes sunshine-duration observations.

## 2. Development Phases

### Phase 1: Repository and Data Organization
- Establish a structured and documented GitHub repository.
- Define data directories and file-naming conventions.
- Document the original instruments, measurement units, and data limitations.
- Preserve original source records without undocumented modification.

### Phase 2: Data Ingestion and Quality Control
- Develop routines for importing historical observations.
- Standardize date formats and variable names.
- Identify missing, duplicate, invalid, and conflicting records.
- Preserve source identifiers and quality-control flags.
- Retain conflicting 2007 Gunn-Bellani submissions for separate sensitivity analysis.

### Phase 3: Exploratory Data Analysis
- Assess temporal coverage and data completeness.
- Examine monthly, seasonal, and annual distributions.
- Identify unusual observations and potential discontinuities.
- Visualize missing-data patterns and temporal variability.

### Phase 4: Climatological Analysis
- Calculate monthly and annual descriptive statistics.
- Examine seasonal patterns in both observational variables.
- Assess long-term variability and trends where record coverage permits.
- Investigate the empirical relationship between Gunn-Bellani readings and sunshine duration using overlapping observations.

### Phase 5: Robustness and Sensitivity Assessment
- Compare alternative treatments of conflicting source records.
- Evaluate the influence of missing observations and data-quality decisions.
- Document assumptions, limitations, and uncertainty.
- Avoid presenting unsupported conclusions as established findings.

### Phase 6: Reproducibility and Outputs
- Generate publication-quality figures and summary tables.
- Automate the analysis workflow.
- Add unit tests and continuous integration checks.
- Document software requirements and execution instructions.
- Maintain traceability from source observations to derived results.

## 3. Planned Deliverables

- Documented and quality-controlled data-processing workflow.
- Reproducible Python analysis package.
- Exploratory analysis notebook.
- Monthly and annual climatological summaries.
- Data completeness and quality-control reports.
- Figures and tables suitable for scientific interpretation.
- Technical documentation and project report.

## 4. Scientific Limitations

Gunn-Bellani readings will remain in their original millimeters of water-equivalent units unless a validated calibration relationship is established.

Campbell-Stokes sunshine duration will remain in hours. Neither variable will be treated as a substitute for calibrated global solar irradiance.

Photovoltaic energy-yield modelling is outside the scope of this project unless appropriate calibrated irradiance data become available.

## 5. Current Status

The repository structure and initial documentation are being established. Data ingestion, quality control, exploratory analysis, and validation remain subsequent development activities.

No final climatological findings are claimed until the original observations have been processed and independently checked.
