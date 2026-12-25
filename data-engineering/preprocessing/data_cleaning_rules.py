
import pandas as pd
import re


def clean_text_column(
    series,
    strip_spaces=True,
    lowercase=False,
    uppercase=False,
    replace_empty=True,
    remove_special_characters=False
):
    """
    Apply configurable text-cleaning rules to a column.

    Original Series is not modified.
    """

    cleaned = series.copy().astype("string")

    if strip_spaces:
        cleaned = cleaned.str.strip()

    if lowercase:
        cleaned = cleaned.str.lower()

    if uppercase:
        cleaned = cleaned.str.upper()

    if remove_special_characters:
        cleaned = cleaned.str.replace(
            r"[^a-zA-Z0-9\s]",
            "",
            regex=True
        )

    if replace_empty:
        cleaned = cleaned.replace("", pd.NA)

    return cleaned


def apply_cleaning_rules(df, rules):
    """
    Apply column-specific cleaning rules.

    Supported rules:
    - strip_spaces
    - lowercase
    - uppercase
    - replace_empty
    - remove_special_characters

    Original DataFrame is not modified.
    """

    cleaned_df = df.copy()
    cleaning_report = {}

    supported_rules = {
        "strip_spaces",
        "lowercase",
        "uppercase",
        "replace_empty",
        "remove_special_characters"
    }

    for column, column_rules in rules.items():

        if column not in cleaned_df.columns:
            raise ValueError(
                f"Column '{column}' not found."
            )

        unknown_rules = set(column_rules) - supported_rules

        if unknown_rules:
            raise ValueError(
                f"Unsupported cleaning rules: {unknown_rules}"
            )

        original = cleaned_df[column].copy()

        cleaned_df[column] = clean_text_column(
            original,
            **column_rules
        )

        changed_values = int(
            (
                original.astype("string").fillna("<NA>")
                != cleaned_df[column].fillna("<NA>")
            ).sum()
        )

        cleaning_report[column] = {
            "applied_rules": list(column_rules.keys()),
            "changed_values": changed_values,
            "original_missing": int(original.isna().sum()),
            "cleaned_missing": int(cleaned_df[column].isna().sum())
        }

    return cleaned_df, cleaning_report
