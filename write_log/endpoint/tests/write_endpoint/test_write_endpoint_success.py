import pytest
from fastapi.testclient import TestClient
from typing import Dict, Any
from write_log.endpoint.write_endpoint import create_write_app


class MockLogWriteOrchestratorSuccess:
    """Mock orchestrator that simulates successful log write operations."""
    
    def __init__(self):
        self.write_calls = []  # Track calls for verification
    
    def write_log(self, trace_id: str, log_data: Dict[str, Any]) -> Dict[str, Any]:
        """Mock write_log that returns success response."""
        self.write_calls.append({"trace_id": trace_id, "log_data": log_data})
        return {
            "success": True,
            "trace_id": trace_id,
            "message": f"Log successfully written for trace {trace_id}"
        }


def test_write_log_endpoint_success():
    """Test that POST /log endpoint successfully processes log write requests."""
    # Arrange
    mock_orchestrator = MockLogWriteOrchestratorSuccess()
    app = create_write_app(orchestrator=mock_orchestrator)
    client = TestClient(app)
    
    log_request = {
        "trace_id": "api-test-123",
        "level": "INFO",
        "message": "API test message",
        "timestamp": "2025-10-05T12:00:00Z"
    }
    
    # Act
    response = client.post("/log", json=log_request)
    
    # Assert
    assert response.status_code == 200
    
    response_data = response.json()
    assert response_data["success"] is True
    assert response_data["trace_id"] == "api-test-123"
    assert "message" in response_data
    
    # Verify orchestrator was called correctly
    assert len(mock_orchestrator.write_calls) == 1
    call = mock_orchestrator.write_calls[0]
    assert call["trace_id"] == "api-test-123"
    assert call["log_data"]["level"] == "INFO"
    assert call["log_data"]["message"] == "API test message"
