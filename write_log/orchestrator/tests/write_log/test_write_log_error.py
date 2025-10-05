import pytest
from typing import Dict, Any
from write_log.orchestrator.log_write_orchestrator import LogWriteOrchestrator


class MockLogDataManagerError:
    """Mock LogDataManager that simulates write operation failures."""
    
    def __init__(self, error_to_raise: Exception):
        self.error_to_raise = error_to_raise
        self.write_calls = []  # Track calls for verification
    
    def write_log(self, trace_id: str, log_data: Dict[str, Any]) -> None:
        """Mock write_log that raises an exception - simulates file I/O errors."""
        self.write_calls.append({"trace_id": trace_id, "log_data": log_data})
        raise self.error_to_raise


def test_write_log_handles_integration_error():
    """Test that write_log properly handles and returns error when integration layer fails."""
    # Arrange
    expected_error = OSError("Permission denied")
    mock_manager = MockLogDataManagerError(error_to_raise=expected_error)
    orchestrator = LogWriteOrchestrator(data_manager=mock_manager)
    
    trace_id = "test-trace-error"
    log_data = {
        "level": "ERROR",
        "message": "Test error message"
    }
    
    # Act
    result = orchestrator.write_log(trace_id, log_data)
    
    # Assert
    assert result["success"] is False
    assert result["trace_id"] == trace_id
    assert "error" in result
    assert "Permission denied" in result["error"]
    
    # Verify the mock was called
    assert len(mock_manager.write_calls) == 1
    assert mock_manager.write_calls[0]["trace_id"] == trace_id
    assert mock_manager.write_calls[0]["log_data"] == log_data
