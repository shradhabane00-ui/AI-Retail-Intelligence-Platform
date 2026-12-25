
import os
import sys
import pandas as pd

sys.path.append(
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "../schema_detection")
    )
)

from column_mapper import resolve_mapping_conflicts

# Simulate a company dataset with three conflict scenarios
data = {
    # Identical values
    "Order ID": [101, 102, 103],
    "Invoice Number": [101, 102, 103],

    # Complementary values
    "Quantity": [2, None, 4],
    "Units Sold": [2, 3, None],

    # Conflicting values
    "Customer ID": [201, 202, 203],
    "Client ID": [201, 999, 203]
}

df = pd.DataFrame(data)
original_df = df.copy(deep=True)

results = resolve_mapping_conflicts(df)

print("CONFLICT RESOLUTION TEST")

print("\nRESOLUTION REPORT")

for field, report in results["resolution_report"].items():
    print("\nCanonical Field:", field)
    print("Source Columns:", report["source_columns"])
    print("Status:", report["status"])
    print("Resolution:", report["resolution"])
    print("Reason:", report["reason"])

# Test 1: Identical values
assert results["resolution_report"]["invoice_id"]["resolution"] == "Identical Values"

assert results["resolved_fields"]["invoice_id"].tolist() == [
    101, 102, 103
]

# Test 2: Complementary values
assert results["resolution_report"]["quantity"]["resolution"] == "Complementary Merge"

assert results["resolved_fields"]["quantity"].tolist() == [
    2, 3, 4
]

# Test 3: Conflicting values
assert results["resolution_report"]["customer_id"]["status"] == "Manual Review Required"

assert "customer_id" not in results["resolved_fields"]

# Test 4: Original dataset remains unchanged
pd.testing.assert_frame_equal(df, original_df)

print("\nALL CONFLICT RESOLUTION TESTS PASSED!")
print("Original dataset preserved successfully!")
