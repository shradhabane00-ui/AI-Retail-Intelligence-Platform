
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[3]
INGESTION_DIR = PROJECT_ROOT / "data-engineering" / "ingestion"

sys.path.insert(0, str(INGESTION_DIR))

from connectors.files.file_connector import FileConnector
from ingestion_manager import IngestionManager


# Existing UK Retail Excel dataset
file_path = PROJECT_ROOT / "data" / "raw" / "online_retail_II.xlsx"

# Select the first worksheet
connector = FileConnector(
    file_path=file_path,
    sheet_name="Year 2009-2010"
)

manager = IngestionManager()

try:
    result = manager.ingest(connector)

    print("\nEXCEL INGESTION TEST SUCCESSFUL")
    print("Total Rows:", result["total_rows"])
    print("Total Columns:", result["total_columns"])

    print("\nDETECTED SCHEMA")

    for column in result["schema"]:
        print(column)

finally:
    connector.close()
