import pytest
from fastapi.testclient import TestClient
from typing import Dict, Any
from write_log.endpoint.write_endpoint import create_write_app


class MockLogWriteOrchestratorError:
    """Mock orchestrator that simulates log write operation failures."""
    
    def __init__(self):
        self.write_calls = []  # Track calls for verification
    
    def write_log(self, trace_id: str, log_data: Dict[str, Any]) -> Dict[str, Any]:
        """Mock write_log that returns error response."""
        self.write_calls.append({"trace_id": trace_id, "log_data": log_data})
        return {
            "success": False,
            "trace_id": trace_id,
            "error": "Failed to write log: Permission denied"
        }


def test_write_log_endpoint_handles_orchestrator_error():
    """Test that POST /log endpoint properly handles orchestrator errors."""
    # Arrange
    mock_orchestrator = MockLogWriteOrchestratorError()
    app = create_write_app(orchestrator=mock_orchestrator)
    client = TestClient(app)
    
    log_request = {
        "trace_id": "api-error-test",
        "level": "ERROR",
        "message": "API error test message"
    }
    
    # Act
    response = client.post("/log", json=log_request)
    
    # Assert
    assert response.status_code == 500  # Internal server error when orchestrator fails
    
    response_data = response.json()
    # FastAPI wraps error responses in a "detail" field
    error_detail = response_data["detail"]
    assert error_detail["success"] is False
    assert error_detail["trace_id"] == "api-error-test"
    assert "error" in error_detail
    assert "Permission denied" in error_detail["error"]
    
    # Verify orchestrator was called
    assert len(mock_orchestrator.write_calls) == 1
    call = mock_orchestrator.write_calls[0]
    assert call["trace_id"] == "api-error-test"
