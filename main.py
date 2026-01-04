"""
Main application entry point.
Sets up FastAPI app with middleware and routes.
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from presentation.routes import router as studies_router
from presentation.health import router as health_router

app = FastAPI(
    title="Studies Tracking API",
    description="Backend API for Studies Tracking application",
    version="1.0.0",
)

# CORS middleware configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(health_router)
app.include_router(studies_router)


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

