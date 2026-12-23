
import pandas as pd
from sqlalchemy import create_engine, text

from common.base_connector import BaseConnector


class SQLConnector(BaseConnector):
    """
    Generic connector for relational SQL databases.
    Supports databases with SQLAlchemy-compatible drivers.
    """

    def __init__(self, connection_string):
        self.connection_string = connection_string
        self.engine = None
        self.connection = None

    def connect(self):
        """Establish database connection."""

        self.engine = create_engine(self.connection_string)
        self.connection = self.engine.connect()

        return True

    def read_data(self, query):
        """Execute a SQL query and return the results."""

        if self.connection is None:
            raise ConnectionError(
                "Connect to the database before reading data."
            )

        return pd.read_sql(
            text(query),
            self.connection
        )

    def close(self):
        """Close database connection and dispose engine."""

        if self.connection is not None:
            self.connection.close()
            self.connection = None

        if self.engine is not None:
            self.engine.dispose()
            self.engine = None
