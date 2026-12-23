
from pathlib import Path

import pandas as pd

from common.base_connector import BaseConnector


class FileConnector(BaseConnector):
    """
    Connector for reading CSV and Excel files.
    """

    def __init__(self, file_path, sheet_name=0):
        self.file_path = Path(file_path)
        self.sheet_name = sheet_name
        self.connected = False

    def connect(self):
        """Validate the file and establish access."""

        if not self.file_path.exists():
            raise FileNotFoundError(
                f"File not found: {self.file_path}"
            )

        supported_formats = [".csv", ".xlsx", ".xls"]

        if self.file_path.suffix.lower() not in supported_formats:
            raise ValueError("Unsupported file format.")

        self.connected = True
        return True

    def read_data(self):
        """Read the file into a Pandas DataFrame."""

        if not self.connected:
            raise ConnectionError(
                "Connect to the file before reading data."
            )

        file_extension = self.file_path.suffix.lower()

        if file_extension == ".csv":
            return pd.read_csv(self.file_path)

        if file_extension in [".xlsx", ".xls"]:
            return pd.read_excel(
                self.file_path,
                sheet_name=self.sheet_name
            )

    def close(self):
        """Release connector state."""

        self.connected = False
