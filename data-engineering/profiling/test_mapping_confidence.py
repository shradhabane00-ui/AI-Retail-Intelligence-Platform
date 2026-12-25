
import os
import sys
import pandas as pd

sys.path.append(
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "../schema_detection")
    )
)

from column_mapper import map_columns_with_confidence

data = {
    "Order ID": [101, 102, 103],
    "Item Name": ["Laptop", "Mouse", "Keyboard"],
    "customerId": [201, 202, 203],
    "Selling Price": [50000, 800, 1500]
}

df = pd.DataFrame(data)

results = map_columns_with_confidence(df)

print("MAPPING CONFIDENCE TEST")

for uploaded_column, details in results.items():
    print("\nUploaded Column:", uploaded_column)
    print("Canonical Field:", details["canonical_field"])
    print("Confidence:", str(details["confidence"]) + "%")
    print("Status:", details["status"])
    print("Match Type:", details["match_type"])
    print("Reason:", details["reason"])

# Verify expected results
assert results["Order ID"]["confidence"] == 100
assert results["Order ID"]["canonical_field"] == "invoice_id"

assert results["Item Name"]["confidence"] == 100
assert results["Item Name"]["canonical_field"] == "product_description"

assert results["customerId"]["confidence"] == 95
assert results["customerId"]["canonical_field"] == "customer_id"

assert results["Selling Price"]["confidence"] == 100
assert results["Selling Price"]["canonical_field"] == "unit_price"

assert len(results) == 4

print("\nALL CONFIDENCE MAPPING TESTS PASSED!")
