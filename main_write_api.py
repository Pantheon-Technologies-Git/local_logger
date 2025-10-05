"""
Main entry point for the Local Logger Write API.

This file creates and runs the FastAPI application for log write operations.
"""

from write_log.endpoint.write_endpoint import create_write_app

# Create the FastAPI app with default orchestrator
app = create_write_app()

if __name__ == "__main__":
    import uvicorn
    print("🚀 Starting Local Logger Write API...")
    print("📝 API Documentation: http://127.0.0.1:8765/docs")
    print("📊 Test Endpoint: http://127.0.0.1:8765/log")
    # Use module string for reload to work properly
    uvicorn.run("main_write_api:app", host="127.0.0.1", port=8765, reload=True)
