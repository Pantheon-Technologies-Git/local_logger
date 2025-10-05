"""
LogWriteOrchestrator - Business logic layer for writing log entries.

This orchestrator sits between the endpoint layer and the integration layer,
handling business logic, validation, and error processing for log write operations.
"""

from typing import Dict, Any, Optional
from integration.log_data_manager import LogDataManager


class LogWriteOrchestrator:
    """
    Orchestrator for log write operations.
    
    Uses Dependency Injection for better testability and flexibility:
    - Can accept any LogDataManager implementation
    - Easy to test with mock implementations
    - Loose coupling between layers
    - Clear dependency management
    """
    
    def __init__(self, data_manager: Optional[LogDataManager] = None):
        """
        Initialize the orchestrator with dependency injection.
        
        Args:
            data_manager (Optional[LogDataManager]): The data manager to use.
                                                   If None, creates a default instance.
        """
        self._data_manager = data_manager or LogDataManager()
    
    def write_log(self, trace_id: str, log_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Process a log write request through the integration layer.
        
        Args:
            trace_id (str): The unique identifier for the log trace
            log_data (Dict[str, Any]): The log data to write
            
        Returns:
            Dict[str, Any]: Response containing success status and relevant information
            
        Response Format:
            Success: {"success": True, "trace_id": str, "message": str}
            Error: {"success": False, "trace_id": str, "error": str}
        """
        try:
            # Delegate to integration layer
            self._data_manager.write_log(trace_id, log_data)
            
            # Return success response
            return {
                "success": True,
                "trace_id": trace_id,
                "message": f"Log successfully written for trace {trace_id}"
            }
            
        except (OSError, TypeError) as e:
            # Handle integration layer errors
            return {
                "success": False,
                "trace_id": trace_id,
                "error": f"Failed to write log: {str(e)}"
            }
        except Exception as e:
            # Handle unexpected errors
            return {
                "success": False,
                "trace_id": trace_id,
                "error": f"Unexpected error: {str(e)}"
            }
