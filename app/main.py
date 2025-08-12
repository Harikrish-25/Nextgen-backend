from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
import uvicorn

from app.config import settings
from app.utils.logger import logger
from app.utils.rate_limiter import limiter
from app.routers import orders, awareness, training, contact, products, test

# Initialize FastAPI app
app = FastAPI(
    title="NextGen SafeFood API",
    description="WhatsApp Gateway API for NextGen SafeFood - Stateless backend with direct WhatsApp integration",
    version="1.0.0",
    docs_url="/api/docs",
    redoc_url="/api/redoc"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
    allow_headers=["*"],
    expose_headers=["*"],
)

# Add rate limiting
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

# Include routers
app.include_router(orders.router)
app.include_router(awareness.router)
app.include_router(training.router)
app.include_router(contact.router)
app.include_router(products.router)
app.include_router(test.router)

# Health check endpoint
@app.get("/api/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "service": "NextGen SafeFood API",
        "version": "1.0.0",
        "whatsapp_configured": bool(settings.whatsapp_api_token and settings.admin_whatsapp_number)
    }

# Root endpoint
@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "NextGen SafeFood API - WhatsApp Gateway",
        "docs": "/api/docs",
        "health": "/api/health"
    }

# Global exception handler
@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    logger.error(f"Global exception: {exc}")
    return JSONResponse(
        status_code=500,
        content={
            "success": False,
            "message": "An internal error occurred. Please try again later."
        }
    )

# Startup event
@app.on_event("startup")
async def startup_event():
    logger.info("NextGen SafeFood API starting up...")
    logger.info(f"CORS origins: {settings.cors_origins}")
    logger.info(f"WhatsApp configured: {bool(settings.whatsapp_api_token and settings.admin_whatsapp_number)}")

# Shutdown event
@app.on_event("shutdown")
async def shutdown_event():
    logger.info("NextGen SafeFood API shutting down...")

if __name__ == "__main__":
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level=settings.log_level.lower()
    )