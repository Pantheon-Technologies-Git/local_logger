"""
LogDataManager - A singleton class for managing JSON log file operations.

This class implements the Singleton pattern to ensure only one instance manages
all log file operations throughout the application lifecycle.
"""

import json
import os
from pathlib import Path
from typing import Dict, Any, Optional


class LogDataManager:
    """
    Regular class for managing log data persistence to JSON files.
    
    Uses dependency injection pattern for better testability and flexibility.
    Each instance manages its own log directory and file operations.
    """
    
    def __init__(self, log_dir: Optional[Path] = None):
        """
        Initialize the LogDataManager.
        
        Args:
            log_dir (Optional[Path]): Custom log directory path. 
                                    If None, uses default project data/logs directory.
        """
        if log_dir is not None:
            self._log_dir = log_dir
        else:
            # Set up the default log directory - use absolute path from project root
            project_root = Path(__file__).parent.parent  # Go up from integration/ to local_logger/
            self._log_dir = project_root / "data" / "logs"
        
        # Ensure directory exists
        self._log_dir.mkdir(parents=True, exist_ok=True)
    
    def write_log(self, trace_id: str, log_data: Dict[str, Any]) -> None:
        """
        Write log data to a JSON file named after the trace_id.
        
        Args:
            trace_id (str): The unique identifier for the log trace
            log_data (Dict[str, Any]): The log data to write to the file
            
        Raises:
            OSError: If there's an issue writing to the file
            TypeError: If log_data is not JSON serializable
        """
        file_path = self._log_dir / f"{trace_id}.json"
        
        try:
            with open(file_path, 'w') as f:
                json.dump(log_data, f, indent=2)
        except (OSError, TypeError) as e:
            raise e
    
    def read_log(self, trace_id: str) -> Optional[Dict[str, Any]]:
        """
        Read log data from a JSON file identified by trace_id.
        
        Args:
            trace_id (str): The unique identifier for the log trace
            
        Returns:
            Optional[Dict[str, Any]]: The log data if file exists, None otherwise
            
        Raises:
            json.JSONDecodeError: If the file contains invalid JSON
        """
        file_path = self._log_dir / f"{trace_id}.json"
        
        if not file_path.exists():
            return None
            
        try:
            with open(file_path, 'r') as f:
                return json.load(f)
        except json.JSONDecodeError as e:
            raise e
