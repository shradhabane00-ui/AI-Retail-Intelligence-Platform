
import pandas as pd


def detect_missing_values(df):
    """
    Detect missing values in each column.
    Returns a detailed missing-value report.
    """

    report = {}

    total_rows = len(df)

    for column in df.columns:
        missing_count = int(df[column].isna().sum())

        missing_percentage = (
            (missing_count / total_rows) * 100
            if total_rows > 0 else 0
        )

        report[column] = {
            "missing_count": missing_count,
            "missing_percentage": round(missing_percentage, 2),
            "total_rows": total_rows
        }

    return report


def handle_missing_values(df, strategies):
    """
    Handle missing values using column-specific strategies.

    Supported strategies:
    - mean
    - median
    - mode
    - drop
    - constant

    Original DataFrame is not modified.
    """

    cleaned_df = df.copy()
    handling_report = {}

    for column, strategy in strategies.items():

        if column not in cleaned_df.columns:
            raise ValueError(f"Column '{column}' not found.")

        missing_before = int(cleaned_df[column].isna().sum())

        if strategy == "mean":
            if not pd.api.types.is_numeric_dtype(cleaned_df[column]):
                raise TypeError(f"Mean requires numeric column: {column}")

            fill_value = cleaned_df[column].mean()
            cleaned_df[column] = cleaned_df[column].fillna(fill_value)

        elif strategy == "median":
            if not pd.api.types.is_numeric_dtype(cleaned_df[column]):
                raise TypeError(f"Median requires numeric column: {column}")

            fill_value = cleaned_df[column].median()
            cleaned_df[column] = cleaned_df[column].fillna(fill_value)

        elif strategy == "mode":
            mode_values = cleaned_df[column].mode(dropna=True)

            fill_value = (
                mode_values.iloc[0]
                if not mode_values.empty else None
            )

            if fill_value is not None:
                cleaned_df[column] = cleaned_df[column].fillna(fill_value)

        elif strategy == "drop":
            cleaned_df = cleaned_df.dropna(subset=[column])

            fill_value = None

        elif isinstance(strategy, dict) and "constant" in strategy:
            fill_value = strategy["constant"]
            cleaned_df[column] = cleaned_df[column].fillna(fill_value)

        else:
            raise ValueError(f"Unsupported strategy: {strategy}")

        missing_after = int(cleaned_df[column].isna().sum())

        handling_report[column] = {
            "strategy": strategy,
            "missing_before": missing_before,
            "missing_after": missing_after,
            "handled": missing_before - missing_after
        }

    return cleaned_df, handling_report
