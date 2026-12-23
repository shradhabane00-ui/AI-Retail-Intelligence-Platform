
import sys
from pathlib import Path

import pandas as pd

# Add project directories to Python path
PROJECT_ROOT = Path(__file__).resolve().parents[3]

INGESTION_DIR = PROJECT_ROOT / "data-engineering" / "ingestion"

sys.path.insert(0, str(INGESTION_DIR))

from connectors.files.file_connector import FileConnector
from ingestion_manager import IngestionManager


# Create a temporary sample CSV dataset
sample_path = PROJECT_ROOT / "data" / "sample" / "ingestion_test.csv"

sample_path.parent.mkdir(parents=True, exist_ok=True)

sample_data = pd.DataFrame({
    "Order_ID": [101, 102, 103],
    "Product_Name": ["Laptop", "Mouse", "Keyboard"],
    "Units_Sold": [10, 20, 15],
    "Sales_Amount": [50000, 5000, 15000]
})

sample_data.to_csv(sample_path, index=False)


# Initialize connector and ingestion manager
connector = FileConnector(sample_path)

manager = IngestionManager()

try:
    result = manager.ingest(connector)

    print("\nINGESTION TEST SUCCESSFUL")
    print("Total Rows:", result["total_rows"])
    print("Total Columns:", result["total_columns"])

    print("\nDETECTED SCHEMA")

    for column in result["schema"]:
        print(column)

finally:
    sample_path.unlink(missing_ok=True)
