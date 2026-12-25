
import pandas as pd

from data_cleaning_rules import (
    clean_text_column,
    apply_cleaning_rules
)


def test_strip_spaces():
    series = pd.Series([" India ", " UK ", " USA "])

    result = clean_text_column(series)

    assert result.tolist() == ["India", "UK", "USA"]


def test_lowercase():
    series = pd.Series(["INDIA", "United Kingdom"])

    result = clean_text_column(series, lowercase=True)

    assert result.tolist() == ["india", "united kingdom"]


def test_uppercase():
    series = pd.Series(["india", "uk"])

    result = clean_text_column(series, uppercase=True)

    assert result.tolist() == ["INDIA", "UK"]


def test_empty_string_handling():
    series = pd.Series(["India", "", "UK"])

    result = clean_text_column(series)

    assert pd.isna(result.iloc[1])


def test_special_character_removal():
    series = pd.Series(["India@123", "UK#456"])

    result = clean_text_column(
        series,
        remove_special_characters=True
    )

    assert result.tolist() == ["India123", "UK456"]


def test_column_specific_cleaning():
    df = pd.DataFrame({
        "Country": [" india ", " uk "],
        "Product": [" LAPTOP ", " MOUSE "]
    })

    rules = {
        "Country": {
            "strip_spaces": True,
            "uppercase": True
        },
        "Product": {
            "strip_spaces": True,
            "lowercase": True
        }
    }

    cleaned, report = apply_cleaning_rules(df, rules)

    assert cleaned["Country"].tolist() == ["INDIA", "UK"]
    assert cleaned["Product"].tolist() == ["laptop", "mouse"]
    assert "Country" in report


def test_original_data_preserved():
    df = pd.DataFrame({
        "Country": [" India ", " UK "]
    })

    original = df.copy()

    apply_cleaning_rules(
        df,
        {"Country": {"strip_spaces": True}}
    )

    pd.testing.assert_frame_equal(df, original)


if __name__ == "__main__":
    test_strip_spaces()
    test_lowercase()
    test_uppercase()
    test_empty_string_handling()
    test_special_character_removal()
    test_column_specific_cleaning()
    test_original_data_preserved()

    print("All data cleaning rules tests passed!")
