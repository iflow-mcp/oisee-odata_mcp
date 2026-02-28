"""
OData MCP Library

A bridge between OData v2 services and the Model Context Protocol (MCP).
"""

from .bridge import ODataMCPBridge
from .client import ODataClient
from .metadata_parser import MetadataParser
from .models import (
    ODataMetadata,
    EntitySet,
    EntityType,
    EntityProperty,
    FunctionImport,
)
from .oauth_handler import OAuthTokenManager, OAuthConfig
from .guid_handler import ODataGUIDHandler

__all__ = [
    "ODataMCPBridge",
    "ODataClient",
    "MetadataParser",
    "ODataMetadata",
    "EntitySet",
    "EntityType",
    "EntityProperty",
    "FunctionImport",
    "OAuthTokenManager",
    "OAuthConfig",
    "ODataGUIDHandler",
]

__version__ = "0.1.0"