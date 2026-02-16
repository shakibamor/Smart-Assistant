from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings
from app.routes import comparison, health

# Create FastAPI app
app = FastAPI(
    title="Resume Analyzer API",
    description="API for comparing resumes with job descriptions using Gemini AI",
    version="1.0.0"
)

# Setup CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(health.router)
app.include_router(comparison.router)


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Welcome to Resume Analyzer API",
        "documentation": "/docs",
        "health": "/health"
    }
