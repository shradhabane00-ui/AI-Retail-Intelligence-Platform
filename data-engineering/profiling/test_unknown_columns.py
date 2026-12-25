
import os
import sys
import pandas as pd

sys.path.append(
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "../schema_detection")
    )
)

from column_mapper import analyze_column_mapping

# Simulated company dataset
data = {
    "Order ID": [101, 102, 103],
    "Product Name": ["Laptop", "Mouse", "Keyboard"],
    "Quantity": [2, 5, 3],
    "Sales Channel": ["Online", "Retail", "Online"],
    "Warehouse ID": ["WH01", "WH02", "WH01"],
    "Delivery Partner": ["DHL", "FedEx", "DHL"]
}

df = pd.DataFrame(data)

# Preserve original dataset for comparison
original_df = df.copy(deep=True)

results = analyze_column_mapping(df)

print("UNKNOWN COLUMN HANDLING TEST")

print("\nMAPPED COLUMNS:")
for column, details in results["mapped_columns"].items():
    print(column, "->", details["canonical_field"])

print("\nUNMAPPED COLUMNS:")
for column in results["unmapped_columns"]:
    print(column)

print("\nORIGINAL COLUMNS:")
print(results["original_columns"])

# Verify recognized columns
assert "Order ID" in results["mapped_columns"]
assert "Product Name" in results["mapped_columns"]
assert "Quantity" in results["mapped_columns"]

# Verify unknown columns
expected_unmapped = [
    "Sales Channel",
    "Warehouse ID",
    "Delivery Partner"
]

assert results["unmapped_columns"] == expected_unmapped

# Verify original dataset remains unchanged
pd.testing.assert_frame_equal(df, original_df)

assert len(df.columns) == 6

print("\nALL UNKNOWN COLUMN TESTS PASSED!")
print("Original dataset preserved successfully!")
