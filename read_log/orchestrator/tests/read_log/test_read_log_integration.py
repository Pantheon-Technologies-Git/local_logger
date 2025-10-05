import pytest
import tempfile
import json
from pathlib import Path
from read_log.orchestrator.log_read_orchestrator import LogReadOrchestrator
from integration.log_data_manager import LogDataManager


def test_read_log_integration_with_correct_schema():
    """Integration test using real LogDataManager with correct log schema format."""
    # Arrange - create temporary directory for test
    with tempfile.TemporaryDirectory() as temp_dir:
        log_dir = Path(temp_dir) / "logs"
        log_dir.mkdir()
        
        # Create test logs in the CORRECT schema format
        trace_id = "integration-test-trace"
        test_logs = [
            {
                "message": "User performed action",
                "timestamp": "2025-10-05T12:30:00Z",  # ISO string timestamp
                "extras": {"action": "login", "ip": "192.168.1.1"}  # "extras" not "data"
            },
            {
                "message": "User started session",
                "timestamp": "2025-10-05T12:00:00Z",  # Earlier timestamp
                "extras": {"user_id": 123, "session_id": "abc-123"}
            },
            {
                "message": "User completed task",
                "timestamp": "2025-10-05T13:00:00Z",  # Latest timestamp
                "extras": {"task": "profile_update", "result": "success"}
            }
        ]
        
        # Write test log file manually in correct format
        log_file = log_dir / f"{trace_id}.json"
        with open(log_file, 'w') as f:
            json.dump(test_logs, f, indent=2)
        
        # Create orchestrator with real data manager using test directory
        data_manager = LogDataManager(log_dir=log_dir)
        orchestrator = LogReadOrchestrator(data_manager=data_manager)
        
        # Act
        result = orchestrator.read_log(trace_id)
        
        # Assert
        assert result["success"] is True
        assert result["trace_id"] == trace_id
        assert "narrative" in result
        
        narrative = result["narrative"]
        print("\n=== GENERATED NARRATIVE ===")
        print(narrative)
        print("=== END NARRATIVE ===\n")
        
        # Verify header
        assert f"Log History for trace_id: {trace_id}" in narrative
        
        # Verify logs are sorted by timestamp (earliest first)
        lines = narrative.split('\n')
        
        # Find the numbered entries to verify order
        entry_lines = [line for line in lines if line.startswith(('1.', '2.', '3.'))]
        assert len(entry_lines) == 3
        
        # Verify correct chronological order
        assert "1. User started session" in entry_lines[0]  # timestamp: 2025-10-05T12:00:00Z
        assert "2. User performed action" in entry_lines[1]  # timestamp: 2025-10-05T12:30:00Z
        assert "3. User completed task" in entry_lines[2]   # timestamp: 2025-10-05T13:00:00Z
        
        # Verify extras are formatted properly
        assert "- user_id: 123" in narrative
        assert "- session_id: abc-123" in narrative
        assert "- action: login" in narrative
        assert "- ip: 192.168.1.1" in narrative
        assert "- task: profile_update" in narrative
        assert "- result: success" in narrative
        
        # Verify timestamps are NOT included in output (used only for sorting)
        assert "timestamp:" not in narrative


def test_read_log_integration_empty_trace():
    """Integration test for nonexistent trace_id."""
    # Arrange
    with tempfile.TemporaryDirectory() as temp_dir:
        log_dir = Path(temp_dir) / "logs"
        log_dir.mkdir()
        
        data_manager = LogDataManager(log_dir=log_dir)
        orchestrator = LogReadOrchestrator(data_manager=data_manager)
        
        # Act
        result = orchestrator.read_log("nonexistent-trace")
        
        # Assert
        assert result["success"] is True
        assert result["trace_id"] == "nonexistent-trace"
        assert "No logs found" in result["narrative"]
