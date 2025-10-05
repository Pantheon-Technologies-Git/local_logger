"""
LogReadOrchestrator - Business logic layer for reading and formatting log entries.

This orchestrator sits between the endpoint layer and the integration layer,
handling log retrieval, sorting, and narrative formatting for log read operations.
"""

from typing import Dict, Any, List, Optional
from integration.log_data_manager import LogDataManager


class LogReadOrchestrator:
    """
    Orchestrator for log read operations.
    
    Uses Dependency Injection for better testability and flexibility:
    - Can accept any LogDataManager implementation
    - Easy to test with mock implementations
    - Handles narrative formatting and error processing
    - Sorts logs chronologically for readable output
    """
    
    def __init__(self, data_manager: Optional[LogDataManager] = None):
        """
        Initialize the orchestrator with dependency injection.
        
        Args:
            data_manager (Optional[LogDataManager]): The data manager to use.
                                                   If None, creates a default instance.
        """
        self._data_manager = data_manager or LogDataManager()
    
    def read_log(self, trace_id: str) -> Dict[str, Any]:
        """
        Process a log read request and format into narrative string.
        
        Args:
            trace_id (str): The unique identifier for the log trace
            
        Returns:
            Dict[str, Any]: Response containing success status and narrative text
            
        Response Format:
            Success: {"success": True, "trace_id": str, "narrative": str}
            Error: {"success": False, "trace_id": str, "error": str}
        """
        try:
            # Get logs from integration layer
            logs = self._data_manager.read_log(trace_id)
            
            # Format narrative
            if logs is None or len(logs) == 0:
                narrative = self._format_empty_narrative(trace_id)
            else:
                narrative = self._format_log_narrative(trace_id, logs)
            
            # Return success response
            return {
                "success": True,
                "trace_id": trace_id,
                "narrative": narrative
            }
            
        except Exception as e:
            # Handle integration layer errors
            return {
                "success": False,
                "trace_id": trace_id,
                "error": f"Failed to read logs: {str(e)}"
            }
    
    def _format_empty_narrative(self, trace_id: str) -> str:
        """Format narrative for when no logs are found."""
        return f"Log History for trace_id: {trace_id}\n\nNo logs found for this trace."
    
    def _format_log_narrative(self, trace_id: str, logs: List[Dict[str, Any]]) -> str:
        """
        Format logs into a readable narrative string.
        
        Args:
            trace_id (str): The trace identifier
            logs (List[Dict[str, Any]]): List of log entries
            
        Returns:
            str: Formatted narrative string
        """
        # Sort logs by timestamp (earliest first)
        # Handle both ISO string timestamps and fallback for missing timestamps
        def get_sort_key(log):
            timestamp = log.get('timestamp', '')
            if isinstance(timestamp, str):
                return timestamp  # ISO strings sort lexicographically in chronological order
            return str(timestamp)  # Convert any other type to string for consistent sorting
        
        sorted_logs = sorted(logs, key=get_sort_key)
        
        # Start with header
        narrative_lines = [f"Log History for trace_id: {trace_id}", ""]
        
        # Format each log entry
        for i, log in enumerate(sorted_logs, 1):
            message = log.get('message', 'No message')
            narrative_lines.append(f"{i}. {message}")
            
            # Add extras as indented key-value pairs (but NOT timestamp)
            extras = log.get('extras', {})
            
            # Add other extras (timestamp is used for sorting but not displayed)
            for key, value in extras.items():
                narrative_lines.append(f"   - {key}: {value}")
            
            # Add blank line between entries (except after last entry)
            if i < len(sorted_logs):
                narrative_lines.append("")
        
        return "\n".join(narrative_lines)
