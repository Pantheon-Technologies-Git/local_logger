import pytest
from read_log.endpoint.mcp_read_endpoint import get_mcp_server
from read_log.orchestrator.log_read_orchestrator import LogReadOrchestrator


def test_mcp_server_creation():
    """Test that FastMCP server can be created successfully."""
    # Arrange & Act
    mcp_server = get_mcp_server()
    
    # Assert
    assert mcp_server is not None
    assert mcp_server.name == "LocalLogMCP"


def test_mcp_server_with_custom_orchestrator():
    """Test that FastMCP server accepts custom orchestrator via dependency injection."""
    # Arrange
    custom_orchestrator = LogReadOrchestrator()
    
    # Act
    mcp_server = get_mcp_server(orchestrator=custom_orchestrator)
    
    # Assert
    assert mcp_server is not None
    assert mcp_server.name == "LocalLogMCP"
