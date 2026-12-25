
import pandas as pd


def standardize_column_type(series, target_type):
    """
    Standardize a pandas Series to the requested data type.
    Returns the standardized Series and a conversion report.
    """

    original = series.copy()

    if target_type == "string":
        standardized = series.astype("string")

    elif target_type == "integer":
        standardized = pd.to_numeric(
            series, errors="coerce"
        ).astype("Int64")

    elif target_type == "float":
        standardized = pd.to_numeric(
            series, errors="coerce"
        ).astype("Float64")

    elif target_type == "datetime":
        standardized = pd.to_datetime(
            series, errors="coerce"
        )

    elif target_type == "boolean":
        standardized = series.astype("boolean")

    else:
        raise ValueError(
            f"Unsupported target type: {target_type}"
        )

    conversion_failures = (
        original.notna() & standardized.isna()
    ).sum()

    report = {
        "column": series.name,
        "target_type": target_type,
        "original_type": str(series.dtype),
        "standardized_type": str(standardized.dtype),
        "conversion_failures": int(conversion_failures)
    }

    return standardized, report
