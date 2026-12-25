
import os
import sys
import pandas as pd

sys.path.append(
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "../schema_detection")
    )
)

from column_mapper import detect_mapping_conflicts

data = {
    "Order ID": [101, 102, 103],
    "Invoice Number": [101, 102, 103],
    "Quantity": [2, 5, 3],
    "Units Sold": [2, 5, 3],
    "Product Name": ["Laptop", "Mouse", "Keyboard"]
}

df = pd.DataFrame(data)

results = detect_mapping_conflicts(df)

print("MAPPING CONFLICT DETECTION TEST")

if results:
    for field, columns in results.items():
        print("\nCanonical Field:", field)
        print("Conflicting Columns:", columns)
else:
    print("No mapping conflicts detected.")

# Verify expected conflicts
assert "invoice_id" in results
assert "quantity" in results

assert results["invoice_id"] == [
    "Order ID",
    "Invoice Number"
]

assert results["quantity"] == [
    "Quantity",
    "Units Sold"
]

assert "product_description" not in results

print("\nALL MAPPING CONFLICT TESTS PASSED!")
