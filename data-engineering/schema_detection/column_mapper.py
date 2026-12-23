
def normalize_column_name(column):
    """Normalize column names for matching."""
    return column.strip().lower().replace("_", " ").replace("-", " ")


def map_columns(df):
    """Map alternative column names to standard retail columns."""

    column_mapping = {
        "order id": "Invoice",
        "invoice number": "Invoice",
        "product name": "Description",
        "product description": "Description",
        "units sold": "Quantity",
        "quantity sold": "Quantity",
        "sales amount": "Price",
        "unit price": "Price",
        "region": "Country",
        "customer id": "Customer ID",
    }

    detected_mapping = {}
    used_standard_columns = set()

    for uploaded_column in df.columns:
        normalized = normalize_column_name(uploaded_column)

        if normalized in column_mapping:
            standard_column = column_mapping[normalized]

            if standard_column not in used_standard_columns:
                detected_mapping[uploaded_column] = standard_column
                used_standard_columns.add(standard_column)

    return detected_mapping
