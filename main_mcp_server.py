"""
Main entry point for the Local Logger MCP Server.

This file is a lightweight launcher that starts the MCP server for log reading operations.
It imports the server definition and runs it over stdio for Cursor integration.
"""

from read_log.endpoint.mcp_read_endpoint import get_mcp_server


def main():
    """
    Start the MCP server for local log reading.
    
    This function:
    1. Gets the MCP server definition with default orchestrator
    2. Starts the server over HTTP transport (consistent with other MCP servers)
    3. Keeps running until client disconnects
    
    The server will be accessible to MCP clients like Cursor IDE.
    """
    print("🚀 Starting Local Logger MCP Server...")
    print("📖 Available Tools: read_logs_tool")
    print("🔌 Transport: HTTP (consistent with other MCP servers)")
    print("🌐 Server URL: http://127.0.0.1:8766/sse")
    
    # Get MCP server with default orchestrator
    mcp_server = get_mcp_server()
    
    # Run server over HTTP transport on port 8766
    mcp_server.run(transport="sse", port=8766)


if __name__ == "__main__":
    main()
