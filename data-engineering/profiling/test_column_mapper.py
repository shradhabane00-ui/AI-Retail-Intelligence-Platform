
import os
import sys
import pandas as pd

sys.path.append(
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "../schema_detection")
    )
)

from column_mapper import map_columns

# Simulate a company's uploaded dataset
data = {
    "Order Number": [101, 102, 103],
    "Purchase Date": ["2026-01-01", "2026-01-02", "2026-01-03"],
    "Client ID": [201, 202, 203],
    "SKU": ["P101", "P102", "P103"],
    "Item Name": ["Laptop", "Mouse", "Keyboard"],
    "Units Purchased": [2, 5, 3],
    "Selling Price": [50000, 800, 1500],
    "Total Sales": [100000, 4000, 4500],
    "Country Name": ["India", "India", "India"],
    "State": ["Maharashtra", "Delhi", "Karnataka"],
    "Currency Code": ["INR", "INR", "INR"],
    "Discount Amount": [1000, 100, 200],
    "GST": [18000, 720, 810],
    "Payment Mode": ["UPI", "Card", "Cash"],
    "Transaction Status": ["Completed", "Completed", "Pending"]
}

df = pd.DataFrame(data)

result = map_columns(df)

print("COLUMN MAPPING TEST")
print("\nDETECTED MAPPINGS")

for uploaded, standard in result.items():
    print(uploaded, "->", standard)

print("\nTOTAL MAPPINGS:", len(result))

# Expected mapping
expected = {
    "Order Number": "invoice_id",
    "Purchase Date": "invoice_date",
    "Client ID": "customer_id",
    "SKU": "product_id",
    "Item Name": "product_description",
    "Units Purchased": "quantity",
    "Selling Price": "unit_price",
    "Total Sales": "total_amount",
    "Country Name": "country",
    "State": "region",
    "Currency Code": "currency",
    "Discount Amount": "discount",
    "GST": "tax",
    "Payment Mode": "payment_method",
    "Transaction Status": "order_status"
}

assert result == expected, "Column mapping does not match expected output!"

print("\nALL 15 COLUMN MAPPING TESTS PASSED!")
