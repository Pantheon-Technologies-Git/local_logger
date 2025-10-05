"""
Shared Pydantic models for the local logger system.

These models define the data contracts used across different layers
of the application for consistency and validation.
"""

from typing import Dict, Any, Optional
from pydantic import BaseModel, Field, ConfigDict


class LogRequest(BaseModel):
    """Request model for log write operations via REST API."""
    
    trace_id: str = Field(..., description="Unique identifier for the log trace")
    level: str = Field("INFO", description="Log level: DEBUG, INFO, WARN, ERROR")
    message: str = Field(..., description="The log message content")
    timestamp: Optional[str] = Field(None, description="ISO timestamp (auto-generated if not provided)")
    data: Optional[Dict[str, Any]] = Field(None, description="Optional structured metadata")
    
    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "trace_id": "user-session-123",
                "level": "INFO",
                "message": "User logged in successfully",
                "timestamp": "2025-10-05T12:00:00Z",
                "data": {"user_id": 456, "ip_address": "192.168.1.1"}
            }
        }
    )
