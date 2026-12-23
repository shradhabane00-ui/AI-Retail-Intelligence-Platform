
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[3]
INGESTION_DIR = PROJECT_ROOT / "data-engineering" / "ingestion"

sys.path.insert(0, str(INGESTION_DIR))

from connectors.apis.api_connector import APIConnector
from ingestion_manager import IngestionManager


# Public sample API
connector = APIConnector(
    endpoint="https://jsonplaceholder.typicode.com/users"
)

manager = IngestionManager()

try:
    result = manager.ingest(connector)

    print("\nREST API INGESTION SUCCESSFUL")
    print("Total Rows:", result["total_rows"])
    print("Total Columns:", result["total_columns"])

    print("\nAPI DATA PREVIEW")
    print(result["data"].head())

    print("\nDETECTED SCHEMA")

    for column in result["schema"]:
        print(column)

finally:
    connector.close()
