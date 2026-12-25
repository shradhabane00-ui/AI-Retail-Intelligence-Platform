
import pandas as pd


CURRENCY_SYMBOLS = {
    "₹": "INR",
    "$": "USD",
    "€": "EUR",
    "£": "GBP"
}


def detect_currency(value):
    """Detect currency from a currency symbol."""

    if pd.isna(value):
        return None

    value = str(value)

    for symbol, currency_code in CURRENCY_SYMBOLS.items():
        if symbol in value:
            return currency_code

    return None


def standardize_numeric_value(value, decimal_separator=".",
                              thousands_separator=","):
    """
    Convert country-specific numeric text into a number.

    Examples:
    1,250.50 -> 1250.50
    1.250,50 -> 1250.50
    """

    if pd.isna(value):
        return None

    value = str(value).strip()

    if not value:
        return None

    value = value.replace(" ", "")

    if thousands_separator:
        value = value.replace(thousands_separator, "")

    if decimal_separator != ".":
        value = value.replace(decimal_separator, ".")

    try:
        return float(value)
    except ValueError:
        return None


def standardize_numeric_series(
    series,
    decimal_separator=".",
    thousands_separator=","
):
    """Standardize an entire numeric column."""

    standardized = series.apply(
        lambda value: standardize_numeric_value(
            value,
            decimal_separator,
            thousands_separator
        )
    )

    result = pd.to_numeric(
        standardized,
        errors="coerce"
    ).astype("Float64")

    failures = int(
        (series.notna() & result.isna()).sum()
    )

    report = {
        "column": series.name,
        "total_values": len(series),
        "conversion_failures": failures,
        "standardized_type": str(result.dtype)
    }

    return result, report


def standardize_currency(series):
    """
    Detect currency symbols and extract numeric amounts.

    Returns amount values and detected currency codes separately.
    """

    currencies = series.apply(detect_currency)

    amounts = series.apply(
        lambda value: standardize_numeric_value(
            str(value).replace("₹", "")
                      .replace("$", "")
                      .replace("€", "")
                      .replace("£", ""),
            decimal_separator=".",
            thousands_separator=","
        ) if pd.notna(value) else None
    )

    amounts = pd.to_numeric(
        amounts,
        errors="coerce"
    ).astype("Float64")

    return amounts, currencies
