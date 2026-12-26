"""NewScience Python SDK and CLI for primary-source AI biology clinical evidence."""

from .client import NewScienceAPIError, NewScienceClient, mcp_client_config

__all__ = ["NewScienceClient", "NewScienceAPIError", "mcp_client_config"]
__version__ = "1.3.0"
