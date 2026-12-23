
import sys
import os
from pathlib import Path

from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parents[3]
INGESTION_DIR = PROJECT_ROOT / "data-engineering" / "ingestion"

load_dotenv(PROJECT_ROOT / ".env")

sys.path.insert(0, str(INGESTION_DIR))

from connectors.databases.sql_connector import SQLConnector


connection_string = os.getenv("RETAIL_DB_URL")

if not connection_string:
    raise ValueError("RETAIL_DB_URL is not configured in .env")

connector = SQLConnector(connection_string)

try:
    connector.connect()

    result = connector.read_data(
        "SELECT source_id, source_name, source_type "
        "FROM metadata.data_sources"
    )

    print("\nPOSTGRESQL CONNECTION SUCCESSFUL")
    print("\nDATA SOURCE RECORDS")
    print(result)

finally:
    connector.close()
