
import pandas as pd
import sys
import os

sys.path.append(
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "../schema_detection")
    )
)

from schema_detector import detect_schema


data = {
    "Customer_ID": [101, 102, 103],
    "Customer_Name": ["Rahul", "Priya", "Amit"],
    "Product_Code": ["P101", "P102", "P103"],
    "Product_Name": ["Laptop", "Mouse", "Keyboard"],
    "StockCode": ["S001", "S002", "S003"]
}

df = pd.DataFrame(data)

result = detect_schema(df)

print("\nIDENTIFIER DETECTION TEST")

for column in result:
    print(
        column["column_name"],
        "->",
        column["data_type"]
    )
