import pytest
from typing import Dict, Any, List, Optional
from read_log.orchestrator.log_read_orchestrator import LogReadOrchestrator


class MockLogDataManagerSuccess:
    """Mock LogDataManager that simulates successful log read operations."""
    
    def __init__(self, mock_logs: List[Dict[str, Any]]):
        self.mock_logs = mock_logs
        self.read_calls = []  # Track calls for verification
    
    def read_log(self, trace_id: str) -> Optional[List[Dict[str, Any]]]:
        """Mock read_log that returns predefined log data."""
        self.read_calls.append({"trace_id": trace_id})
        return self.mock_logs


def test_read_log_success_formats_narrative():
    """Test that read_log successfully formats log history into narrative string."""
    # Arrange - logs in mixed order to test sorting
    mock_logs = [
        {
            "message": "User performed action",
            "timestamp": "2025-10-05T12:30:00Z",  # ISO string timestamp
            "extras": {"action": "login", "ip": "192.168.1.1"}
        },
        {
            "message": "User started session",
            "timestamp": "2025-10-05T12:00:00Z",  # Earlier timestamp
            "extras": {"user_id": 123, "session_id": "abc-123"}
        },
        {
            "message": "User completed task",
            "timestamp": "2025-10-05T13:00:00Z",  # Latest timestamp
            "extras": {"task": "profile_update"}
        }
    ]
    
    mock_manager = MockLogDataManagerSuccess(mock_logs)
    orchestrator = LogReadOrchestrator(data_manager=mock_manager)
    
    trace_id = "user-session-123"
    
    # Act
    result = orchestrator.read_log(trace_id)
    
    # Assert
    assert result["success"] is True
    assert result["trace_id"] == trace_id
    assert "narrative" in result
    
    narrative = result["narrative"]
    
    # Verify header
    assert f"Log History for trace_id: {trace_id}" in narrative
    
    # Verify logs are sorted by timestamp (earliest first)
    lines = narrative.split('\n')
    assert "1. User started session" in narrative  # timestamp: 2025-10-05T12:00:00Z
    assert "2. User performed action" in narrative  # timestamp: 2025-10-05T12:30:00Z  
    assert "3. User completed task" in narrative   # timestamp: 2025-10-05T13:00:00Z
    
    # Verify extras are formatted properly
    assert "- user_id: 123" in narrative
    assert "- session_id: abc-123" in narrative
    assert "- action: login" in narrative
    assert "- ip: 192.168.1.1" in narrative
    assert "- task: profile_update" in narrative
    
    # Verify integration layer was called correctly
    assert len(mock_manager.read_calls) == 1
    assert mock_manager.read_calls[0]["trace_id"] == trace_id
