
import pandas as pd


def profile_dataset(df):
    """Generate a flexible data-quality profile."""

    profile = {
        "total_rows": len(df),
        "total_columns": len(df.columns),
        "column_names": df.columns.tolist(),
        "missing_values": df.isnull().sum().to_dict(),
        "duplicate_rows": int(df.duplicated().sum()),
    }

    optional_columns = {
        "customer": "Customer ID",
        "product": "StockCode",
        "country": "Country",
        "invoice": "Invoice",
    }

    metric_names = {
        "customer": "customers",
        "product": "products",
        "country": "countries",
        "invoice": "invoices",
    }

    for metric, column in optional_columns.items():
        if column in df.columns:
            profile[f"unique_{metric_names[metric]}"] = int(
                df[column].nunique()
            )

    if "Quantity" in df.columns:
        profile["negative_quantities"] = int(
            (df["Quantity"] < 0).sum()
        )

    if "Price" in df.columns:
        profile["zero_prices"] = int(
            (df["Price"] == 0).sum()
        )
        profile["negative_prices"] = int(
            (df["Price"] < 0).sum()
        )

    if "InvoiceDate" in df.columns:
        dates = pd.to_datetime(df["InvoiceDate"], errors="coerce")
        profile["date_min"] = str(dates.min())
        profile["date_max"] = str(dates.max())

    return profile
