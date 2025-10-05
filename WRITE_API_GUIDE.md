# 📝 Write API Usage Guide

A developer-focused guide for integrating with the Local Logger Write API. This guide covers everything you need to know to send logs from your applications.

## 🚀 Quick Start

### 1. Verify Server is Running

```bash
# Check if the write API is available
curl http://127.0.0.1:8765/docs

# Or start the server if needed
./local_logger start
```

### 2. Send Your First Log

```bash
curl -X POST http://127.0.0.1:8765/log \
  -H "Content-Type: application/json" \
  -d '{
    "trace_id": "my-first-log",
    "message": "Hello from my application!"
  }'
```

### 3. Verify It Worked

```json
{
  "success": true,
  "trace_id": "my-first-log",
  "message": "Log successfully written for trace my-first-log"
}
```

## 📊 API Reference

### Endpoint
```
POST http://127.0.0.1:8765/log
Content-Type: application/json
```

### Request Schema

| Field | Type | Required | Default | Description |
|-------|------|----------|---------|-------------|
| `trace_id` | string | ✅ Yes | - | Unique identifier to group related logs |
| `message` | string | ✅ Yes | - | The log message content |
| `level` | string | ❌ No | "INFO" | Log level: DEBUG, INFO, WARN, ERROR |
| `timestamp` | string | ❌ No | auto-generated | ISO 8601 timestamp |
| `data` | object | ❌ No | null | Additional structured data |

### Response Schema

**Success (200):**
```json
{
  "success": true,
  "trace_id": "your-trace-id",
  "message": "Log successfully written for trace your-trace-id"
}
```

**Error (500):**
```json
{
  "detail": {
    "success": false,
    "trace_id": "your-trace-id",
    "error": "Failed to write log: [error details]"
  }
}
```

## 🎯 Usage Examples

### Basic Logging

**Minimal Log:**
```bash
curl -X POST http://127.0.0.1:8765/log \
  -H "Content-Type: application/json" \
  -d '{
    "trace_id": "session-123",
    "message": "User logged in"
  }'
```

**With Log Level:**
```bash
curl -X POST http://127.0.0.1:8765/log \
  -H "Content-Type: application/json" \
  -d '{
    "trace_id": "session-123",
    "level": "INFO",
    "message": "User authentication successful"
  }'
```

### Advanced Logging

**With Structured Data:**
```bash
curl -X POST http://127.0.0.1:8765/log \
  -H "Content-Type: application/json" \
  -d '{
    "trace_id": "session-123",
    "level": "INFO",
    "message": "User profile updated",
    "data": {
      "user_id": 456,
      "fields_changed": ["email", "phone"],
      "ip_address": "192.168.1.100"
    }
  }'
```

**Error Logging:**
```bash
curl -X POST http://127.0.0.1:8765/log \
  -H "Content-Type: application/json" \
  -d '{
    "trace_id": "error-trace-789",
    "level": "ERROR",
    "message": "Database connection failed",
    "timestamp": "2025-10-05T14:30:00Z",
    "data": {
      "error_code": "DB_CONN_TIMEOUT",
      "database": "users_db",
      "retry_count": 3,
      "connection_string": "postgresql://localhost:5432/users"
    }
  }'
```

**Debug Logging:**
```bash
curl -X POST http://127.0.0.1:8765/log \
  -H "Content-Type: application/json" \
  -d '{
    "trace_id": "debug-session",
    "level": "DEBUG",
    "message": "Processing user request",
    "data": {
      "request_id": "req-12345",
      "method": "POST",
      "endpoint": "/api/users",
      "processing_time_ms": 245,
      "memory_usage": "1.2GB"
    }
  }'
```

## 💻 Language Integration Examples

### Python

**Using requests:**
```python
import requests
import json
from datetime import datetime

def log_event(trace_id, message, level="INFO", **data):
    """Send a log event to Local Logger"""
    payload = {
        "trace_id": trace_id,
        "message": message,
        "level": level,
        "timestamp": datetime.utcnow().isoformat() + "Z"
    }
    
    if data:
        payload["data"] = data
    
    try:
        response = requests.post(
            "http://127.0.0.1:8765/log",
            headers={"Content-Type": "application/json"},
            json=payload,
            timeout=5
        )
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Failed to log: {e}")
        return None

# Usage examples
log_event("user-session-123", "User logged in", user_id=456, method="oauth")
log_event("batch-job-789", "Processing completed", level="INFO", 
          records_processed=1000, duration_seconds=45.2)
log_event("error-trace", "Payment failed", level="ERROR", 
          payment_id="pay_123", error_code="INSUFFICIENT_FUNDS")
```

**Class-based Logger:**
```python
import requests
from datetime import datetime
from typing import Dict, Any, Optional

class LocalLogger:
    def __init__(self, base_url="http://127.0.0.1:8765", trace_id=None):
        self.base_url = base_url
        self.trace_id = trace_id
    
    def _send_log(self, message: str, level: str = "INFO", 
                  trace_id: Optional[str] = None, **data) -> bool:
        payload = {
            "trace_id": trace_id or self.trace_id,
            "message": message,
            "level": level,
            "timestamp": datetime.utcnow().isoformat() + "Z"
        }
        
        if data:
            payload["data"] = data
        
        try:
            response = requests.post(
                f"{self.base_url}/log",
                json=payload,
                timeout=5
            )
            return response.status_code == 200
        except:
            return False
    
    def info(self, message: str, **data):
        return self._send_log(message, "INFO", **data)
    
    def debug(self, message: str, **data):
        return self._send_log(message, "DEBUG", **data)
    
    def warning(self, message: str, **data):
        return self._send_log(message, "WARN", **data)
    
    def error(self, message: str, **data):
        return self._send_log(message, "ERROR", **data)

# Usage
logger = LocalLogger(trace_id="my-app-session")
logger.info("Application started", version="1.2.3", port=8080)
logger.error("Database error", table="users", error="connection timeout")
```

### JavaScript/Node.js

**Using fetch:**
```javascript
async function logEvent(traceId, message, level = 'INFO', data = null) {
    const payload = {
        trace_id: traceId,
        message: message,
        level: level,
        timestamp: new Date().toISOString()
    };
    
    if (data) {
        payload.data = data;
    }
    
    try {
        const response = await fetch('http://127.0.0.1:8765/log', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(payload)
        });
        
        if (!response.ok) {
            throw new Error(`HTTP ${response.status}`);
        }
        
        return await response.json();
    } catch (error) {
        console.error('Failed to log:', error);
        return null;
    }
}

// Usage examples
await logEvent('user-session-456', 'User logged in', 'INFO', {
    userId: 123,
    method: 'google-oauth'
});

await logEvent('api-request', 'Processing payment', 'INFO', {
    paymentId: 'pay_789',
    amount: 99.99,
    currency: 'USD'
});
```

**Logger Class:**
```javascript
class LocalLogger {
    constructor(baseUrl = 'http://127.0.0.1:8765', traceId = null) {
        this.baseUrl = baseUrl;
        this.traceId = traceId;
    }
    
    async _sendLog(message, level = 'INFO', traceId = null, data = null) {
        const payload = {
            trace_id: traceId || this.traceId,
            message: message,
            level: level,
            timestamp: new Date().toISOString()
        };
        
        if (data) {
            payload.data = data;
        }
        
        try {
            const response = await fetch(`${this.baseUrl}/log`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(payload)
            });
            return response.ok;
        } catch {
            return false;
        }
    }
    
    info(message, data = null) {
        return this._sendLog(message, 'INFO', null, data);
    }
    
    debug(message, data = null) {
        return this._sendLog(message, 'DEBUG', null, data);
    }
    
    warn(message, data = null) {
        return this._sendLog(message, 'WARN', null, data);
    }
    
    error(message, data = null) {
        return this._sendLog(message, 'ERROR', null, data);
    }
}

// Usage
const logger = new LocalLogger(null, 'web-app-session');
await logger.info('Page loaded', { page: '/dashboard', loadTime: 1.2 });
await logger.error('API call failed', { endpoint: '/api/users', status: 500 });
```

### Shell/Bash

**Simple function:**
```bash
#!/bin/bash

log_event() {
    local trace_id="$1"
    local message="$2"
    local level="${3:-INFO}"
    local data="$4"
    
    local payload="{\"trace_id\":\"$trace_id\",\"message\":\"$message\",\"level\":\"$level\""
    
    if [ -n "$data" ]; then
        payload="$payload,\"data\":$data"
    fi
    
    payload="$payload}"
    
    curl -s -X POST http://127.0.0.1:8765/log \
        -H "Content-Type: application/json" \
        -d "$payload" > /dev/null
}

# Usage examples
log_event "deploy-123" "Deployment started" "INFO"
log_event "deploy-123" "Building application" "INFO" '{"stage":"build","duration":45}'
log_event "deploy-123" "Deployment completed" "INFO" '{"version":"1.2.3","environment":"production"}'
```

## 🎯 Best Practices

### Trace ID Strategy

**Session-based:**
```python
# Use consistent trace_id for user sessions
trace_id = f"user-session-{user_id}-{session_start_time}"
```

**Request-based:**
```python
# Use unique trace_id per request
trace_id = f"api-request-{request_id}"
```

**Feature-based:**
```python
# Use trace_id for specific features
trace_id = f"payment-process-{payment_id}"
trace_id = f"data-import-{batch_id}"
```

### Structured Data

**Good - Consistent structure:**
```json
{
  "trace_id": "user-auth",
  "message": "Authentication successful",
  "data": {
    "user_id": 123,
    "method": "oauth",
    "provider": "google",
    "timestamp": "2025-10-05T12:00:00Z"
  }
}
```

**Avoid - Inconsistent or nested complexity:**
```json
{
  "trace_id": "user-auth",
  "message": "Auth",
  "data": {
    "user": {
      "profile": {
        "details": {
          "nested": "too deep"
        }
      }
    }
  }
}
```

### Error Handling

**Always handle failures gracefully:**
```python
def safe_log(trace_id, message, **data):
    try:
        return log_event(trace_id, message, **data)
    except Exception as e:
        # Never let logging break your application
        print(f"Logging failed: {e}")
        return False
```

### Performance Considerations

**Async logging for high-throughput:**
```python
import asyncio
import aiohttp

async def async_log(trace_id, message, **data):
    async with aiohttp.ClientSession() as session:
        payload = {
            "trace_id": trace_id,
            "message": message,
            "data": data
        }
        try:
            async with session.post('http://127.0.0.1:8765/log', 
                                  json=payload) as response:
                return response.status == 200
        except:
            return False
```

## 🚨 Troubleshooting

### Common Issues

**Connection Refused:**
```bash
# Check if server is running
curl http://127.0.0.1:8765/docs

# Start server if needed
./local_logger start
```

**JSON Validation Errors:**
```bash
# Ensure proper JSON formatting
echo '{"trace_id":"test","message":"hello"}' | jq .

# Common issue: missing required fields
# ❌ Missing trace_id
{"message": "hello"}

# ✅ Correct
{"trace_id": "test", "message": "hello"}
```

**Server Errors (500):**
- Check server logs: `logs/write_api.log`
- Verify disk space for log files
- Check permissions on `data/logs/` directory

### Testing Your Integration

**Test basic connectivity:**
```bash
curl -X POST http://127.0.0.1:8765/log \
  -H "Content-Type: application/json" \
  -d '{"trace_id":"test","message":"connectivity test"}'
```

**Test with your application:**
```python
# Add test logging to your app
logger.info("Application startup test", version="test")
```

**Verify logs are written:**
```bash
# Check if log file was created
ls data/logs/
cat data/logs/test.json
```

## 📖 Next Steps

After sending logs via the Write API:

1. **Read logs in Cursor**: Use the MCP `read_logs_tool` to view formatted narratives
2. **Monitor logs**: Check `data/logs/` directory for raw JSON files
3. **Debug issues**: Use `logs/write_api.log` for server troubleshooting
4. **Scale up**: Implement async logging for high-volume applications

---

**Happy Logging! 🎉** For questions about reading logs or MCP integration, see the main README.md.
