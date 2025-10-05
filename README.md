# 🏠 Local Logger

A feature-first, production-quality local logging system with clean architecture and dual interfaces. Write logs via REST API, read them beautifully formatted via MCP in Cursor IDE.

## 🎯 Overview

Local Logger provides a complete logging solution for local development with two complementary interfaces:

- **📝 Write Interface**: REST API for applications to send structured logs
- **📖 Read Interface**: MCP (Model Context Protocol) tool for Cursor IDE to read formatted log narratives

## 🏗️ Architecture

Built with **feature-first modular design** and **dependency injection** throughout:

```
local_logger/
├── integration/          # Data persistence layer (JSON files)
├── models/              # Shared Pydantic schemas
├── write_log/           # Write feature (REST API)
│   ├── endpoint/        # FastAPI endpoints
│   └── orchestrator/    # Business logic
├── read_log/            # Read feature (MCP)
│   ├── endpoint/        # MCP server
│   └── orchestrator/    # Narrative formatting
├── data/logs/           # Log file storage
├── logs/               # Server logs
└── local_logger        # Server management script
```

### Design Principles

- **Clean Architecture**: Clear separation between endpoint, orchestrator, and integration layers
- **Dependency Injection**: Easy testing and swappable implementations
- **Feature Isolation**: Each feature is self-contained with its own tests
- **Test-Driven Development**: Comprehensive test coverage at all layers

## 🚀 Quick Start

### 1. Installation

```bash
# Clone or download the project
cd local_logger

# Install dependencies (Python 3.11 required)
pip3.11 install -r requirements.txt
```

### 2. Start Servers

```bash
# Start both servers (Write API + MCP)
./local_logger start

# Or simply
./local_logger
```

### 3. Write Your First Log

```bash
curl -X POST http://127.0.0.1:8765/log \
  -H "Content-Type: application/json" \
  -d '{
    "trace_id": "my-session-001",
    "level": "INFO",
    "message": "User logged in successfully",
    "timestamp": "2025-10-05T12:00:00Z",
    "data": {"user_id": 123, "ip": "192.168.1.1"}
  }'
```

### 4. Read Logs in Cursor

Use the MCP tool `read_logs_tool` with `trace_id: "my-session-001"` to get:

```
Log History for trace_id: my-session-001

1. User logged in successfully
   - user_id: 123
   - ip: 192.168.1.1
```

## 📊 Server Management

The `local_logger` script provides easy server management:

```bash
./local_logger start    # Start both servers (kills existing first)
./local_logger stop     # Stop all servers
./local_logger restart  # Restart servers (same as start)
./local_logger status   # Check server status
./local_logger help     # Show help
```

### Server Configuration

- **Write API**: `http://127.0.0.1:8765` (FastAPI with auto-reload)
- **Read MCP**: `http://127.0.0.1:8766/sse` (MCP over HTTP)
- **Documentation**: `http://127.0.0.1:8765/docs`
- **Logs**: `logs/write_api.log` and `logs/mcp_server.log`

## 📝 Write API Usage

### Log Entry Schema

```json
{
  "trace_id": "string",           // Required: Unique session/trace identifier
  "level": "INFO",                // Optional: DEBUG, INFO, WARN, ERROR
  "message": "string",            // Required: Log message
  "timestamp": "2025-10-05T12:00:00Z", // Optional: ISO timestamp
  "data": {                       // Optional: Structured metadata
    "key": "value"
  }
}
```

### Examples

**Basic Log:**
```bash
curl -X POST http://127.0.0.1:8765/log \
  -H "Content-Type: application/json" \
  -d '{"trace_id": "session-123", "message": "Process started"}'
```

**Detailed Log:**
```bash
curl -X POST http://127.0.0.1:8765/log \
  -H "Content-Type: application/json" \
  -d '{
    "trace_id": "debug-session",
    "level": "ERROR",
    "message": "Database connection failed",
    "timestamp": "2025-10-05T12:30:00Z",
    "data": {
      "error_code": "DB_CONN_TIMEOUT",
      "retry_count": 3,
      "database": "users_db"
    }
  }'
```

## 📖 Read Interface (MCP)

### Cursor IDE Integration

1. **Configure MCP** in `~/.cursor/mcp.json`:
```json
{
  "mcpServers": {
    "local_logger_mcp": {
      "url": "http://127.0.0.1:8766/sse",
      "enabled": true,
      "name": "Local Logger MCP"
    }
  }
}
```

2. **Restart Cursor** to load the MCP server

3. **Use the tool** `read_logs_tool` with parameters:
   - `trace_id`: Required string
   - `since`: Optional ISO timestamp filter
   - `limit`: Optional number (default: 200)

### Example Output

Input: `read_logs_tool(trace_id="debug-session")`

Output:
```
Log History for trace_id: debug-session

1. Process started
   - timestamp: 2025-10-05T12:00:00Z

2. User authentication successful
   - user_id: 123
   - method: oauth
   - timestamp: 2025-10-05T12:15:00Z

3. Database connection failed
   - error_code: DB_CONN_TIMEOUT
   - retry_count: 3
   - database: users_db
   - timestamp: 2025-10-05T12:30:00Z
```

## 🧪 Testing

Comprehensive test suite with multiple layers:

```bash
# Run all tests
python3.11 -m pytest -v

# Test specific layers
python3.11 -m pytest integration/tests/ -v     # Integration layer
python3.11 -m pytest write_log/orchestrator/tests/ -v  # Write orchestrator
python3.11 -m pytest read_log/orchestrator/tests/ -v   # Read orchestrator
python3.11 -m pytest read_log/endpoint/tests/ -v       # MCP endpoint
```

### Testing Philosophy

- **Unit Tests**: Mock dependencies, test business logic
- **Integration Tests**: Real file I/O with temporary directories
- **End-to-End Tests**: Full system testing via actual API/MCP calls
- **One Test Per File**: Clear, focused test organization

## 📁 Data Storage

### Log File Format

Logs are stored as JSON arrays in `data/logs/{trace_id}.json`:

```json
[
  {
    "message": "User logged in successfully",
    "timestamp": "2025-10-05T12:00:00Z",
    "extras": {
      "user_id": 123,
      "ip": "192.168.1.1"
    }
  }
]
```

### Key Features

- **Automatic Sorting**: Logs displayed chronologically by timestamp
- **Flexible Schema**: `extras` field accepts any structured data
- **File-per-Trace**: Each `trace_id` gets its own JSON file
- **Human Readable**: Pretty-printed JSON for easy debugging

## 🔧 Development

### Project Structure

- **Feature-First**: Each feature (`write_log`, `read_log`) is self-contained
- **Dependency Injection**: Easy mocking and testing
- **Layer Separation**: Endpoint → Orchestrator → Integration → Storage

### Adding New Features

1. Create feature directory: `new_feature/`
2. Add orchestrator: `new_feature/orchestrator/`
3. Add endpoint: `new_feature/endpoint/`
4. Add tests: `new_feature/*/tests/`
5. Follow existing patterns for consistency

### Dependencies

- **FastAPI**: Web framework for REST API
- **FastMCP**: Model Context Protocol server
- **Pydantic**: Data validation and serialization
- **Uvicorn**: ASGI server
- **Pytest**: Testing framework

## 🚨 Troubleshooting

### Common Issues

**Servers won't start:**
```bash
./local_logger status  # Check current status
./local_logger stop    # Force stop
./local_logger start   # Clean start
```

**Port conflicts:**
- Write API uses port 8765
- MCP server uses port 8766
- Check `local_logger` script to modify ports

**MCP not working in Cursor:**
1. Verify server is running: `./local_logger status`
2. Check MCP config: `~/.cursor/mcp.json`
3. Restart Cursor IDE
4. Check server logs: `logs/mcp_server.log`

**Import errors:**
- Ensure Python 3.11 is used: `python3.11 --version`
- Install dependencies: `pip3.11 install -r requirements.txt`

### Logs and Debugging

- **Server logs**: `logs/write_api.log`, `logs/mcp_server.log`
- **Data files**: `data/logs/{trace_id}.json`
- **Test output**: Run with `-v` flag for verbose output

## 🎯 Use Cases

### Development Debugging
```python
import requests

# Log debug information
requests.post("http://127.0.0.1:8765/log", json={
    "trace_id": "debug-session",
    "message": "Variable state",
    "data": {"user_count": 42, "memory_usage": "1.2GB"}
})

# Read in Cursor with read_logs_tool(trace_id="debug-session")
```

### Application Monitoring
```python
# Log application events
def log_event(trace_id, event, **data):
    requests.post("http://127.0.0.1:8765/log", json={
        "trace_id": trace_id,
        "message": event,
        "timestamp": datetime.utcnow().isoformat() + "Z",
        "data": data
    })

log_event("user-123", "Login successful", method="oauth", ip="192.168.1.1")
log_event("user-123", "Page viewed", page="/dashboard", load_time=1.2)
```

### Testing and CI/CD
```bash
# Log test results
curl -X POST http://127.0.0.1:8765/log \
  -d '{"trace_id": "test-run-456", "message": "Test completed", 
       "data": {"passed": 42, "failed": 1, "duration": "2.3s"}}'

# Review in Cursor
# read_logs_tool(trace_id="test-run-456")
```

## 📄 License

This project is designed for local development use. Modify and extend as needed for your specific requirements.

---

**Built with ❤️ for developers who want clean, testable logging with beautiful IDE integration.**
