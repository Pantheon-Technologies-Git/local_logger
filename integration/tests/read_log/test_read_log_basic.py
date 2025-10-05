import pytest
import json
import tempfile
from pathlib import Path
from integration.log_data_manager import LogDataManager


def test_read_log_returns_json_content():
    """Test that read_log returns the correct JSON content for a given trace_id."""
    # Arrange
    with tempfile.TemporaryDirectory() as temp_dir:
        # Create a temporary log directory for testing
        log_dir = Path(temp_dir) / "logs"
        log_dir.mkdir()
        
        # Get instance and set test directory
        manager = LogDataManager(log_dir=log_dir)
        
        trace_id = "test-read-456"
        test_data = {
            "level": "ERROR",
            "message": "Test error message",
            "timestamp": "2025-10-05T12:30:00Z",
            "data": {"error_code": 500}
        }
        
        # Create test file manually
        test_file = log_dir / f"{trace_id}.json"
        with open(test_file, 'w') as f:
            json.dump(test_data, f)
        
        # Act
        result = manager.read_log(trace_id)
        
        # Assert
        assert result == test_data, "Read data should match the original data"
