import pytest
from typing import Dict, Any
from write_log.orchestrator.log_write_orchestrator import LogWriteOrchestrator


class MockLogDataManagerSuccess:
    """Mock LogDataManager that simulates successful write operations."""
    
    def __init__(self):
        self.write_calls = []  # Track calls for verification
    
    def write_log(self, trace_id: str, log_data: Dict[str, Any]) -> None:
        """Mock write_log that just records the call - no actual file I/O."""
        self.write_calls.append({"trace_id": trace_id, "log_data": log_data})
        # Successful write - no return value, no exception


def test_write_log_success():
    """Test that write_log successfully processes and returns success result."""
    # Arrange
    mock_manager = MockLogDataManagerSuccess()
    orchestrator = LogWriteOrchestrator(data_manager=mock_manager)
    
    trace_id = "test-trace-123"
    log_data = {
        "level": "INFO",
        "message": "Test log message",
        "timestamp": "2025-10-05T12:00:00Z"
    }
    
    # Act
    result = orchestrator.write_log(trace_id, log_data)
    
    # Assert
    assert result["success"] is True
    assert result["trace_id"] == trace_id
    assert "message" in result
    
    # Verify the mock was called correctly
    assert len(mock_manager.write_calls) == 1
    assert mock_manager.write_calls[0]["trace_id"] == trace_id
    assert mock_manager.write_calls[0]["log_data"] == log_data
