
import os
import sys
import pandas as pd

sys.path.append(
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "../schema_detection")
    )
)

from column_mapper import (
    map_columns,
    map_columns_with_confidence,
    analyze_column_mapping,
    detect_mapping_conflicts,
    resolve_mapping_conflicts,
    normalize_column_name
)

# Simulated enterprise company dataset
data = {
    "Order_ID": [101, 102, 103],
    "Invoice Number": [101, 102, 103],

    "Quantity": [2, None, 4],
    "Units Sold": [2, 3, None],

    "Customer ID": [201, 202, 203],
    "Client ID": [201, 999, 203],

    "Product Name": ["Laptop", "Mouse", "Keyboard"],
    "Sales Channel": ["Online", "Retail", "Online"]
}

df = pd.DataFrame(data)
original_df = df.copy(deep=True)

print("INTEGRATED COLUMN MAPPING TEST")

# 1. Test normalization
assert normalize_column_name("Order_ID") == "order id"
print("\n1. Column normalization: PASSED")

# 2. Test basic mapping
basic_results = map_columns(df)

assert basic_results["Order_ID"] == "invoice_id"
assert basic_results["Product Name"] == "product_description"
print("2. Basic alias mapping: PASSED")

# 3. Test confidence mapping
confidence_results = map_columns_with_confidence(df)

assert confidence_results["Order_ID"]["confidence"] == 95
assert confidence_results["Order_ID"]["canonical_field"] == "invoice_id"
print("3. Confidence mapping: PASSED")

# 4. Test unknown-column handling
analysis_results = analyze_column_mapping(df)

assert analysis_results["unmapped_columns"] == ["Sales Channel"]
assert "Invoice Number" not in analysis_results["unmapped_columns"]
print("4. Unknown-column handling: PASSED")

# 5. Test conflict detection
conflicts = detect_mapping_conflicts(df)

assert "invoice_id" in conflicts
assert "quantity" in conflicts
assert "customer_id" in conflicts
print("5. Conflict detection: PASSED")

# 6. Test conflict resolution
resolution_results = resolve_mapping_conflicts(df)

assert resolution_results["resolution_report"]["invoice_id"]["resolution"] == "Identical Values"

assert resolution_results["resolved_fields"]["quantity"].tolist() == [2, 3, 4]

assert resolution_results["resolution_report"]["customer_id"]["status"] == "Manual Review Required"

assert "customer_id" not in resolution_results["resolved_fields"]
print("6. Conflict resolution: PASSED")

# 7. Test original dataset preservation
pd.testing.assert_frame_equal(df, original_df)

assert len(df.columns) == 8
print("7. Original data preservation: PASSED")

# 8. Test original mapping function compatibility
assert isinstance(map_columns(df), dict)
print("8. Backward compatibility: PASSED")

print("\nALL 8 INTEGRATED TESTS PASSED!")
