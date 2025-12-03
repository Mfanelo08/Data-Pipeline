"""FastAPI application main entry point."""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import events, devices

app = FastAPI(
    title="Sigfox Repeater Data Pipeline API",
    description="API for Sigfox repeater data ingestion and querying",
    version="1.0.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(events.router)
app.include_router(devices.router)


@app.get("/api/health")
def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "service": "sigfox-pipeline-api"}


@app.get("/")
def root():
    """Root endpoint."""
    return {
        "message": "Sigfox Repeater Data Pipeline API",
        "docs": "/docs",
        "health": "/api/health"
    }

