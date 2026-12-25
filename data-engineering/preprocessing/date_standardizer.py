
import pandas as pd


def standardize_dates(series, dayfirst=False, date_format=None):
    """
    Standardize date values into pandas datetime format.

    Supports:
    - Different date formats
    - Invalid date detection
    - Conversion failure reporting
    - Optional day-first parsing

    Original Series is not modified.
    """

    original = series.copy()

    standardized = pd.to_datetime(
        series,
        format=date_format,
        errors="coerce",
        dayfirst=dayfirst
    )

    conversion_failures = (
        original.notna() & standardized.isna()
    ).sum()

    report = {
        "column": series.name,
        "original_type": str(series.dtype),
        "standardized_type": str(standardized.dtype),
        "total_values": len(series),
        "valid_dates": int(standardized.notna().sum()),
        "missing_values": int(series.isna().sum()),
        "invalid_dates": int(conversion_failures),
        "dayfirst": dayfirst
    }

    return standardized, report


def format_dates_iso(series):
    """
    Convert standardized dates into ISO 8601 strings.
    Missing dates remain missing.
    """

    return series.dt.strftime("%Y-%m-%dT%H:%M:%S")


def standardize_timezone(series, timezone):
    """
    Standardize timezone-aware datetime values.

    Naive datetime values are localized to the supplied
    timezone. Existing timezone-aware values are converted.
    """

    if not pd.api.types.is_datetime64_any_dtype(series):
        raise TypeError("Input must contain datetime values.")

    if series.dt.tz is None:
        return series.dt.tz_localize(
            timezone,
            ambiguous="NaT",
            nonexistent="NaT"
        )

    return series.dt.tz_convert(timezone)
