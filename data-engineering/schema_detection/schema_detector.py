
import re
import pandas as pd
import json


def detect_schema(df):
    """Detect columns, data types and data quality."""

    schema = []

    duplicate_columns = df.columns[
        df.columns.duplicated()
    ].tolist()

    empty_columns = []

    identifier_keywords = [
        "id",
        "code",
        "invoice",
        "order",
        "customer_id",
        "product_id",
        "stock",
        "stockcode"
    ]

    for index, column in enumerate(df.columns):
        series = df.iloc[:, index]

        if series.isnull().all():
            empty_columns.append(column)

        detected_type = str(series.dtype)
        valid_values = series.dropna()

        normalized_name = re.sub(
            r"[^a-z0-9]+",
            "_",
            str(column).strip().lower()
        ).strip("_")

        column_parts = normalized_name.split("_")

        is_identifier = (
            any(keyword in column_parts for keyword in identifier_keywords)
            or normalized_name in identifier_keywords
        )

        if is_identifier:
            detected_type = "identifier"

        elif series.dtype == "object" and len(valid_values) > 0:

            text_values = valid_values.astype(str).str.strip()

            date_pattern = (
                r"^\d{1,4}[-/]\d{1,2}[-/]\d{1,4}"
                r"([ T].*)?$"
                r"|^\d{1,2}[-/][A-Za-z]{3,}[-/]\d{2,4}$"
            )

            date_signal_ratio = text_values.str.match(
                date_pattern,
                flags=re.IGNORECASE
            ).mean()

            if date_signal_ratio >= 0.8:
                converted_dates = pd.to_datetime(
                    valid_values,
                    errors="coerce",
                    format="mixed"
                )

                if converted_dates.notna().mean() >= 0.8:
                    detected_type = "datetime"

            if detected_type == "object":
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
            "missing_percentage": float(round(
                (series.isnull().sum() / len(df)) * 100, 2
            )) if len(df) > 0 else 0.0,
            "unique_values": int(
                series.dropna()
                .map(lambda value: json.dumps(value, sort_keys=True, default=str))
                .nunique()
            ),
            "quality_status": quality_status
        }

        schema.append(column_info)

    print("\nDuplicate Columns:", duplicate_columns)
    print("Empty Columns:", empty_columns)

    return schema
