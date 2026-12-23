
import pandas as pd
import requests

from common.base_connector import BaseConnector


class APIConnector(BaseConnector):
    """
    Connector for retrieving tabular data from REST APIs.
    """

    def __init__(
        self,
        endpoint,
        headers=None,
        params=None,
        timeout=30
    ):
        self.endpoint = endpoint
        self.headers = headers or {}
        self.params = params or {}
        self.timeout = timeout
        self.session = None

    def connect(self):
        """Initialize an HTTP session."""

        self.session = requests.Session()
        self.session.headers.update(self.headers)

        return True

    def read_data(self):
        """Retrieve API data and convert it into a DataFrame."""

        if self.session is None:
            raise ConnectionError(
                "Connect to the API before reading data."
            )

        response = self.session.get(
            self.endpoint,
            params=self.params,
            timeout=self.timeout
        )

        response.raise_for_status()
        payload = response.json()

        if isinstance(payload, list):
            records = payload

        elif isinstance(payload, dict):
            records = payload.get("data", payload)

        else:
            raise ValueError(
                "API response must contain JSON objects or records."
            )

        if isinstance(records, dict):
            records = [records]

        if not isinstance(records, list):
            raise ValueError(
                "API response does not contain tabular records."
            )

        return pd.DataFrame(records)

    def close(self):
        """Close the HTTP session."""

        if self.session is not None:
            self.session.close()
            self.session = None
