
import pandas as pd

from data_type_standardizer import standardize_column_type


def test_integer_conversion():
    series = pd.Series(["10", "20", "30"], name="Quantity")

    result, report = standardize_column_type(series, "integer")

    assert str(result.dtype) == "Int64"
    assert result.tolist() == [10, 20, 30]
    assert report["conversion_failures"] == 0


def test_float_conversion():
    series = pd.Series(["150.50", "200", "99.99"], name="Price")

    result, report = standardize_column_type(series, "float")

    assert result.dtype == "Float64"
    assert report["conversion_failures"] == 0


def test_datetime_conversion():
    series = pd.Series(
        ["2026-12-01", "2026-12-02"],
        name="InvoiceDate"
    )

    result, report = standardize_column_type(series, "datetime")

    assert pd.api.types.is_datetime64_any_dtype(result)
    assert report["conversion_failures"] == 0


def test_string_conversion():
    series = pd.Series([1001, 1002, 1003], name="Customer ID")

    result, report = standardize_column_type(series, "string")

    assert str(result.dtype) == "string"
    assert result.tolist() == ["1001", "1002", "1003"]


def test_invalid_integer_conversion():
    series = pd.Series(["10", "invalid", "30"], name="Quantity")

    result, report = standardize_column_type(series, "integer")

    assert pd.isna(result.iloc[1])
    assert report["conversion_failures"] == 1


if __name__ == "__main__":
    test_integer_conversion()
    test_float_conversion()
    test_datetime_conversion()
    test_string_conversion()
    test_invalid_integer_conversion()

    print("All data type standardization tests passed!")
