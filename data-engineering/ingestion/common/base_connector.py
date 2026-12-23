
from abc import ABC, abstractmethod


class BaseConnector(ABC):
    """
    Base interface for all data source connectors.
    """

    @abstractmethod
    def connect(self):
        """Establish connection with the data source."""
        pass

    @abstractmethod
    def read_data(self):
        """Read data from the connected source."""
        pass

    @abstractmethod
    def close(self):
        """Close the connection or release resources."""
        pass
