
import pandas as pd

from date_standardizer import (
    standardize_dates,
    format_dates_iso,
    standardize_timezone
)


def test_standard_date_conversion():
    dates = pd.Series(
        ["2026-12-25", "2026-12-26"],
        name="InvoiceDate"
    )

    result, report = standardize_dates(dates)

    assert pd.api.types.is_datetime64_any_dtype(result)
    assert report["valid_dates"] == 2
    assert report["invalid_dates"] == 0


def test_dayfirst_date_conversion():
    dates = pd.Series(
        ["25/12/2026", "26/12/2026"],
        name="InvoiceDate"
    )

    result, report = standardize_dates(
        dates, dayfirst=True
    )

    assert result.iloc[0] == pd.Timestamp("2026-12-25")
    assert report["valid_dates"] == 2


def test_invalid_date_detection():
    dates = pd.Series(
        ["2026-12-25", "invalid-date", None],
        name="InvoiceDate"
    )

    result, report = standardize_dates(dates)

    assert report["invalid_dates"] == 1
    assert report["missing_values"] == 1
    assert pd.isna(result.iloc[1])


def test_iso_formatting():
    dates = pd.Series(
        pd.to_datetime(["2026-12-25", "2026-12-26"])
    )

    result = format_dates_iso(dates)

    assert result.iloc[0] == "2026-12-25T00:00:00"


def test_timezone_localization():
    dates = pd.Series(
        pd.to_datetime([
            "2026-12-25 10:00:00",
            "2026-12-26 11:00:00"
        ])
    )

    result = standardize_timezone(
        dates, "Asia/Kolkata"
    )

    assert str(result.dt.tz) == "Asia/Kolkata"


def test_timezone_conversion():
    dates = pd.Series(
        pd.to_datetime([
            "2026-12-25 10:00:00"
        ]).tz_localize("UTC")
    )

    result = standardize_timezone(
        dates, "Asia/Kolkata"
    )

    assert str(result.dt.tz) == "Asia/Kolkata"
    assert result.iloc[0].hour == 15
    assert result.iloc[0].minute == 30


if __name__ == "__main__":
    test_standard_date_conversion()
    test_dayfirst_date_conversion()
    test_invalid_date_detection()
    test_iso_formatting()
    test_timezone_localization()
    test_timezone_conversion()

    print("All date standardization tests passed!")
