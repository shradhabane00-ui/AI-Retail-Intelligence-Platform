
import pandas as pd

from data_type_standardizer import standardize_column_type
from date_standardizer import standardize_dates
from country_format_standardizer import standardize_numeric_series
from data_cleaning_rules import apply_cleaning_rules
from missing_value_handler import handle_missing_values
from duplicate_handler import (
    generate_duplicate_review,
    apply_duplicate_decisions
)
from data_quality_validator import (
    validate_required_columns,
    validate_missing_threshold,
    validate_data_types,
    validate_numeric_ranges,
    validate_duplicates,
    generate_quality_report
)


def run_preprocessing(df, config):
    """
    Run the configured preprocessing workflow.

    The original uploaded DataFrame is never modified.
    """

    if not isinstance(df, pd.DataFrame):
        raise TypeError("Input must be a pandas DataFrame.")

    cleaned_df = df.copy()
    processing_report = {}

    # 1. Data type standardization
    type_reports = {}

    for column, target_type in config.get(
        "data_types", {}
    ).items():

        if column not in cleaned_df.columns:
            raise ValueError(f"Column not found: {column}")

        cleaned_df[column], type_reports[column] = (
            standardize_column_type(
                cleaned_df[column],
                target_type
            )
        )

    processing_report["data_types"] = type_reports

    # 2. Date standardization
    date_reports = {}

    for column, options in config.get(
        "date_columns", {}
    ).items():

        if column not in cleaned_df.columns:
            raise ValueError(f"Column not found: {column}")

        cleaned_df[column], date_reports[column] = (
            standardize_dates(
                cleaned_df[column],
                dayfirst=options.get("dayfirst", False),
                date_format=options.get("date_format")
            )
        )

    processing_report["dates"] = date_reports

    # 3. Numeric standardization
    numeric_reports = {}

    for column, options in config.get(
        "numeric_columns", {}
    ).items():

        if column not in cleaned_df.columns:
            raise ValueError(f"Column not found: {column}")

        cleaned_df[column], numeric_reports[column] = (
            standardize_numeric_series(
                cleaned_df[column],
                decimal_separator=options.get(
                    "decimal_separator", "."
                ),
                thousands_separator=options.get(
                    "thousands_separator", ","
                )
            )
        )

    processing_report["numeric_formats"] = numeric_reports

    # 4. Text cleaning
    if config.get("text_cleaning"):
        cleaned_df, text_report = apply_cleaning_rules(
            cleaned_df,
            config["text_cleaning"]
        )

        processing_report["text_cleaning"] = text_report

    # 5. Missing-value handling
    if config.get("missing_strategies"):
        cleaned_df, missing_report = handle_missing_values(
            cleaned_df,
            config["missing_strategies"]
        )

        processing_report["missing_values"] = missing_report

    # 6. Duplicate review
    duplicate_keys = config.get("duplicate_key_columns")

    if duplicate_keys:
        review_items = generate_duplicate_review(
            cleaned_df,
            duplicate_keys
        )

        decisions = config.get("duplicate_decisions", {})

        cleaned_df, audit_log = apply_duplicate_decisions(
            cleaned_df,
            review_items,
            decisions
        )

        processing_report["duplicate_review"] = {
            "review_items": review_items,
            "audit_log": audit_log
        }

    # 7. Data-quality validation
    validation_results = []

    if "required_columns" in config:
        validation_results.append(
            validate_required_columns(
                cleaned_df,
                config["required_columns"]
            )
        )

    if "missing_threshold" in config:
        validation_results.append(
            validate_missing_threshold(
                cleaned_df,
                config["missing_threshold"]
            )
        )

    if "expected_types" in config:
        validation_results.append(
            validate_data_types(
                cleaned_df,
                config["expected_types"]
            )
        )

    if "numeric_ranges" in config:
        validation_results.append(
            validate_numeric_ranges(
                cleaned_df,
                config["numeric_ranges"]
            )
        )

    if config.get("validate_duplicates", False):
        validation_results.append(
            validate_duplicates(
                cleaned_df,
                config.get("validation_key_columns")
            )
        )

    processing_report["quality"] = generate_quality_report(
        validation_results
    )

    processing_report["row_summary"] = {
        "original_rows": len(df),
        "final_rows": len(cleaned_df),
        "rows_removed": len(df) - len(cleaned_df),
        "original_columns": len(df.columns),
        "final_columns": len(cleaned_df.columns)
    }

    return cleaned_df, processing_report
