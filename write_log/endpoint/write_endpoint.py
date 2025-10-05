"""
FastAPI Write Endpoint - REST API interface for writing log entries.

This endpoint layer provides a clean HTTP interface that delegates business logic
to the orchestrator layer, maintaining separation of concerns.
"""

from typing import Dict, Any, Optional
from fastapi import FastAPI, HTTPException
from models.log_models import LogRequest
from write_log.orchestrator.log_write_orchestrator import LogWriteOrchestrator


def create_write_app(orchestrator: Optional[LogWriteOrchestrator] = None) -> FastAPI:
    """
    Create the FastAPI application for log write operations.
    
    Args:
        orchestrator (Optional[LogWriteOrchestrator]): The orchestrator to use.
                                                     If None, creates a default instance.
    
    Returns:
        FastAPI: The configured FastAPI application
        
    Why Dependency Injection at the App Level?
    - Allows easy testing with mock orchestrators
    - Maintains clean separation between HTTP layer and business logic
    - Makes the endpoint testable without complex mocking
    """
    app = FastAPI(title="Local Log Write API", version="1.0.0")
    
    # Use dependency injection - default orchestrator if none provided
    _orchestrator = orchestrator or LogWriteOrchestrator()
    
    @app.post("/log")
    async def write_log(request: LogRequest) -> Dict[str, Any]:
        """
        Write a log entry for the specified trace_id.
        
        Args:
            request (LogRequest): The log entry data
            
        Returns:
            Dict[str, Any]: Success/error response from orchestrator
            
        Raises:
            HTTPException: 500 if the orchestrator reports failure
        """
        # Extract data from request
        log_data = {
            "level": request.level,
            "message": request.message
        }
        
        # Add optional fields if provided
        if request.timestamp:
            log_data["timestamp"] = request.timestamp
        if request.data:
            log_data["data"] = request.data
        
        # Delegate to orchestrator
        result = _orchestrator.write_log(request.trace_id, log_data)
        
        # Handle orchestrator response
        if not result["success"]:
            raise HTTPException(status_code=500, detail=result)
        
        return result
    
    return app
