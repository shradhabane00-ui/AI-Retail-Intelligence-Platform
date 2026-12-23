
import pandas as pd
from data_profiler import profile_dataset
import sys
import os

sys.path.append(
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "../schema_detection")
    )
)
from column_mapper import map_columns

data = {
    "Order_ID": [101, 102, 103],
    "Units Sold": [2, 5, 3],
    "Quantity Sold": [4, 6, 2],
    "Sales Amount": [1000, 250, 1500]
}

df = pd.DataFrame(data)

print("ORIGINAL COLUMNS:")
print(df.columns.tolist())

mapping = map_columns(df)

print("\nDETECTED COLUMN MAPPING:")
print(mapping)

# Apply the mapping to a new DataFrame
mapped_df = df.rename(columns=mapping)

print("\nSTANDARDIZED COLUMNS:")
print(mapped_df.columns.tolist())

print("\nPROFILE AFTER MAPPING:")
result = profile_dataset(mapped_df)

for key, value in result.items():
    print(f"{key}: {value}")
