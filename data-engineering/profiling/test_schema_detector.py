
import pandas as pd
import sys
import os

sys.path.append(
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "../schema_detection")
    )
)

from schema_detector import detect_schema


data = [
    [101, "Laptop", "10", 1000.50, "India", None],
    [102, "Mouse", "20", 250.75, "Brazil", None],
    [103, "Keyboard", "Unknown", 1500.00, "UK", None],
    [104, "Monitor", "15", 500.00, "India", None]
]

columns = [
    "Order_ID",
    "Product_Name",
    "Units_Sold",
    "Sales_Amount",
    "Region",
    "Unused_Column"
]

df = pd.DataFrame(data, columns=columns)

# Add a duplicate column name
df["Order_ID_Copy"] = df["Order_ID"]
df.columns = [
    "Order_ID",
    "Product_Name",
    "Units_Sold",
    "Sales_Amount",
    "Region",
    "Unused_Column",
    "Order_ID"
]

result = detect_schema(df)

print("\nDATASET SCHEMA AND QUALITY REPORT")

for column in result:
    print(column)
