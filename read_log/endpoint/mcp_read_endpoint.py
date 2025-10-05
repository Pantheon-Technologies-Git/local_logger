"""
MCP Read Endpoint - Model Context Protocol interface for reading log entries.

This endpoint provides a clean MCP interface using FastMCP that delegates business logic
to the orchestrator layer, maintaining separation of concerns.
"""

from typing import Dict, Any, Optional
from fastmcp import FastMCP
from read_log.orchestrator.log_read_orchestrator import LogReadOrchestrator


def get_mcp_server(orchestrator: Optional[LogReadOrchestrator] = None) -> FastMCP:
    """
    Create the FastMCP server for log read operations.
    
    Args:
        orchestrator (Optional[LogReadOrchestrator]): The orchestrator to use.
                                                    If None, creates a default instance.
    
    Returns:
        FastMCP: The configured FastMCP server
        
    Why Dependency Injection at the Server Level?
    - Allows easy testing with mock orchestrators
    - Maintains clean separation between MCP layer and business logic
    - Makes the endpoint testable without complex mocking
    - Follows the same pattern as our FastAPI endpoint
    """
    # Create FastMCP server with descriptive name
    mcp = FastMCP(name="LocalLogMCP")
    
    # Use dependency injection - default orchestrator if none provided
    _orchestrator = orchestrator or LogReadOrchestrator()
    
    @mcp.tool()
    def read_logs_tool(
        trace_id: str,
        since: Optional[str] = None,
        limit: int = 200
    ) -> str:
        """
        Read and format log history for a given trace_id.
        
        This tool retrieves logs from the local logging system and formats them
        into a readable narrative showing the chronological history of events.
        
        Args:
            trace_id: The unique identifier for the log trace to read
            since: ISO timestamp to filter logs newer than this time (future feature)
            limit: Maximum number of log entries to return (future feature)
            
        Returns:
            A formatted narrative string showing the log history, or error message if failed
            
        Example Usage:
            read_logs_tool(trace_id="user-session-123")
            
        Example Response:
            "Log History for trace_id: user-session-123\n\n1. User started session\n   - user_id: 123\n   - session_id: abc-123"
        """
        # Delegate to orchestrator (currently ignores since/limit - future enhancement)
        result = _orchestrator.read_log(trace_id)
        
        # Return just the narrative string for better display in Cursor
        if result["success"]:
            return result["narrative"]
        else:
            return f"Error reading logs for trace_id '{trace_id}': {result['error']}"
    
    return mcp
