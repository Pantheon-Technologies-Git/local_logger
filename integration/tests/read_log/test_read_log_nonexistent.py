import pytest
import tempfile
from pathlib import Path
from integration.log_data_manager import LogDataManager


def test_read_log_nonexistent_file_returns_none():
    """Test that read_log returns None when the trace_id file doesn't exist."""
    # Arrange
    with tempfile.TemporaryDirectory() as temp_dir:
        # Create a temporary log directory for testing
        log_dir = Path(temp_dir) / "logs"
        log_dir.mkdir()
        
        # Get instance and set test directory
        manager = LogDataManager(log_dir=log_dir)
        
        trace_id = "nonexistent-trace"
        
        # Act
        result = manager.read_log(trace_id)
        
        # Assert
        assert result is None, "Should return None when file doesn't exist"
