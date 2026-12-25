
import pandas as pd

from missing_value_handler import (
    detect_missing_values,
    handle_missing_values
)


def test_missing_value_detection():
    df = pd.DataFrame({
        "Quantity": [10, None, 30, 40],
        "Country": ["India", "UK", None, "India"]
    })

    report = detect_missing_values(df)

    assert report["Quantity"]["missing_count"] == 1
    assert report["Quantity"]["missing_percentage"] == 25.0
    assert report["Country"]["missing_count"] == 1


def test_mean_handling():
    df = pd.DataFrame({
        "Quantity": [10, None, 30]
    })

    cleaned, report = handle_missing_values(
        df, {"Quantity": "mean"}
    )

    assert cleaned["Quantity"].isna().sum() == 0
    assert cleaned["Quantity"].iloc[1] == 20
    assert report["Quantity"]["handled"] == 1


def test_median_handling():
    df = pd.DataFrame({
        "Price": [10, None, 30]
    })

    cleaned, report = handle_missing_values(
        df, {"Price": "median"}
    )

    assert cleaned["Price"].iloc[1] == 20


def test_mode_handling():
    df = pd.DataFrame({
        "Country": ["India", None, "India", "UK"]
    })

    cleaned, report = handle_missing_values(
        df, {"Country": "mode"}
    )

    assert cleaned["Country"].isna().sum() == 0
    assert cleaned["Country"].iloc[1] == "India"


def test_constant_handling():
    df = pd.DataFrame({
        "Country": ["India", None, "UK"]
    })

    cleaned, report = handle_missing_values(
        df, {"Country": {"constant": "Unknown"}}
    )

    assert cleaned["Country"].iloc[1] == "Unknown"


def test_drop_handling():
    df = pd.DataFrame({
        "Quantity": [10, None, 30]
    })

    cleaned, report = handle_missing_values(
        df, {"Quantity": "drop"}
    )

    assert len(cleaned) == 2
    assert cleaned["Quantity"].isna().sum() == 0


def test_original_data_preserved():
    df = pd.DataFrame({
        "Quantity": [10, None, 30]
    })

    original = df.copy()

    handle_missing_values(df, {"Quantity": "mean"})

    pd.testing.assert_frame_equal(df, original)


if __name__ == "__main__":
    test_missing_value_detection()
    test_mean_handling()
    test_median_handling()
    test_mode_handling()
    test_constant_handling()
    test_drop_handling()
    test_original_data_preserved()

    print("All missing-value handling tests passed!")
