import pytest
from typing import Dict, Any, List, Optional
from read_log.orchestrator.log_read_orchestrator import LogReadOrchestrator


class MockLogDataManagerEmpty:
    """Mock LogDataManager that simulates no logs found."""
    
    def __init__(self):
        self.read_calls = []  # Track calls for verification
    
    def read_log(self, trace_id: str) -> Optional[List[Dict[str, Any]]]:
        """Mock read_log that returns None (no logs found)."""
        self.read_calls.append({"trace_id": trace_id})
        return None


def test_read_log_handles_nonexistent_trace():
    """Test that read_log handles nonexistent trace_id gracefully."""
    # Arrange
    mock_manager = MockLogDataManagerEmpty()
    orchestrator = LogReadOrchestrator(data_manager=mock_manager)
    
    trace_id = "nonexistent-trace-456"
    
    # Act
    result = orchestrator.read_log(trace_id)
    
    # Assert
    assert result["success"] is True  # Still successful, just no logs
    assert result["trace_id"] == trace_id
    assert "narrative" in result
    
    narrative = result["narrative"]
    
    # Verify appropriate message for no logs
    assert f"Log History for trace_id: {trace_id}" in narrative
    assert "No logs found" in narrative
    
    # Verify integration layer was called
    assert len(mock_manager.read_calls) == 1
    assert mock_manager.read_calls[0]["trace_id"] == trace_id
