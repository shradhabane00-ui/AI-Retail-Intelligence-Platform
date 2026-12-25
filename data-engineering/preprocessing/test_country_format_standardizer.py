
import pandas as pd

from country_format_standardizer import (
    detect_currency,
    standardize_numeric_value,
    standardize_numeric_series,
    standardize_currency
)


def test_us_number_format():
    result = standardize_numeric_value(
        "1,250.50",
        decimal_separator=".",
        thousands_separator=","
    )

    assert result == 1250.50


def test_european_number_format():
    result = standardize_numeric_value(
        "1.250,50",
        decimal_separator=",",
        thousands_separator="."
    )

    assert result == 1250.50


def test_indian_number_format():
    result = standardize_numeric_value(
        "12,50,000.75",
        decimal_separator=".",
        thousands_separator=","
    )

    assert result == 1250000.75


def test_currency_detection():
    assert detect_currency("₹1,500") == "INR"
    assert detect_currency("$200") == "USD"
    assert detect_currency("€300") == "EUR"
    assert detect_currency("£400") == "GBP"


def test_numeric_series_standardization():
    series = pd.Series(
        ["1,000.50", "2,000.75", "invalid"],
        name="Sales"
    )

    result, report = standardize_numeric_series(series)

    assert result.iloc[0] == 1000.50
    assert result.iloc[1] == 2000.75
    assert pd.isna(result.iloc[2])
    assert report["conversion_failures"] == 1


def test_currency_standardization():
    series = pd.Series(
        ["₹1,500.50", "$200.00", "€300.00"],
        name="Amount"
    )

    amounts, currencies = standardize_currency(series)

    assert amounts.iloc[0] == 1500.50
    assert amounts.iloc[1] == 200.00
    assert currencies.tolist() == ["INR", "USD", "EUR"]


if __name__ == "__main__":
    test_us_number_format()
    test_european_number_format()
    test_indian_number_format()
    test_currency_detection()
    test_numeric_series_standardization()
    test_currency_standardization()

    print("All country format standardization tests passed!")
