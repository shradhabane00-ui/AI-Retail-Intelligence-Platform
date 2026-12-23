
import sys
from pathlib import Path

# Add ingestion and schema detection directories
PROJECT_ROOT = Path(__file__).resolve().parents[3]

INGESTION_DIR = (
    PROJECT_ROOT / "data-engineering" / "ingestion"
)

SCHEMA_DIR = (
    PROJECT_ROOT / "data-engineering" / "schema_detection"
)

sys.path.insert(0, str(INGESTION_DIR))
sys.path.insert(0, str(SCHEMA_DIR))

from schema_detector import detect_schema


class IngestionManager:
    """
    Unified manager for different data source connectors.
    """

    def ingest(self, connector, query=None):
        """Read data and generate a schema report."""

        try:
            connector.connect()

            if query is not None:
                df = connector.read_data(query)
            else:
                df = connector.read_data()

            if df is None:
                raise ValueError("Connector returned no data.")

            schema = detect_schema(df)

            return {
                "data": df,
                "schema": schema,
                "total_rows": len(df),
                "total_columns": len(df.columns)
            }

        finally:
            connector.close()
