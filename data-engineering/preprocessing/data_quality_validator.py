
import pandas as pd


def validate_required_columns(df, required_columns):
    """Check whether required columns exist."""

    missing_columns = [
        column for column in required_columns
        if column not in df.columns
    ]

    return {
        "check": "Required Columns",
        "status": "PASS" if not missing_columns else "FAIL",
        "missing_columns": missing_columns
    }


def validate_missing_threshold(df, threshold=20):
    """
    Check missing-value percentage for every column.

    Threshold is expressed as a percentage.
    """

    results = {}

    for column in df.columns:
        missing_percentage = (
            df[column].isna().mean() * 100
            if len(df) > 0 else 0
        )

        results[column] = {
            "missing_percentage": round(
                missing_percentage, 2
            ),
            "status": (
                "PASS"
                if missing_percentage <= threshold
                else "FAIL"
            )
        }

    return {
        "check": "Missing Value Threshold",
        "status": (
            "PASS"
            if all(
                item["status"] == "PASS"
                for item in results.values()
            )
            else "FAIL"
        ),
        "details": results
    }


def validate_data_types(df, expected_types):
    """Validate column data types."""

    results = {}

    for column, expected_type in expected_types.items():

        if column not in df.columns:
            results[column] = {
                "expected": expected_type,
                "actual": None,
                "status": "FAIL",
                "reason": "Column not found"
            }
            continue

        actual_type = str(df[column].dtype)

        if expected_type == "integer":
            valid = pd.api.types.is_integer_dtype(
                df[column]
            )

        elif expected_type == "float":
            valid = pd.api.types.is_numeric_dtype(
                df[column]
            ) and not pd.api.types.is_integer_dtype(
                df[column]
            )

        elif expected_type == "string":
            valid = (
                pd.api.types.is_string_dtype(df[column])
                or pd.api.types.is_object_dtype(df[column])
            )

        elif expected_type == "datetime":
            valid = pd.api.types.is_datetime64_any_dtype(
                df[column]
            )

        elif expected_type == "boolean":
            valid = pd.api.types.is_bool_dtype(df[column])

        else:
            raise ValueError(
                f"Unsupported expected type: {expected_type}"
            )

        results[column] = {
            "expected": expected_type,
            "actual": actual_type,
            "status": "PASS" if valid else "FAIL"
        }

    return {
        "check": "Data Type Validation",
        "status": (
            "PASS"
            if all(
                item["status"] == "PASS"
                for item in results.values()
            )
            else "FAIL"
        ),
        "details": results
    }


def validate_numeric_ranges(df, range_rules):
    """Validate minimum and maximum numeric values."""

    results = {}

    for column, limits in range_rules.items():

        if column not in df.columns:
            results[column] = {
                "status": "FAIL",
                "reason": "Column not found"
            }
            continue

        if not pd.api.types.is_numeric_dtype(df[column]):
            results[column] = {
                "status": "FAIL",
                "reason": "Column is not numeric"
            }
            continue

        minimum = limits.get("min")
        maximum = limits.get("max")

        invalid_mask = pd.Series(
            False, index=df.index
        )

        if minimum is not None:
            invalid_mask |= df[column] < minimum

        if maximum is not None:
            invalid_mask |= df[column] > maximum

        results[column] = {
            "invalid_count": int(invalid_mask.sum()),
            "status": (
                "PASS"
                if not invalid_mask.any()
                else "FAIL"
            )
        }

    return {
        "check": "Numeric Range Validation",
        "status": (
            "PASS"
            if all(
                item["status"] == "PASS"
                for item in results.values()
            )
            else "FAIL"
        ),
        "details": results
    }


def validate_duplicates(df, key_columns=None):
    """Check for duplicate records."""

    if key_columns:
        missing_columns = [
            column for column in key_columns
            if column not in df.columns
        ]

        if missing_columns:
            return {
                "check": "Duplicate Validation",
                "status": "FAIL",
                "reason": f"Columns not found: {missing_columns}"
            }

        duplicate_count = int(
            df.duplicated(
                subset=key_columns
            ).sum()
        )

    else:
        duplicate_count = int(
            df.duplicated().sum()
        )

    return {
        "check": "Duplicate Validation",
        "status": (
            "PASS" if duplicate_count == 0 else "FAIL"
        ),
        "duplicate_count": duplicate_count
    }


def validate_custom_rule(df, column, rule):
    """
    Apply a custom business validation rule.

    The rule must be a function that accepts a Series
    and returns a Boolean Series.
    """

    if column not in df.columns:
        raise ValueError(f"Column '{column}' not found.")

    result = rule(df[column])

    if not isinstance(result, pd.Series):
        raise TypeError("Custom rule must return a pandas Series.")

    if not result.index.equals(df.index):
        raise ValueError(
            "Custom rule result must have the same index as the input."
        )

    if result.isna().any():
        raise ValueError(
            "Custom rule must return only True or False values."
        )

    if not pd.api.types.is_bool_dtype(result):
        raise TypeError(
            "Custom rule must return Boolean values."
        )

    failed_count = int((~result).sum())

    return {
        "check": f"Custom Rule: {column}",
        "status": "PASS" if failed_count == 0 else "FAIL",
        "failed_count": failed_count
    }


def generate_quality_report(validation_results):
    """Generate an overall data-quality report."""

    passed = sum(
        result["status"] == "PASS"
        for result in validation_results
    )

    failed = sum(
        result["status"] == "FAIL"
        for result in validation_results
    )

    return {
        "overall_status": (
            "PASS" if failed == 0 else "FAIL"
        ),
        "total_checks": len(validation_results),
        "passed_checks": passed,
        "failed_checks": failed,
        "checks": validation_results
    }
