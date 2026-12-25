
import re
"""
Column Mapper
Maps different company column names to canonical retail fields.
"""


def normalize_column_name(column):
    """Normalize column names for consistent matching."""

    column = str(column).strip()

    # Handle camelCase and PascalCase
    column = re.sub(r"([a-z0-9])([A-Z])", r"\1 \2", column)

    # Convert to lowercase
    column = column.lower()

    # Replace special characters with spaces
    column = re.sub(r"[^a-z0-9]+", " ", column)

    # Remove extra spaces
    column = re.sub(r"\s+", " ", column).strip()

    return column



COLUMN_MAPPING = {

    # Invoice / Transaction
    "invoice": "invoice_id",
    "invoice id": "invoice_id",
    "invoice number": "invoice_id",
    "invoice no": "invoice_id",
    "order id": "invoice_id",
    "order number": "invoice_id",
    "order no": "invoice_id",
    "transaction id": "invoice_id",
    "transaction number": "invoice_id",
    "receipt number": "invoice_id",

    # Invoice Date
    "invoice date": "invoice_date",
    "invoicedate": "invoice_date",
    "order date": "invoice_date",
    "transaction date": "invoice_date",
    "purchase date": "invoice_date",
    "date of purchase": "invoice_date",

    # Customer
    "customer id": "customer_id",
    "customer number": "customer_id",
    "client id": "customer_id",
    "buyer id": "customer_id",
    "consumer id": "customer_id",

    # Product ID
    "product id": "product_id",
    "product code": "product_id",
    "item id": "product_id",
    "item code": "product_id",
    "stock code": "product_id",
    "stockcode": "product_id",
    "sku": "product_id",

    # Product Description
    "description": "product_description",
    "product name": "product_description",
    "product description": "product_description",
    "item name": "product_description",
    "item description": "product_description",
    "product title": "product_description",

    # Quantity
    "quantity": "quantity",
    "qty": "quantity",
    "units sold": "quantity",
    "quantity sold": "quantity",
    "units purchased": "quantity",
    "items purchased": "quantity",
    "items sold": "quantity",
    "number of units": "quantity",

    # Unit Price
    "price": "unit_price",
    "unit price": "unit_price",
    "selling price": "unit_price",
    "price per unit": "unit_price",
    "item price": "unit_price",
    "product price": "unit_price",
    "sales price": "unit_price",

    # Total Amount
    "total amount": "total_amount",
    "total sales": "total_amount",
    "sales amount": "total_amount",
    "total price": "total_amount",
    "order value": "total_amount",
    "transaction amount": "total_amount",
    "revenue": "total_amount",

    # Geography
    "country": "country",
    "country name": "country",
    "region": "region",
    "sales region": "region",
    "state": "region",
    "city": "region",

    # Currency
    "currency": "currency",
    "currency code": "currency",
    "currency type": "currency",

    # Discount
    "discount": "discount",
    "discount amount": "discount",
    "discount value": "discount",

    # Tax
    "tax": "tax",
    "tax amount": "tax",
    "vat": "tax",
    "gst": "tax",

    # Payment
    "payment method": "payment_method",
    "payment type": "payment_method",
    "mode of payment": "payment_method",
    "payment mode": "payment_method",

    # Order Status
    "order status": "order_status",
    "status": "order_status",
    "transaction status": "order_status",
    "delivery status": "order_status"
}


def map_columns(df):
    """Map uploaded columns to canonical retail fields."""

    detected_mapping = {}
    used_standard_columns = set()

    for uploaded_column in df.columns:
        normalized = normalize_column_name(uploaded_column)

        if normalized in COLUMN_MAPPING:
            standard_column = COLUMN_MAPPING[normalized]

            if standard_column not in used_standard_columns:
                detected_mapping[uploaded_column] = standard_column
                used_standard_columns.add(standard_column)

    return detected_mapping

def map_columns_with_confidence(df):
    """
    Map uploaded columns to canonical fields
    and return confidence scores with explanations."""

    mapping_results = {}
    used_standard_columns = set()

    for uploaded_column in df.columns:

        original_name = str(uploaded_column).strip()
        exact_name = original_name.lower()

        # Check exact alias match first
        if exact_name in COLUMN_MAPPING:
            standard_column = COLUMN_MAPPING[exact_name]
            confidence = 100
            match_type = "Exact alias match"
            reason = "Column name exactly matches a predefined alias."

        else:
              # Check normalized alias match
            normalized_name = normalize_column_name(uploaded_column)

            if normalized_name not in COLUMN_MAPPING:
                continue

            standard_column = COLUMN_MAPPING[normalized_name]
            confidence = 95
            match_type = "Normalized Alias Match"
            reason = "Column matched after name normalization."

        # Prevent multiple columns mapping to the same field
        if standard_column in used_standard_columns:
            continue

        # Assign mapping status
        if confidence >= 95:
            status = "High Confidence"
        elif confidence >= 80:
            status = "Needs Review"
        else:
            status = "Low Confidence"

        mapping_results[uploaded_column] = {
            "canonical_field": standard_column,
            "confidence": confidence,
            "status": status,
            "match_type": match_type,
            "reason": reason
        }

        used_standard_columns.add(standard_column)

    return mapping_results



def analyze_column_mapping(df):
    """
    Analyze uploaded columns and identify
    mapped and genuinely unknown columns.
    """

    mapped_columns = map_columns_with_confidence(df)

    unmapped_columns = [
        str(column)
        for column in df.columns
        if normalize_column_name(column) not in COLUMN_MAPPING
    ]

    result = {
        "mapped_columns": mapped_columns,
        "unmapped_columns": unmapped_columns,
        "original_columns": [str(column) for column in df.columns]
    }

    return result



def detect_mapping_conflicts(df):
    """
    Detect multiple uploaded columns mapping
    to the same canonical field.
    """

    mapping_candidates = {}

    for uploaded_column in df.columns:

        normalized_name = normalize_column_name(uploaded_column)

        if normalized_name not in COLUMN_MAPPING:
            continue

        standard_column = COLUMN_MAPPING[normalized_name]

        mapping_candidates.setdefault(
            standard_column, []
        ).append(str(uploaded_column))

    conflicts = {
        standard_column: uploaded_columns
        for standard_column, uploaded_columns
        in mapping_candidates.items()
        if len(uploaded_columns) > 1
    }

    return conflicts


def resolve_mapping_conflicts(df):
    """
    Resolve duplicate mappings by comparing column values.

    Strategies:
    1. Identical values: select one column.
    2. Complementary values: combine non-missing values.
    3. Conflicting values: flag for manual review.

    Original DataFrame is never modified.
    """

    conflicts = detect_mapping_conflicts(df)

    resolved_fields = {}
    resolution_report = {}

    for canonical_field, columns in conflicts.items():

        combined = df[columns[0]].copy()

        has_missing_values = False
        has_conflicting_values = False

        for column in columns[1:]:

            current = df[column]

            # Check rows where both columns contain values
            overlapping = combined.notna() & current.notna()

            # Check whether overlapping values differ
            mismatches = overlapping & combined.ne(current)

            if mismatches.any():
                has_conflicting_values = True
                break

            # Track whether missing values exist
            if combined.isna().any() or current.isna().any():
                has_missing_values = True

            # Fill missing values without overwriting existing ones
            combined = combined.combine_first(current)

        if has_conflicting_values:

            resolution_report[canonical_field] = {
                "source_columns": columns,
                "status": "Manual Review Required",
                "resolution": None,
                "reason": "Different non-missing values were found."
            }

        else:

            resolved_fields[canonical_field] = combined

            if has_missing_values:
                status = "Auto Resolved"
                resolution = "Complementary Merge"
                reason = "Missing values were filled using other source columns."
            else:
                status = "Auto Resolved"
                resolution = "Identical Values"
                reason = "All source columns contain matching values."

            resolution_report[canonical_field] = {
                "source_columns": columns,
                "status": status,
                "resolution": resolution,
                "reason": reason
            }

    return {
        "resolved_fields": resolved_fields,
        "resolution_report": resolution_report
    }


   

            
