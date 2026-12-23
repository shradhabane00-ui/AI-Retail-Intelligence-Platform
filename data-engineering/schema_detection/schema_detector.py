
import pandas as pd


def detect_schema(df):
    """Detect columns, data types and data quality."""

    schema = []

    duplicate_columns = df.columns[
        df.columns.duplicated()
    ].tolist()

    empty_columns = []

    # Check columns by position to handle duplicate names
    for index, column in enumerate(df.columns):
        series = df.iloc[:, index]

        if series.isnull().all():
            empty_columns.append(column)

        detected_type = str(series.dtype)
        valid_values = series.dropna()

        if series.dtype == "object" and len(valid_values) > 0:

            converted_dates = pd.to_datetime(
                valid_values,
                errors="coerce",
                format="mixed"
            )

            date_ratio = converted_dates.notna().mean()

            if date_ratio >= 0.8:
                detected_type = "datetime"

            else:
                converted_numbers = pd.to_numeric(
                    valid_values,
                    errors="coerce"
                )

                numeric_ratio = converted_numbers.notna().mean()

                if numeric_ratio >= 0.8:
                    detected_type = "numeric"

                elif numeric_ratio > 0:
                    detected_type = "mixed"

        quality_status = "Valid"

        if detected_type == "mixed":
            quality_status = "Needs Review"

        elif series.isnull().sum() > 0:
            quality_status = "Contains Missing Values"

        column_info = {
            "column_name": column,
            "data_type": detected_type,
            "missing_values": int(series.isnull().sum()),
            "missing_percentage": round(
                (series.isnull().sum() / len(df)) * 100, 2
            ) if len(df) > 0 else 0,
            "unique_values": int(series.nunique()),
            "quality_status": quality_status
        }

        schema.append(column_info)

    print("\nDuplicate Columns:", duplicate_columns)
    print("Empty Columns:", empty_columns)

    return schema
