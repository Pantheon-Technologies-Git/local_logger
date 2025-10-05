import pytest
from typing import Dict, Any, List, Optional
from read_log.orchestrator.log_read_orchestrator import LogReadOrchestrator


class MockLogDataManagerError:
    """Mock LogDataManager that simulates read operation failures."""
    
    def __init__(self, error_to_raise: Exception):
        self.error_to_raise = error_to_raise
        self.read_calls = []  # Track calls for verification
    
    def read_log(self, trace_id: str) -> Optional[List[Dict[str, Any]]]:
        """Mock read_log that raises an exception - simulates file I/O errors."""
        self.read_calls.append({"trace_id": trace_id})
        raise self.error_to_raise


def test_read_log_handles_integration_error():
    """Test that read_log properly handles and returns error when integration layer fails."""
    # Arrange
    expected_error = OSError("File system error")
    mock_manager = MockLogDataManagerError(error_to_raise=expected_error)
    orchestrator = LogReadOrchestrator(data_manager=mock_manager)
    
    trace_id = "error-trace-789"
    
    # Act
    result = orchestrator.read_log(trace_id)
    
    # Assert
    assert result["success"] is False
    assert result["trace_id"] == trace_id
    assert "error" in result
    assert "File system error" in result["error"]
    
    # Verify the mock was called
    assert len(mock_manager.read_calls) == 1
    assert mock_manager.read_calls[0]["trace_id"] == trace_id
