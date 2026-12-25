
import os
import sys

sys.path.append(
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "../schema_detection")
    )
)

from column_mapper import normalize_column_name

test_cases = {
    "Order_ID": "order id",
    "Order-ID": "order id",
    "Order ID": "order id",
    "order.id": "order id",
    "Order   ID": "order id",
    "customerId": "customer id",
    "InvoiceDate": "invoice date",
    "Product_Code": "product code",
    "Sales@Amount": "sales amount"
}

print("COLUMN NORMALIZATION TEST")

for original, expected in test_cases.items():
    result = normalize_column_name(original)

    print(original, "->", result)

    assert result == expected, (
        f"Failed: {original}. Expected {expected}, got {result}"
    )

print("\nALL NORMALIZATION TESTS PASSED!")
