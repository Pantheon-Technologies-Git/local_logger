import pytest
import json
import tempfile
import os
from pathlib import Path
from integration.log_data_manager import LogDataManager


def test_write_log_creates_json_file():
    """Test that write_log creates a JSON file with the correct name and content."""
    # Arrange
    with tempfile.TemporaryDirectory() as temp_dir:
        # Create a temporary log directory for testing
        log_dir = Path(temp_dir) / "logs"
        log_dir.mkdir()
        
        # Get instance and set test directory
        manager = LogDataManager(log_dir=log_dir)
        
        trace_id = "test-trace-123"
        test_data = {
            "level": "INFO",
            "message": "Test log message",
            "timestamp": "2025-10-05T12:00:00Z",
            "data": {"key": "value"}
        }
        
        # Act
        manager.write_log(trace_id, test_data)
        
        # Assert
        expected_file = log_dir / f"{trace_id}.json"
        assert expected_file.exists(), f"Expected file {expected_file} to exist"
        
        # Verify content
        with open(expected_file, 'r') as f:
            saved_data = json.load(f)
        
        assert saved_data == test_data, "Saved data should match input data"
