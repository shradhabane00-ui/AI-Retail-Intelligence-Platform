# Data Preprocessing and Standardization Engine

## 1. Overview

The Data Preprocessing and Standardization Engine is responsible for converting raw, inconsistent datasets into clean, standardized and validated datasets.

It supports retail datasets from different companies and countries, allowing downstream analytics and machine learning modules to work with consistent data.

The engine uses configurable preprocessing rules and preserves the original uploaded dataset.

## 2. Architecture and Execution Flow

The preprocessing workflow follows this sequence:

1. Receive the uploaded dataset.
2. Standardize data types.
3. Standardize dates and timestamps.
4. Standardize numeric formats.
5. Apply text-cleaning rules.
6. Detect and handle missing values.
7. Detect duplicates and apply user-approved decisions.
8. Validate data quality.
9. Generate a processing report.
10. Return the cleaned dataset.

## 3. Implemented Modules

### 3.1 Data Type Standardizer

File: `data_type_standardizer.py`

Responsibilities:
- Convert columns into configured data types.
- Support string, integer, float, datetime and boolean types.
- Identify conversion failures.
- Generate conversion reports.

### 3.2 Missing Value Handler

File: `missing_value_handler.py`

Responsibilities:
- Detect missing values.
- Calculate missing-value percentages.
- Support mean, median and mode imputation.
- Support constant-value replacement.
- Support configurable row removal.
- Generate handling reports.

### 3.3 Duplicate Handler

File: `duplicate_handler.py`

Responsibilities:
- Detect fully duplicated records.
- Detect duplicates using business-key columns.
- Identify identical and conflicting duplicate groups.
- Generate duplicate review reports.
- Apply user-approved duplicate decisions.
- Maintain an audit log of decisions.

Exact duplicates can be removed after approval. Records with conflicting details are retained for manual review.

### 3.4 Date Standardizer

File: `date_standardizer.py`

Responsibilities:
- Convert date values into datetime format.
- Support configurable day-first parsing.
- Identify invalid dates.
- Format dates using ISO 8601 representation.
- Support timezone localization and conversion.

### 3.5 Country Format Standardizer

File: `country_format_standardizer.py`

Responsibilities:
- Standardize Indian, US and European numeric formats.
- Handle different decimal and thousands separators.
- Detect INR, USD, EUR and GBP currency symbols.
- Separate numeric amounts from detected currency codes.
- Report numeric conversion failures.

Currency conversion between currencies is not currently implemented.

### 3.6 Data Cleaning Rules

File: `data_cleaning_rules.py`

Responsibilities:
- Remove leading and trailing spaces.
- Standardize text casing.
- Replace empty strings with missing values.
- Remove special characters when configured.
- Apply column-specific cleaning rules.
- Generate cleaning reports.

### 3.7 Data Quality Validator

File: `data_quality_validator.py`

Responsibilities:
- Validate required columns.
- Check missing-value thresholds.
- Validate expected data types.
- Validate numeric